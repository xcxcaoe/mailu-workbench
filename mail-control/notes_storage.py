#!/usr/bin/env python3
"""Pluggable storage (Local / S3-compatible / WebDAV), cross-server migration,
and native Google Drive REST API v3 backup/restore engine for Mailu Notes.

Pure Python stdlib (zero external packages), safe for low-RAM VPS hosts.
"""
import base64
import datetime
import hashlib
import hmac
import json
import logging
import os
import re
import secrets
import shutil
import tempfile
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

STORAGE_CONFIG_PATH = Path(
    os.environ.get("MAIL_NOTES_STORAGE_CONFIG", "/opt/mail-control/notes-storage.json")
)
DEFAULT_LOCAL_DIR = Path(
    os.environ.get("MAIL_NOTES_FILES_DIR", "/opt/mail-control/notes_files")
)

STORAGE_DEFAULTS = {
    "backend": "local",  # local | s3 | webdav
    "local_dir": str(DEFAULT_LOCAL_DIR),
    "max_total_mb": 1024,
    "min_free_disk_gb": 2.0,
    "s3": {
        "endpoint": "",
        "region": "auto",
        "bucket": "",
        "access_key": "",
        "secret_key": "",
        "prefix": "mailu-notes/",
        "path_style": True,
    },
    "webdav": {
        "base_url": "",
        "username": "",
        "password": "",
    },
    "remote_backup": {
        "enabled": False,
        "target": "s3",  # s3 | webdav
        "schedule": "off",  # off | 6h | daily | weekly
        "keep_count": 10,
        "include_files": True,
        "last_backup_at": 0,
        "last_status": "",
        "last_error": "",
        "last_key": "",
    },
    "gdrive": {
        "enabled": False,
        "client_id": "",
        "client_secret": "",
        "refresh_token": "",
        "folder_id": "",
        "folder_name": "Mailu-Notes-Backups",
        "schedule": "off",  # off | 6h | daily | weekly
        "keep_count": 10,
        "include_files": True,
        "last_backup_at": 0,
        "last_status": "",
        "last_error": "",
        "last_file_name": "",
        "last_file_id": "",
    },
}

_CFG_LOCK = threading.RLock()
_MIGRATE_LOCK = threading.Lock()
_OAUTH_STATES = {}
_OAUTH_STATES_LOCK = threading.Lock()
_MIGRATE_STATE = {
    "running": False,
    "target": "",
    "delete_source": False,
    "total": 0,
    "done": 0,
    "skipped": 0,
    "failed": 0,
    "bytes_moved": 0,
    "errors": [],
    "started_at": 0.0,
    "finished_at": 0.0,
    "status": "idle",
}


def _atomic_write_json(path: Path, data: dict, mode: int = 0o600):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=f".{path.name}.", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp, mode)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            try:
                os.unlink(tmp)
            except OSError:
                pass


def _deep_merge(defaults: dict, saved: dict) -> dict:
    out = json.loads(json.dumps(defaults))
    if not isinstance(saved, dict):
        return out
    for k, v in defaults.items():
        if k not in saved:
            continue
        if isinstance(v, dict) and isinstance(saved[k], dict):
            for sk in v:
                if sk in saved[k]:
                    out[k][sk] = saved[k][sk]
        else:
            out[k] = saved[k]
    return out


def load_storage_config(mask_secrets: bool = False) -> dict:
    with _CFG_LOCK:
        saved = {}
        if STORAGE_CONFIG_PATH.is_file():
            try:
                saved = json.loads(STORAGE_CONFIG_PATH.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                saved = {}
        cfg = _deep_merge(STORAGE_DEFAULTS, saved)
        if mask_secrets:
            for section, key in (
                ("s3", "secret_key"),
                ("webdav", "password"),
                ("gdrive", "client_secret"),
                ("gdrive", "refresh_token"),
            ):
                val = str(cfg[section].get(key) or "")
                cfg[section][f"has_{key}"] = bool(val)
                cfg[section][key] = "********" if val else ""
        return cfg


def save_storage_config(payload: dict) -> dict:
    if not isinstance(payload, dict):
        raise ValueError("存储配置必须为 JSON 对象")
    with _CFG_LOCK:
        cur = load_storage_config(mask_secrets=False)
        if "backend" in payload:
            b = str(payload["backend"] or "local").strip().lower()
            if b not in {"local", "s3", "webdav"}:
                raise ValueError("存储后端仅支持 local、s3 或 webdav")
            cur["backend"] = b
        if "max_total_mb" in payload:
            v = int(payload["max_total_mb"])
            if not 50 <= v <= 1048576:
                raise ValueError("全站云笔记总空间上限必须在 50 MB 到 1 TB 之间")
            cur["max_total_mb"] = v
        if "min_free_disk_gb" in payload:
            v = float(payload["min_free_disk_gb"])
            if not 0.5 <= v <= 100.0:
                raise ValueError("磁盘最低保留空间必须在 0.5–100 GB 之间")
            cur["min_free_disk_gb"] = round(v, 2)

        if isinstance(payload.get("s3"), dict):
            s3 = payload["s3"]
            for fld in ("endpoint", "region", "bucket", "access_key", "prefix"):
                if fld in s3:
                    val = str(s3[fld] or "").strip()
                    if any(c in val for c in "\r\n\0"):
                        raise ValueError(f"S3 {fld} 包含非法字符")
                    cur["s3"][fld] = val
            if "secret_key" in s3 and s3["secret_key"] != "********":
                sk = str(s3["secret_key"] or "").strip()
                if any(c in sk for c in "\r\n\0"):
                    raise ValueError("S3 Secret Key 包含非法字符")
                cur["s3"]["secret_key"] = sk
            if "path_style" in s3:
                cur["s3"]["path_style"] = bool(s3["path_style"])
            if cur["s3"]["prefix"] and not cur["s3"]["prefix"].endswith("/"):
                cur["s3"]["prefix"] = cur["s3"]["prefix"].lstrip("/") + "/"
            else:
                cur["s3"]["prefix"] = cur["s3"]["prefix"].lstrip("/")

        if isinstance(payload.get("webdav"), dict):
            wd = payload["webdav"]
            for fld in ("base_url", "username"):
                if fld in wd:
                    val = str(wd[fld] or "").strip()
                    if any(c in val for c in "\r\n\0"):
                        raise ValueError(f"WebDAV {fld} 包含非法字符")
                    cur["webdav"][fld] = val.rstrip("/") if fld == "base_url" else val
            if "password" in wd and wd["password"] != "********":
                pw = str(wd["password"] or "")
                if any(c in pw for c in "\r\n\0"):
                    raise ValueError("WebDAV 密码包含非法字符")
                cur["webdav"]["password"] = pw

        if isinstance(payload.get("remote_backup"), dict):
            rb = payload["remote_backup"]
            if "enabled" in rb:
                cur["remote_backup"]["enabled"] = bool(rb["enabled"])
            if "include_files" in rb:
                cur["remote_backup"]["include_files"] = bool(rb["include_files"])
            if "target" in rb:
                t = str(rb["target"] or "s3").strip().lower()
                if t not in {"s3", "webdav"}:
                    raise ValueError("远端快照目标仅支持 s3 或 webdav")
                cur["remote_backup"]["target"] = t
            if "schedule" in rb:
                sch = str(rb["schedule"] or "off").strip().lower()
                if sch not in {"off", "6h", "daily", "weekly"}:
                    raise ValueError("远端快照自动备份周期无效")
                cur["remote_backup"]["schedule"] = sch
            if "keep_count" in rb:
                kc = int(rb["keep_count"])
                if not 1 <= kc <= 100:
                    raise ValueError("远端快照保留份数必须在 1–100 之间")
                cur["remote_backup"]["keep_count"] = kc

        if isinstance(payload.get("gdrive"), dict):
            gd = payload["gdrive"]
            for fld in ("client_id", "folder_id", "folder_name"):
                if fld in gd:
                    val = str(gd[fld] or "").strip()
                    if any(c in val for c in "\r\n\0"):
                        raise ValueError(f"Google Drive {fld} 包含非法字符")
                    cur["gdrive"][fld] = val
            for sec_fld in ("client_secret", "refresh_token"):
                if sec_fld in gd and gd[sec_fld] != "********":
                    sv = str(gd[sec_fld] or "").strip()
                    if any(c in sv for c in "\r\n\0"):
                        raise ValueError(f"Google Drive {sec_fld} 包含非法字符")
                    cur["gdrive"][sec_fld] = sv
            if "enabled" in gd:
                cur["gdrive"]["enabled"] = bool(gd["enabled"])
            if "include_files" in gd:
                cur["gdrive"]["include_files"] = bool(gd["include_files"])
            if "schedule" in gd:
                sch = str(gd["schedule"] or "off").strip().lower()
                if sch not in {"off", "6h", "daily", "weekly"}:
                    raise ValueError("自动备份周期无效")
                cur["gdrive"]["schedule"] = sch
            if "keep_count" in gd:
                kc = int(gd["keep_count"])
                if not 1 <= kc <= 100:
                    raise ValueError("云端备份保留份数必须在 1–100 之间")
                cur["gdrive"]["keep_count"] = kc

        # Validate active backend parameters
        if cur["backend"] == "s3":
            if not cur["s3"]["endpoint"] or not cur["s3"]["bucket"] or not cur["s3"]["access_key"] or not cur["s3"]["secret_key"]:
                raise ValueError("启用 S3/R2 实时存储前，请完整填写 Endpoint、Bucket、Access Key 与 Secret Key")
        elif cur["backend"] == "webdav":
            if not cur["webdav"]["base_url"]:
                raise ValueError("启用 WebDAV 实时存储前，请填写 WebDAV 服务地址")

        _atomic_write_json(STORAGE_CONFIG_PATH, cur, 0o600)
        return load_storage_config(mask_secrets=True)


def update_gdrive_status(status: str, error: str = "", file_name: str = "", file_id: str = "", folder_id: str = ""):
    with _CFG_LOCK:
        cur = load_storage_config(mask_secrets=False)
        if status == "ok":
            cur["gdrive"]["last_backup_at"] = time.time()
            cur["gdrive"]["last_file_name"] = file_name
            cur["gdrive"]["last_file_id"] = file_id
        if folder_id:
            cur["gdrive"]["folder_id"] = folder_id
        cur["gdrive"]["last_status"] = status
        cur["gdrive"]["last_error"] = str(error or "")[:500]
        _atomic_write_json(STORAGE_CONFIG_PATH, cur, 0o600)


def update_remote_backup_status(target: str, status: str, error: str = "", key: str = ""):
    with _CFG_LOCK:
        cur = load_storage_config(mask_secrets=False)
        if target in {"s3", "webdav"}:
            cur["remote_backup"]["target"] = target
        if status == "ok":
            cur["remote_backup"]["last_backup_at"] = time.time()
            cur["remote_backup"]["last_key"] = key
        cur["remote_backup"]["last_status"] = status
        cur["remote_backup"]["last_error"] = str(error or "")[:500]
        _atomic_write_json(STORAGE_CONFIG_PATH, cur, 0o600)


def check_local_disk_safety(extra_bytes: int = 0):
    cfg = load_storage_config(mask_secrets=False)
    base = Path(cfg["local_dir"])
    probe = base
    while not probe.exists() and probe != probe.parent:
        probe = probe.parent
    usage = shutil.disk_usage(probe)
    min_free_bytes = int(float(cfg.get("min_free_disk_gb", 2.0)) * 1024 * 1024 * 1024)
    if usage.free - extra_bytes < min_free_bytes:
        raise ValueError(
            f"服务器磁盘安全红线触发：当前剩余 {usage.free / (1024**3):.2f} GB，低于保护阈值 {cfg['min_free_disk_gb']} GB；"
            "请先清理旧邮件/笔记或切换至 S3/WebDAV 远端存储"
        )
    return {
        "total": usage.total,
        "used": usage.used,
        "free": usage.free,
        "min_free_bytes": min_free_bytes,
    }


# ---------------------------------------------------------------------------
# Pure-stdlib AWS Signature v4 S3-Compatible Client (R2 / S3 / B2 / MinIO / OSS)
# ---------------------------------------------------------------------------
class S3Client:
    def __init__(self, s3_cfg: dict):
        endpoint = str(s3_cfg.get("endpoint") or "").strip().rstrip("/")
        if not endpoint.startswith(("http://", "https://")):
            raise ValueError("S3 Endpoint 必须以 https:// 或 http:// 开头")
        self.endpoint = endpoint
        self.parsed = urllib.parse.urlsplit(endpoint)
        self.region = str(s3_cfg.get("region") or "auto").strip() or "auto"
        self.bucket = str(s3_cfg.get("bucket") or "").strip()
        self.access_key = str(s3_cfg.get("access_key") or "").strip()
        self.secret_key = str(s3_cfg.get("secret_key") or "").strip()
        self.prefix = str(s3_cfg.get("prefix") or "mailu-notes/").lstrip("/")
        if self.prefix and not self.prefix.endswith("/"):
            self.prefix += "/"
        self.path_style = bool(s3_cfg.get("path_style", True))
        if not self.bucket or not self.access_key or not self.secret_key:
            raise ValueError("S3 配置不完整（缺少 Bucket / Access Key / Secret Key）")

    @staticmethod
    def _sign(key: bytes, msg: str) -> bytes:
        return hmac.new(key, msg.encode("utf-8"), hashlib.sha256).digest()

    def _signing_key(self, datestamp: str) -> bytes:
        k_date = self._sign(("AWS4" + self.secret_key).encode("utf-8"), datestamp)
        k_region = self._sign(k_date, self.region)
        k_service = self._sign(k_region, "s3")
        return self._sign(k_service, "aws4_request")

    def _build_url(self, object_key: str, query: str = ""):
        clean_key = (self.prefix + object_key.lstrip("/")) if object_key else ""
        encoded_key = urllib.parse.quote(clean_key, safe="/-_.~")
        base_path = self.parsed.path.rstrip("/")
        if self.path_style:
            host = self.parsed.netloc
            canonical_uri = f"{base_path}/{urllib.parse.quote(self.bucket, safe='-_.~')}/{encoded_key}" if encoded_key else f"{base_path}/{urllib.parse.quote(self.bucket, safe='-_.~')}"
        else:
            host = f"{self.bucket}.{self.parsed.netloc}"
            canonical_uri = f"{base_path}/{encoded_key}" if encoded_key else (base_path or "/")
        url = f"{self.parsed.scheme}://{host}{canonical_uri}"
        if query:
            url += "?" + query
        return host, canonical_uri, url

    def request(self, method: str, object_key: str, body: bytes = b"", content_type: str = "", query: str = "", timeout: int = 45):
        now = datetime.datetime.now(datetime.timezone.utc)
        amz_date = now.strftime("%Y%m%dT%H%M%SZ")
        datestamp = now.strftime("%Y%m%d")
        host, canonical_uri, url = self._build_url(object_key, query=query)
        payload_hash = hashlib.sha256(body).hexdigest()

        headers = {
            "host": host,
            "x-amz-content-sha256": payload_hash,
            "x-amz-date": amz_date,
        }
        if content_type:
            headers["content-type"] = content_type

        sorted_keys = sorted(headers.keys())
        canonical_headers = "".join(f"{k}:{headers[k]}\n" for k in sorted_keys)
        signed_headers = ";".join(sorted_keys)
        canonical_request = "\n".join([
            method.upper(),
            canonical_uri,
            query,
            canonical_headers,
            signed_headers,
            payload_hash,
        ])
        scope = f"{datestamp}/{self.region}/s3/aws4_request"
        string_to_sign = "\n".join([
            "AWS4-HMAC-SHA256",
            amz_date,
            scope,
            hashlib.sha256(canonical_request.encode("utf-8")).hexdigest(),
        ])
        signature = hmac.new(self._signing_key(datestamp), string_to_sign.encode("utf-8"), hashlib.sha256).hexdigest()
        auth_header = f"AWS4-HMAC-SHA256 Credential={self.access_key}/{scope}, SignedHeaders={signed_headers}, Signature={signature}"

        req_headers = {
            "Authorization": auth_header,
            "x-amz-content-sha256": payload_hash,
            "x-amz-date": amz_date,
            "User-Agent": "MailuNotes/1.0",
        }
        if content_type:
            req_headers["Content-Type"] = content_type
        req = urllib.request.Request(url, data=(body if method.upper() in {"PUT", "POST"} else None), headers=req_headers, method=method.upper())
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.status, resp.read(), dict(resp.headers)
        except urllib.error.HTTPError as exc:
            err_body = exc.read().decode("utf-8", "replace")[:400]
            raise ValueError(f"S3 请求失败 (HTTP {exc.code}): {err_body}") from exc
        except urllib.error.URLError as exc:
            raise ValueError(f"无法连接 S3 服务器：{exc.reason}") from exc

    def put_object(self, key: str, data: bytes, content_type: str = "application/octet-stream"):
        self.request("PUT", key, body=data, content_type=content_type, timeout=90)

    def get_object(self, key: str) -> bytes:
        _, data, _ = self.request("GET", key, timeout=90)
        return data

    def delete_object(self, key: str):
        try:
            self.request("DELETE", key, timeout=30)
        except ValueError as exc:
            if "HTTP 404" not in str(exc):
                raise

    def list_objects(self, sub_prefix: str = "", max_keys: int = 100) -> list:
        full_prefix = self.prefix + str(sub_prefix or "").lstrip("/")
        params = [
            ("list-type", "2"),
            ("max-keys", str(min(200, max(1, int(max_keys))))),
        ]
        if full_prefix:
            params.append(("prefix", full_prefix))
        params.sort(key=lambda x: x[0])
        query = "&".join(f"{urllib.parse.quote(k, safe='-_.~')}={urllib.parse.quote(v, safe='-_.~')}" for k, v in params)
        _, raw, _ = self.request("GET", "", query=query, timeout=45)
        items = []
        try:
            root = ET.fromstring(raw)
        except ET.ParseError as exc:
            raise ValueError(f"解析 S3 列表 XML 失败：{exc}") from exc
        for el in root.iter():
            if el.tag.endswith("Contents"):
                k_val, sz_val, lm_val = "", 0, ""
                for ch in el:
                    t = ch.tag.rsplit("}", 1)[-1]
                    if t == "Key":
                        k_val = ch.text or ""
                    elif t == "Size":
                        try:
                            sz_val = int(ch.text or 0)
                        except ValueError:
                            sz_val = 0
                    elif t == "LastModified":
                        lm_val = ch.text or ""
                if not k_val or k_val.endswith("/"):
                    continue
                rel_key = k_val[len(self.prefix):] if self.prefix and k_val.startswith(self.prefix) else k_val
                items.append({
                    "key": rel_key,
                    "name": rel_key.rsplit("/", 1)[-1],
                    "size": sz_val,
                    "modified": lm_val,
                })
        items.sort(key=lambda x: x.get("modified") or x.get("name") or "", reverse=True)
        return items

    def test_rw(self):
        t0 = time.monotonic()
        probe_key = f"_healthcheck_{int(time.time())}.txt"
        self.put_object(probe_key, b"mailu-notes-ok", "text/plain")
        got = self.get_object(probe_key)
        self.delete_object(probe_key)
        if got != b"mailu-notes-ok":
            raise ValueError("S3 读写回环校验不一致")
        return {"ok": True, "latency_ms": round((time.monotonic() - t0) * 1000, 1), "bucket": self.bucket}


# ---------------------------------------------------------------------------
# Pure-stdlib WebDAV Client (Nextcloud / Alist / OpenList / Nginx WebDAV)
# ---------------------------------------------------------------------------
class WebDAVClient:
    def __init__(self, wd_cfg: dict):
        base = str(wd_cfg.get("base_url") or "").strip().rstrip("/")
        if not base.startswith(("http://", "https://")):
            raise ValueError("WebDAV 地址必须以 https:// 或 http:// 开头")
        self.base_url = base
        self.username = str(wd_cfg.get("username") or "")
        self.password = str(wd_cfg.get("password") or "")

    def _headers(self, extra: dict = None) -> dict:
        hdrs = {"User-Agent": "MailuNotes/1.0"}
        if self.username or self.password:
            tok = base64.b64encode(f"{self.username}:{self.password}".encode("utf-8")).decode("ascii")
            hdrs["Authorization"] = f"Basic {tok}"
        if extra:
            hdrs.update(extra)
        return hdrs

    def _url(self, rel_key: str) -> str:
        rel = urllib.parse.quote(rel_key.lstrip("/"), safe="/-_.~")
        return f"{self.base_url}/{rel}" if rel else self.base_url

    def _ensure_dirs(self, rel_key: str):
        parts = [p for p in rel_key.strip("/").split("/")[:-1] if p]
        acc = []
        for p in parts:
            acc.append(p)
            url = self._url("/".join(acc))
            req = urllib.request.Request(url, headers=self._headers(), method="MKCOL")
            try:
                with urllib.request.urlopen(req, timeout=15):
                    pass
            except urllib.error.HTTPError as exc:
                if exc.code not in {200, 201, 204, 301, 302, 405, 409}:
                    raise ValueError(f"WebDAV 创建目录失败 (HTTP {exc.code})") from exc
            except urllib.error.URLError as exc:
                raise ValueError(f"无法连接 WebDAV 服务器：{exc.reason}") from exc

    def put_object(self, key: str, data: bytes, content_type: str = "application/octet-stream"):
        self._ensure_dirs(key)
        req = urllib.request.Request(
            self._url(key),
            data=data,
            headers=self._headers({"Content-Type": content_type}),
            method="PUT",
        )
        try:
            with urllib.request.urlopen(req, timeout=90):
                pass
        except urllib.error.HTTPError as exc:
            raise ValueError(f"WebDAV 上传失败 (HTTP {exc.code})") from exc
        except urllib.error.URLError as exc:
            raise ValueError(f"无法连接 WebDAV 服务器：{exc.reason}") from exc

    def get_object(self, key: str) -> bytes:
        req = urllib.request.Request(self._url(key), headers=self._headers(), method="GET")
        try:
            with urllib.request.urlopen(req, timeout=90) as resp:
                return resp.read()
        except urllib.error.HTTPError as exc:
            raise ValueError(f"WebDAV 读取失败 (HTTP {exc.code})") from exc
        except urllib.error.URLError as exc:
            raise ValueError(f"无法连接 WebDAV 服务器：{exc.reason}") from exc

    def delete_object(self, key: str):
        req = urllib.request.Request(self._url(key), headers=self._headers(), method="DELETE")
        try:
            with urllib.request.urlopen(req, timeout=30):
                pass
        except urllib.error.HTTPError as exc:
            if exc.code != 404:
                raise ValueError(f"WebDAV 删除失败 (HTTP {exc.code})") from exc
        except urllib.error.URLError as exc:
            raise ValueError(f"无法连接 WebDAV 服务器：{exc.reason}") from exc

    def list_objects(self, sub_prefix: str = "") -> list:
        sub = str(sub_prefix or "").strip("/")
        target_url = (self._url(sub) + "/") if sub else (self.base_url + "/")
        prop_body = (
            '<?xml version="1.0" encoding="utf-8"?>'
            '<d:propfind xmlns:d="DAV:"><d:prop>'
            '<d:getcontentlength/><d:getlastmodified/><d:resourcetype/>'
            '</d:prop></d:propfind>'
        ).encode("utf-8")
        req = urllib.request.Request(
            target_url,
            data=prop_body,
            headers=self._headers({"Depth": "1", "Content-Type": "application/xml; charset=utf-8"}),
            method="PROPFIND",
        )
        try:
            with urllib.request.urlopen(req, timeout=45) as resp:
                raw = resp.read()
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                return []
            raise ValueError(f"WebDAV 目录查询失败 (HTTP {exc.code})") from exc
        except urllib.error.URLError as exc:
            raise ValueError(f"无法连接 WebDAV 服务器：{exc.reason}") from exc
        items = []
        base_path = urllib.parse.urlsplit(self.base_url).path.rstrip("/")
        try:
            root = ET.fromstring(raw)
        except ET.ParseError as exc:
            raise ValueError(f"解析 WebDAV XML 响应失败：{exc}") from exc
        for el in root.iter():
            if not el.tag.lower().endswith("response"):
                continue
            href, sz, lm, is_col = "", 0, "", False
            for sub_el in el.iter():
                t = sub_el.tag.rsplit("}", 1)[-1].lower()
                if t == "href" and not href:
                    href = urllib.parse.unquote(sub_el.text or "")
                elif t == "getcontentlength" and sub_el.text:
                    try:
                        sz = int(sub_el.text.strip())
                    except ValueError:
                        sz = 0
                elif t == "getlastmodified" and sub_el.text:
                    lm = sub_el.text.strip()
                elif t == "collection":
                    is_col = True
            if is_col or not href or href.endswith("/"):
                continue
            path_only = urllib.parse.urlsplit(href).path
            if base_path and path_only.startswith(base_path + "/"):
                rel_key = path_only[len(base_path) + 1:].lstrip("/")
            else:
                name_only = path_only.rstrip("/").rsplit("/", 1)[-1]
                rel_key = f"{sub}/{name_only}" if sub else name_only
            if not rel_key or rel_key.rstrip("/") == sub:
                continue
            items.append({
                "key": rel_key,
                "name": rel_key.rsplit("/", 1)[-1],
                "size": sz,
                "modified": lm,
            })
        items.sort(key=lambda x: x.get("name") or "", reverse=True)
        return items

    def test_rw(self):
        t0 = time.monotonic()
        probe = f"_healthcheck_{int(time.time())}.txt"
        self.put_object(probe, b"mailu-notes-ok", "text/plain")
        got = self.get_object(probe)
        self.delete_object(probe)
        if got != b"mailu-notes-ok":
            raise ValueError("WebDAV 读写回环校验不一致")
        return {"ok": True, "latency_ms": round((time.monotonic() - t0) * 1000, 1), "base_url": self.base_url}


# ---------------------------------------------------------------------------
# Unified File Storage Facade & Live Cross-Backend Migration
# ---------------------------------------------------------------------------
def _safe_local_path(local_dir: str, storage_key: str) -> Path:
    root = Path(local_dir).resolve()
    clean = storage_key.lstrip("/")
    if not clean or ".." in Path(clean).parts or "\\" in clean:
        raise ValueError("无效的文件存储路径")
    target = (root / clean).resolve()
    if root not in target.parents:
        raise ValueError("文件路径越界")
    return target


def storage_put(storage_key: str, data: bytes, content_type: str = "application/octet-stream", backend: str = None, cfg: dict = None) -> str:
    cfg = cfg or load_storage_config(mask_secrets=False)
    target = backend or cfg.get("backend", "local")
    if target == "local":
        check_local_disk_safety(len(data))
        dest = _safe_local_path(cfg["local_dir"], storage_key)
        dest.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp = tempfile.mkstemp(prefix=".nf.", dir=str(dest.parent))
        try:
            with os.fdopen(fd, "wb") as fh:
                fh.write(data)
                fh.flush()
                os.fsync(fh.fileno())
            os.chmod(tmp, 0o600)
            os.replace(tmp, dest)
        finally:
            if os.path.exists(tmp):
                try:
                    os.unlink(tmp)
                except OSError:
                    pass
        return "local"
    if target == "s3":
        S3Client(cfg["s3"]).put_object(storage_key, data, content_type)
        return "s3"
    if target == "webdav":
        WebDAVClient(cfg["webdav"]).put_object(storage_key, data, content_type)
        return "webdav"
    raise ValueError(f"不支持的存储后端：{target}")


def storage_get(storage_key: str, backend: str = "local", cfg: dict = None) -> bytes:
    cfg = cfg or load_storage_config(mask_secrets=False)
    if backend == "local":
        p = _safe_local_path(cfg["local_dir"], storage_key)
        if not p.is_file():
            raise ValueError("文件在本地存储中不存在")
        return p.read_bytes()
    if backend == "s3":
        return S3Client(cfg["s3"]).get_object(storage_key)
    if backend == "webdav":
        return WebDAVClient(cfg["webdav"]).get_object(storage_key)
    raise ValueError(f"不支持的存储后端：{backend}")


def storage_delete(storage_key: str, backend: str = "local", cfg: dict = None):
    cfg = cfg or load_storage_config(mask_secrets=False)
    if backend == "local":
        p = _safe_local_path(cfg["local_dir"], storage_key)
        try:
            p.unlink(missing_ok=True)
        except OSError:
            pass
    elif backend == "s3":
        S3Client(cfg["s3"]).delete_object(storage_key)
    elif backend == "webdav":
        WebDAVClient(cfg["webdav"]).delete_object(storage_key)


def test_storage_backend(payload: dict) -> dict:
    cur = load_storage_config(mask_secrets=False)
    target = str(payload.get("backend") or cur.get("backend") or "local").strip().lower()
    if target == "local":
        info = check_local_disk_safety(0)
        return {
            "ok": True,
            "backend": "local",
            "free_gb": round(info["free"] / (1024**3), 2),
            "total_gb": round(info["total"] / (1024**3), 2),
        }
    if target == "s3":
        merged = dict(cur["s3"])
        if isinstance(payload.get("s3"), dict):
            for k, v in payload["s3"].items():
                if k == "secret_key" and v == "********":
                    continue
                merged[k] = v
        res = S3Client(merged).test_rw()
        res["backend"] = "s3"
        return res
    if target == "webdav":
        merged = dict(cur["webdav"])
        if isinstance(payload.get("webdav"), dict):
            for k, v in payload["webdav"].items():
                if k == "password" and v == "********":
                    continue
                merged[k] = v
        res = WebDAVClient(merged).test_rw()
        res["backend"] = "webdav"
        return res
    raise ValueError("未知存储后端")


def migration_status() -> dict:
    return dict(_MIGRATE_STATE)


def start_storage_migration(file_rows: list, target_backend: str, update_backend_fn, delete_source: bool = False) -> dict:
    if target_backend not in {"local", "s3", "webdav"}:
        raise ValueError("目标存储后端无效")
    cfg = load_storage_config(mask_secrets=False)
    # Pre-flight verify target connectivity before mutating anything
    test_storage_backend({"backend": target_backend})
    if not _MIGRATE_LOCK.acquire(blocking=False):
        raise ValueError("当前已有存储迁移任务正在运行，请稍候")

    _MIGRATE_STATE.update({
        "running": True,
        "target": target_backend,
        "delete_source": bool(delete_source),
        "total": len(file_rows),
        "done": 0,
        "skipped": 0,
        "failed": 0,
        "bytes_moved": 0,
        "errors": [],
        "started_at": time.time(),
        "finished_at": 0.0,
        "status": "running",
    })

    def _worker():
        try:
            for row in file_rows:
                fid, skey, cur_backend, ctype, sha_expected = row["id"], row["storage_key"], row["storage_backend"], row["content_type"], row["sha256"]
                if cur_backend == target_backend:
                    _MIGRATE_STATE["skipped"] += 1
                    _MIGRATE_STATE["done"] += 1
                    continue
                try:
                    data = storage_get(skey, backend=cur_backend, cfg=cfg)
                    if sha_expected and hashlib.sha256(data).hexdigest() != sha_expected:
                        raise ValueError("源文件校验和不匹配，已跳过以防数据损坏")
                    storage_put(skey, data, content_type=ctype or "application/octet-stream", backend=target_backend, cfg=cfg)
                    update_backend_fn(fid, target_backend)
                    if delete_source:
                        try:
                            storage_delete(skey, backend=cur_backend, cfg=cfg)
                        except Exception:
                            pass
                    _MIGRATE_STATE["bytes_moved"] += len(data)
                except Exception as exc:
                    _MIGRATE_STATE["failed"] += 1
                    if len(_MIGRATE_STATE["errors"]) < 20:
                        _MIGRATE_STATE["errors"].append(f"文件 #{fid} ({skey}): {exc}")
                finally:
                    _MIGRATE_STATE["done"] += 1
            _MIGRATE_STATE["status"] = "completed_with_errors" if _MIGRATE_STATE["failed"] else "completed"
        except Exception as exc:
            _MIGRATE_STATE["status"] = "failed"
            _MIGRATE_STATE["errors"].append(str(exc))
        finally:
            _MIGRATE_STATE["running"] = False
            _MIGRATE_STATE["finished_at"] = time.time()
            _MIGRATE_LOCK.release()

    threading.Thread(target=_worker, daemon=True, name="mail-notes-migrate").start()
    return migration_status()


# ---------------------------------------------------------------------------
# Pure-stdlib Google Drive REST API v3 Direct Backup & Restore Client
# ---------------------------------------------------------------------------
class GoogleDriveClient:
    TOKEN_URL = "https://oauth2.googleapis.com/token"
    FILES_URL = "https://www.googleapis.com/drive/v3/files"
    UPLOAD_URL = "https://www.googleapis.com/upload/drive/v3/files"
    ABOUT_URL = "https://www.googleapis.com/drive/v3/about"
    SCOPE = "https://www.googleapis.com/auth/drive.file"

    def __init__(self, gd_cfg: dict):
        self.client_id = str(gd_cfg.get("client_id") or "").strip()
        self.client_secret = str(gd_cfg.get("client_secret") or "").strip()
        self.refresh_token = str(gd_cfg.get("refresh_token") or "").strip()
        self.folder_id = str(gd_cfg.get("folder_id") or "").strip()
        self.folder_name = str(gd_cfg.get("folder_name") or "Mailu-Notes-Backups").strip() or "Mailu-Notes-Backups"
        self._access_token = ""
        self._token_exp = 0.0

    @classmethod
    def register_oauth_state(cls, client_id: str, client_secret: str, redirect_uri: str) -> str:
        token = secrets.token_urlsafe(24)
        now = time.time()
        with _OAUTH_STATES_LOCK:
            for k in list(_OAUTH_STATES.keys()):
                if now - _OAUTH_STATES[k]["ts"] > 900:
                    _OAUTH_STATES.pop(k, None)
            _OAUTH_STATES[token] = {
                "client_id": str(client_id or "").strip(),
                "client_secret": str(client_secret or "").strip(),
                "redirect_uri": str(redirect_uri or "http://localhost").strip(),
                "ts": now,
            }
        return token

    @classmethod
    def consume_oauth_state(cls, token: str) -> dict:
        tok = str(token or "").strip()
        if not tok:
            raise ValueError("缺少 OAuth state 校验参数，请从管理后台重新发起授权")
        with _OAUTH_STATES_LOCK:
            rec = _OAUTH_STATES.pop(tok, None)
        if not rec or (time.time() - rec["ts"]) > 900:
            raise ValueError("授权会话已过期（超过 15 分钟），请返回后台重新点击生成授权链接")
        return rec

    @classmethod
    def parse_credentials_json(cls, raw_text: str) -> dict:
        """Accept Google Cloud credentials.json (installed/web), Baota plugin JSON, or rclone JSON."""
        text = str(raw_text or "").strip()
        if not text:
            raise ValueError("请提供 JSON 内容或上传 credentials.json 文件")
        try:
            obj = json.loads(text)
        except ValueError as exc:
            raise ValueError(f"JSON 格式无效：{exc}") from exc
        if not isinstance(obj, dict):
            raise ValueError("JSON 顶层必须是对象")
        src = obj.get("installed") or obj.get("web") or obj
        if not isinstance(src, dict):
            src = obj
        cid = str(src.get("client_id") or obj.get("client_id") or "").strip()
        csec = str(src.get("client_secret") or obj.get("client_secret") or "").strip()
        rt = str(src.get("refresh_token") or obj.get("refresh_token") or "").strip()
        # Handle rclone token nested string {"token": "{\"refresh_token\": ...}"}
        if not rt and isinstance(obj.get("token"), str):
            try:
                tok_obj = json.loads(obj["token"])
                if isinstance(tok_obj, dict):
                    rt = str(tok_obj.get("refresh_token") or "").strip()
            except ValueError:
                pass
        if not cid and not csec and not rt:
            raise ValueError("未在 JSON 中找到 client_id、client_secret 或 refresh_token 字段")
        kind = "web" if "web" in obj else ("installed" if "installed" in obj else "token")
        return {
            "ok": True,
            "kind": kind,
            "client_id": cid,
            "client_secret": csec,
            "refresh_token": rt,
            "has_client_id": bool(cid),
            "has_client_secret": bool(csec),
            "has_refresh_token": bool(rt),
        }

    @classmethod
    def build_auth_url(cls, client_id: str, redirect_uri: str = "http://localhost", state: str = "") -> str:
        cid = str(client_id or "").strip()
        if not cid:
            raise ValueError("请先填写 Google OAuth Client ID")
        params_dict = {
            "client_id": cid,
            "redirect_uri": redirect_uri or "http://localhost",
            "response_type": "code",
            "scope": cls.SCOPE,
            "access_type": "offline",
            "prompt": "consent",
        }
        if state:
            params_dict["state"] = state
        params = urllib.parse.urlencode(params_dict)
        return f"https://accounts.google.com/o/oauth2/v2/auth?{params}"

    @classmethod
    def exchange_code(cls, client_id: str, client_secret: str, code: str, redirect_uri: str = "http://localhost") -> dict:
        cid = str(client_id or "").strip()
        csec = str(client_secret or "").strip()
        raw_code = str(code or "").strip()
        # Allow user to paste either raw code or full redirected URL http://localhost/?code=...
        if raw_code.startswith(("http://", "https://")):
            qs = urllib.parse.parse_qs(urllib.parse.urlsplit(raw_code).query)
            raw_code = (qs.get("code") or [""])[0].strip()
        if not cid or not csec or not raw_code:
            raise ValueError("请完整填写 Client ID、Client Secret 与 Google 授权码")
        body = urllib.parse.urlencode({
            "client_id": cid,
            "client_secret": csec,
            "code": raw_code,
            "redirect_uri": redirect_uri,
            "grant_type": "authorization_code",
        }).encode("utf-8")
        req = urllib.request.Request(
            cls.TOKEN_URL,
            data=body,
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=25) as resp:
                data = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", "replace")[:300]
            raise ValueError(f"换取 Google Token 失败 (HTTP {exc.code}): {detail}") from exc
        except urllib.error.URLError as exc:
            raise ValueError(f"无法连接 Google OAuth 服务器：{exc.reason}") from exc
        rt = str(data.get("refresh_token") or "").strip()
        if not rt:
            raise ValueError("Google 未返回 refresh_token，请确认授权链接带 prompt=consent 并重新授权")
        return {"refresh_token": rt, "scope": data.get("scope", "")}

    def get_access_token(self) -> str:
        if self._access_token and time.monotonic() < self._token_exp - 60:
            return self._access_token
        if not self.client_id or not self.client_secret or not self.refresh_token:
            raise ValueError("Google Drive 凭据不完整（需填写 Client ID、Client Secret 与 Refresh Token）")
        body = urllib.parse.urlencode({
            "client_id": self.client_id,
            "client_secret": self.client_secret,
            "refresh_token": self.refresh_token,
            "grant_type": "refresh_token",
        }).encode("utf-8")
        req = urllib.request.Request(
            self.TOKEN_URL,
            data=body,
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                data = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", "replace")[:300]
            raise ValueError(f"刷新 Google Access Token 失败 (HTTP {exc.code}): {detail}") from exc
        except urllib.error.URLError as exc:
            raise ValueError(f"无法连接 Google OAuth 服务器：{exc.reason}") from exc
        tok = str(data.get("access_token") or "").strip()
        if not tok:
            raise ValueError("Google OAuth 未返回有效 access_token")
        self._access_token = tok
        self._token_exp = time.monotonic() + float(data.get("expires_in", 3600))
        return tok

    def _api_json(self, method: str, url: str, payload: dict = None, timeout: int = 30) -> dict:
        tok = self.get_access_token()
        hdrs = {"Authorization": f"Bearer {tok}", "User-Agent": "MailuNotes/1.0"}
        body = None
        if payload is not None:
            body = json.dumps(payload).encode("utf-8")
            hdrs["Content-Type"] = "application/json; charset=utf-8"
        req = urllib.request.Request(url, data=body, headers=hdrs, method=method)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read()
                return json.loads(raw.decode("utf-8")) if raw else {}
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", "replace")[:300]
            raise ValueError(f"Google Drive API 错误 (HTTP {exc.code}): {detail}") from exc
        except urllib.error.URLError as exc:
            raise ValueError(f"无法连接 Google Drive：{exc.reason}") from exc

    def about(self) -> dict:
        return self._api_json("GET", f"{self.ABOUT_URL}?fields=user(emailAddress,displayName),storageQuota")

    def ensure_folder(self) -> str:
        if self.folder_id:
            return self.folder_id
        safe_name = self.folder_name.replace("'", "\\'")
        q = urllib.parse.quote(f"name='{safe_name}' and mimeType='application/vnd.google-apps.folder' and trashed=false", safe="")
        res = self._api_json("GET", f"{self.FILES_URL}?q={q}&fields=files(id,name)&pageSize=5")
        files = res.get("files") or []
        if files:
            self.folder_id = files[0]["id"]
            return self.folder_id
        created = self._api_json("POST", f"{self.FILES_URL}?fields=id,name", {
            "name": self.folder_name,
            "mimeType": "application/vnd.google-apps.folder",
        })
        self.folder_id = created["id"]
        return self.folder_id

    def upload_resumable(self, local_path: Path, filename: str, mime_type: str = "application/zip") -> dict:
        folder_id = self.ensure_folder()
        file_size = local_path.stat().st_size
        tok = self.get_access_token()
        meta = json.dumps({"name": filename, "parents": [folder_id]}).encode("utf-8")
        init_req = urllib.request.Request(
            f"{self.UPLOAD_URL}?uploadType=resumable&fields=id,name,size,createdTime,webViewLink",
            data=meta,
            headers={
                "Authorization": f"Bearer {tok}",
                "Content-Type": "application/json; charset=UTF-8",
                "X-Upload-Content-Type": mime_type,
                "X-Upload-Content-Length": str(file_size),
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(init_req, timeout=30) as resp:
                upload_uri = resp.headers.get("Location")
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", "replace")[:300]
            raise ValueError(f"初始化 Google Drive 上传失败 (HTTP {exc.code}): {detail}") from exc
        if not upload_uri:
            raise ValueError("Google Drive 未返回上传会话地址")

        chunk_size = 4 * 1024 * 1024  # 4 MB streaming chunks (multiple of 256 KiB)
        offset = 0
        final_meta = None
        with local_path.open("rb") as fh:
            while offset < file_size:
                chunk = fh.read(chunk_size)
                if not chunk:
                    break
                end = offset + len(chunk) - 1
                put_req = urllib.request.Request(
                    upload_uri,
                    data=chunk,
                    headers={
                        "Content-Type": mime_type,
                        "Content-Length": str(len(chunk)),
                        "Content-Range": f"bytes {offset}-{end}/{file_size}",
                    },
                    method="PUT",
                )
                try:
                    with urllib.request.urlopen(put_req, timeout=120) as resp:
                        raw = resp.read()
                        if raw:
                            final_meta = json.loads(raw.decode("utf-8"))
                except urllib.error.HTTPError as exc:
                    if exc.code == 308:
                        pass  # Resume Incomplete: expected between chunks
                    else:
                        detail = exc.read().decode("utf-8", "replace")[:300]
                        raise ValueError(f"Google Drive 分片上传失败 (HTTP {exc.code}): {detail}") from exc
                offset += len(chunk)
        return final_meta or {"name": filename, "size": str(file_size)}

    def list_backups(self, limit: int = 30) -> list:
        folder_id = self.ensure_folder()
        q = urllib.parse.quote(f"'{folder_id}' in parents and trashed=false", safe="")
        url = (
            f"{self.FILES_URL}?q={q}&orderBy=createdTime%20desc&pageSize={min(100, max(1, int(limit)))}"
            f"&fields=files(id,name,size,createdTime,webViewLink)"
        )
        res = self._api_json("GET", url)
        return res.get("files") or []

    def download_to(self, file_id: str, dest_path: Path):
        if not re.fullmatch(r"[A-Za-z0-9_-]{8,128}", str(file_id or "")):
            raise ValueError("Google Drive 文件 ID 无效")
        tok = self.get_access_token()
        req = urllib.request.Request(
            f"{self.FILES_URL}/{file_id}?alt=media",
            headers={"Authorization": f"Bearer {tok}", "User-Agent": "MailuNotes/1.0"},
            method="GET",
        )
        try:
            with urllib.request.urlopen(req, timeout=180) as resp, dest_path.open("wb") as out:
                shutil.copyfileobj(resp, out, length=1024 * 1024)
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", "replace")[:300]
            raise ValueError(f"从 Google Drive 下载备份失败 (HTTP {exc.code}): {detail}") from exc

    def delete_file(self, file_id: str):
        if not re.fullmatch(r"[A-Za-z0-9_-]{8,128}", str(file_id or "")):
            raise ValueError("Google Drive 文件 ID 无效")
        self._api_json("DELETE", f"{self.FILES_URL}/{file_id}")

    def prune_old(self, keep_count: int):
        keep = max(1, int(keep_count or 10))
        files = [f for f in self.list_backups(limit=100) if str(f.get("name", "")).startswith("mailu-notes-backup-")]
        for old in files[keep:]:
            try:
                self.delete_file(old["id"])
            except Exception:
                pass
