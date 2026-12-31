#!/usr/bin/env python3
"""Modern, clean UI templates for Mailu Cloud Notes:
1. NOTES_APP_HTML   -> Imported from notes_app_html.py (Flagship SiYuan workspace + mobile app layout)
2. NOTES_ADMIN_HTML -> Admin console for domain/user permissions, quotas, S3/WebDAV presets & snapshots, and Baota-style Google Drive OAuth backup
"""

from notes_app_html import NOTES_APP_HTML

NOTES_ADMIN_HTML = r"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>云笔记权限、跨服存储与谷歌网盘备份</title>
<style>
:root{--ink:#1e293b;--muted:#64748b;--line:#e2e8f0;--accent:#4f6ef7;--accent-soft:#eef2ff;--ok:#059669;--ok-soft:#ecfdf5;--warn:#b45309;--warn-soft:#fffbeb;--danger:#e11d48;--danger-soft:#fff1f2;--card:#fff;--bg:#f8fafc}
html[data-theme="dark"]{--ink:#e5edf8;--muted:#94a3b8;--line:#1f2a3d;--accent:#6b8afd;--accent-soft:rgba(107,138,253,.16);--ok:#34d399;--ok-soft:rgba(16,185,129,.16);--warn:#fbbf24;--warn-soft:rgba(245,158,11,.16);--danger:#fb7185;--danger-soft:rgba(244,63,94,.16);--card:#111827;--bg:#0b0f17}
*{box-sizing:border-box}
html,body{max-width:100vw;overflow-x:hidden}
body{margin:0;background:var(--bg);color:var(--ink);font:14px/1.55 Inter,system-ui,-apple-system,"Microsoft YaHei",sans-serif}
header{padding:20px 24px 16px;background:var(--card);border-bottom:1px solid var(--line);display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
header h1{margin:4px 0 0;font-size:21px;font-weight:700}header p{margin:4px 0 0;font-size:12.5px;color:var(--muted)}
main{max-width:1520px;margin:0 auto;padding:20px 24px 40px}
.kpis{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-bottom:18px}
.kpi{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:15px 18px}
.kpi small{display:block;color:var(--muted);font-size:12px;margin-bottom:5px}.kpi strong{font-size:23px;font-weight:700;letter-spacing:-.4px}.kpi .sub{font-size:11.5px;color:var(--muted);margin-top:4px}
.tabs{display:flex;gap:6px;border-bottom:1px solid var(--line);margin-bottom:16px;flex-wrap:wrap}
.tab-btn{padding:10px 16px;border:0;border-bottom:2px solid transparent;background:transparent;color:var(--muted);font-weight:600;cursor:pointer;font-size:13.5px}
.tab-btn.active{color:var(--accent);border-bottom-color:var(--accent)}
.tab-pane{display:none}.tab-pane.active{display:block}
.panel{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:18px 20px;margin-bottom:16px}
.panel-head{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-bottom:14px}
.panel-head h2{margin:0;font-size:16px;font-weight:650}
.grid-2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.grid-3{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.field-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px 14px}
.field-grid .full{grid-column:1/-1}
label{display:block;font-size:12px;color:var(--muted);margin-bottom:5px}
input:not([type=checkbox]):not([type=radio]),select,textarea{width:100%;height:37px;padding:0 10px;border:1px solid var(--line);border-radius:7px;background:var(--card);color:var(--ink);font:inherit}
textarea{height:auto;padding:9px 10px;min-height:84px;resize:vertical}
.btn{height:35px;padding:0 14px;border:1px solid var(--accent);border-radius:7px;background:var(--accent);color:#fff;font-size:13px;font-weight:500;cursor:pointer;display:inline-flex;align-items:center;gap:6px;text-decoration:none}
.btn:hover{filter:brightness(.94)}.btn:disabled{opacity:.45;cursor:not-allowed}
.btn.soft{background:var(--card);color:var(--ink);border-color:var(--line)}.btn.soft:hover{border-color:var(--accent);color:var(--accent)}
.btn.danger{background:var(--danger-soft);color:var(--danger);border-color:rgba(225,29,72,.3)}.btn.danger:hover{background:var(--danger);color:#fff}
.btn.ok{background:var(--ok);border-color:var(--ok);color:#fff}
.btn.sm{height:29px;padding:0 10px;font-size:12px}
.badge{display:inline-flex;align-items:center;padding:2px 8px;border-radius:99px;font-size:11.5px;font-weight:600;white-space:nowrap}
.badge.ok{background:var(--ok-soft);color:var(--ok)}.badge.off{background:var(--bg);color:var(--muted);border:1px solid var(--line)}.badge.info{background:var(--accent-soft);color:var(--accent)}.badge.warn{background:var(--warn-soft);color:var(--warn)}
.table-wrap{max-width:100%;overflow-x:auto;-webkit-overflow-scrolling:touch;border:1px solid var(--line);border-radius:8px}
table{width:100%;border-collapse:collapse;font-size:13px}
th,td{padding:10px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:middle}
th{background:var(--bg);color:var(--muted);font-size:12px;font-weight:600;white-space:nowrap}
tbody tr:last-child td{border-bottom:0}
.backend-card{border:1.5px solid var(--line);border-radius:10px;padding:14px;cursor:pointer;transition:all .14s;position:relative}
.backend-card.active{border-color:var(--accent);background:var(--accent-soft)}
.backend-card h3{margin:0 0 4px;font-size:14.5px;display:flex;align-items:center;justify-content:space-between;gap:6px}.backend-card p{margin:0;font-size:12px;color:var(--muted)}
.preset-bar{display:flex;align-items:center;gap:6px;flex-wrap:wrap;margin-bottom:8px}
.preset-chip{height:27px;padding:0 10px;border:1px solid var(--line);border-radius:99px;background:var(--bg);color:var(--ink);font-size:12px;cursor:pointer;display:inline-flex;align-items:center;gap:4px}
.preset-chip:hover{border-color:var(--accent);color:var(--accent);background:var(--accent-soft)}
.status-msg{min-height:22px;margin:0 0 12px;font-size:13px;color:var(--muted)}.status-msg.ok{color:var(--ok)}.status-msg.err{color:var(--danger)}
.guide-box{padding:12px 14px;border:1px solid var(--line);border-left:3px solid var(--accent);border-radius:8px;background:var(--bg);font-size:12.5px;line-height:1.68;margin-bottom:14px}
.guide-box code{padding:1px 5px;border-radius:4px;background:var(--card);border:1px solid var(--line);font-size:12px}
.copy-row{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-top:8px;padding:8px 10px;border:1px solid var(--line);border-radius:8px;background:var(--card);max-width:100%}
.copy-row code{flex:1 1 200px;min-width:0;border:0;background:transparent;padding:0;font-family:ui-monospace,Consolas,monospace;font-size:12.5px;word-break:break-all;color:var(--ink)}
.mode-switch{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin-bottom:10px}
.mode-card{min-width:0;padding:10px 12px;border:1.5px solid var(--line);border-radius:8px;cursor:pointer;background:var(--bg)}
.mode-card.active{border-color:var(--accent);background:var(--accent-soft)}
.mode-card strong{display:block;font-size:13px;margin-bottom:2px}
.mode-card small{color:var(--muted);font-size:11.5px}
.toolbar{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.err-log{margin-top:8px;padding:8px 10px;border:1px solid rgba(225,29,72,.3);border-radius:7px;background:var(--danger-soft);color:var(--danger);font-size:12px;white-space:pre-wrap;display:none}
/* High-specificity overrides against shared flow-tools.css */
body.flow-tools a.btn,body.flow-tools button.btn{background:var(--accent)!important;color:#fff!important;border:1px solid var(--accent)!important;box-shadow:none!important}
body.flow-tools a.btn:hover,body.flow-tools button.btn:hover{filter:brightness(.94);color:#fff!important}
body.flow-tools a.btn.soft,body.flow-tools button.btn.soft{background:var(--card)!important;color:var(--ink)!important;border:1px solid var(--line)!important}
body.flow-tools a.btn.soft:hover,body.flow-tools button.btn.soft:hover{border-color:var(--accent)!important;color:var(--accent)!important}
body.flow-tools button.btn.danger{background:var(--danger-soft)!important;color:var(--danger)!important;border:1px solid rgba(225,29,72,.3)!important}
body.flow-tools button.btn.danger:hover{background:var(--danger)!important;color:#fff!important}
body.flow-tools button.btn.ok,body.flow-tools #btn-backup-gd,body.flow-tools #btn-rb-now{background:var(--ok)!important;border-color:var(--ok)!important;color:#fff!important}
body.flow-tools button.preset-chip{background:var(--bg)!important;color:var(--ink)!important;border:1px solid var(--line)!important;box-shadow:none!important}
body.flow-tools button.preset-chip:hover{border-color:var(--accent)!important;color:var(--accent)!important;background:var(--accent-soft)!important}
body.flow-tools .tabs button.tab-btn{background:transparent!important;border:0!important;border-bottom:2px solid transparent!important;border-radius:0!important;color:var(--muted)!important;box-shadow:none!important}
body.flow-tools .tabs button.tab-btn.active{color:var(--accent)!important;border-bottom-color:var(--accent)!important;background:transparent!important}
@media(max-width:1100px){.kpis{grid-template-columns:repeat(2,minmax(0,1fr))}.grid-2,.grid-3,.field-grid,.mode-switch{grid-template-columns:1fr}}
@media(max-width:760px){header{padding:14px 14px}header h1{font-size:18px}main{padding:12px 12px 28px}.kpis{grid-template-columns:1fr}.panel{padding:14px}.tabs{overflow-x:auto;flex-wrap:nowrap;-webkit-overflow-scrolling:touch;scrollbar-width:none}.tab-btn{white-space:nowrap;flex:none;padding:9px 12px;font-size:13px}.toolbar{gap:6px}.btn{font-size:12.5px;padding:0 11px}.copy-row code{flex-basis:100%}input:not([type=checkbox]):not([type=radio]),select,textarea{font-size:16px}}
</style>
</head>
<body>
<header>
  <div>
    <a href="../" style="font-size:12px;color:var(--accent);text-decoration:none">← 返回邮件工作台</a>
    <h1>云笔记权限、跨服存储与谷歌网盘备份中心</h1>
    <p>按域名 / 单邮箱精细化开启云笔记权限与配额 · S3/WebDAV 跨服务器实时存储与全量快照备份 · 宝塔式 Google Drive 极简授权备份</p>
  </div>
  <div class="toolbar">
    <a class="btn" href="/notes/">打开我的云笔记</a>
    <button id="btn-reload-all" class="btn soft" type="button">刷新数据</button>
  </div>
</header>

<main id="notes-admin-root">
  <div id="status-msg" class="status-msg" role="status" aria-live="polite">正在加载云笔记管理数据…</div>

  <section class="kpis">
    <div class="kpi"><small>已授权邮箱 / 全站邮箱</small><strong id="kpi-users">0 / 0</strong><div class="sub" id="kpi-domains">覆盖 0 个托管域名</div></div>
    <div class="kpi"><small>全站文档 / 文件总数</small><strong id="kpi-items">0 / 0</strong><div class="sub">独立 WAL + FTS5 索引库</div></div>
    <div class="kpi"><small>云笔记已用空间 / 红线上限</small><strong id="kpi-space">0 MB</strong><div class="sub" id="kpi-disk">正在读取磁盘安全水位…</div></div>
    <div class="kpi"><small>实时存储后端 / 云端备份</small><strong id="kpi-backend">本地存储</strong><div class="sub" id="kpi-gdrive">Google Drive 未配置</div></div>
  </section>

  <nav class="tabs">
    <button class="tab-btn active" data-tab="perms">域名与单邮箱权限</button>
    <button class="tab-btn" data-tab="storage">跨服存储与远端快照备份</button>
    <button class="tab-btn" data-tab="gdrive">Google Drive 谷歌网盘备份</button>
  </nav>

  <!-- Tab 1: Permissions -->
  <section id="pane-perms" class="tab-pane active">
    <div class="panel">
      <div class="panel-head">
        <div><h2>全局默认策略（未单独配置的域名与邮箱生效）</h2></div>
        <button id="btn-save-global" class="btn sm" type="button">保存全局默认</button>
      </div>
      <div class="grid-3">
        <div><label>全局默认状态</label><select id="g-enabled"><option value="0">默认关闭（推荐：按需为域名或邮箱开通）</option><option value="1">全站默认开启</option></select></div>
        <div><label>默认单邮箱配额（MB）</label><input id="g-quota" type="number" min="5" max="102400" value="50"></div>
        <div><label>默认单文件上限（MB）</label><input id="g-maxfile" type="number" min="1" max="200" value="10"></div>
      </div>
    </div>

    <div class="panel">
      <div class="panel-head"><h2>按域名批量授权与配额策略</h2><span style="font-size:12px;color:var(--muted)">优先级：单邮箱覆写 &gt; 域名策略 &gt; 全局默认</span></div>
      <div class="table-wrap">
        <table>
          <thead><tr><th>域名</th><th>邮箱数</th><th>域名默认开关</th><th>单邮箱配额 (MB)</th><th>单文件上限 (MB)</th><th>操作</th></tr></thead>
          <tbody id="domain-rows"></tbody>
        </table>
      </div>
    </div>

    <div class="panel">
      <div class="panel-head">
        <h2>按单个邮箱精细授权、配额覆写与数据清理</h2>
        <div class="toolbar">
          <select id="u-filter-dom" style="width:auto;height:32px"><option value="">全部域名</option></select>
          <input id="u-filter-q" type="search" placeholder="搜索邮箱…" style="width:190px;height:32px">
          <button id="u-batch-allow" class="btn sm" disabled>批量开通</button>
          <button id="u-batch-deny" class="btn soft sm" disabled>批量禁用</button>
          <button id="u-batch-inherit" class="btn soft sm" disabled>恢复继承域名</button>
          <button id="u-batch-purge" class="btn danger sm" disabled>批量清空笔记数据</button>
        </div>
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr><th style="width:32px"><input id="u-all" type="checkbox"></th><th>邮箱地址</th><th>当前生效状态</th><th>策略来源</th><th>文档 / 文件</th><th>空间占用 / 配额</th><th>单邮箱操作</th></tr></thead>
          <tbody id="user-rows"></tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- Tab 2: Cross-server Storage, Presets, Migration & Remote Snapshots -->
  <section id="pane-storage" class="tab-pane">
    <div class="panel">
      <div class="panel-head">
        <h2>实时文件存储后端（支持跨服务器共享、实时存取与异地容灾）</h2>
        <span id="active-backend-badge" class="badge ok">当前生效：本地存储</span>
      </div>
      <div class="grid-3" style="margin-bottom:16px">
        <div class="backend-card active" data-backend="local">
          <h3><span>本地服务器存储</span><span class="badge off" id="b-tag-local">本机</span></h3>
          <p>存于 <code>/opt/mail-control/notes_files</code>，零延迟，受磁盘安全红线保护</p>
        </div>
        <div class="backend-card" data-backend="s3">
          <h3><span>S3 / R2 兼容对象存储</span><span class="badge info" id="b-tag-s3">推荐跨服</span></h3>
          <p>点击展开配置 Cloudflare R2 / 阿里云 OSS / 腾讯云 COS / MinIO / AWS S3 / Backblaze B2</p>
        </div>
        <div class="backend-card" data-backend="webdav">
          <h3><span>WebDAV 跨服存储</span><span class="badge info" id="b-tag-webdav">多服通用</span></h3>
          <p>点击展开配置 Alist / OpenList / Nextcloud / 宝塔或任意 VPS 的 Nginx WebDAV</p>
        </div>
      </div>

      <div class="field-grid" style="margin-bottom:14px">
        <div><label>全站云笔记总空间硬上限（MB）</label><input id="st-max-total" type="number" min="50" max="1048576" value="1024"></div>
        <div><label>本机磁盘最低安全预留（GB，低于此值停止新上传保护邮局）</label><input id="st-min-free" type="number" step="0.5" min="0.5" max="100" value="2"></div>
      </div>

      <div id="cfg-s3-box" style="display:none;padding-top:14px;border-top:1px solid var(--line);margin-bottom:14px">
        <div class="preset-bar">
          <span style="font-size:12px;color:var(--muted);font-weight:600">一键填充服务商规则：</span>
          <button class="preset-chip" type="button" data-s3-preset="r2">Cloudflare R2（免费 10GB）</button>
          <button class="preset-chip" type="button" data-s3-preset="oss">阿里云 OSS</button>
          <button class="preset-chip" type="button" data-s3-preset="cos">腾讯云 COS</button>
          <button class="preset-chip" type="button" data-s3-preset="b2">Backblaze B2</button>
          <button class="preset-chip" type="button" data-s3-preset="minio">自建 MinIO</button>
          <button class="preset-chip" type="button" data-s3-preset="aws">AWS S3</button>
        </div>
        <div id="s3-rule-hint" class="guide-box" style="margin-bottom:12px">
          <b>S3 / R2 地址规则说明：</b>Endpoint 填写 <code>https://服务商域名</code>（末尾无需加 Bucket 名），例如 Cloudflare R2 为 <code>https://&lt;你的AccountID&gt;.r2.cloudflarestorage.com</code>、Region 填 <code>auto</code>、开启 Path-Style；阿里云 OSS / 腾讯云 COS 建议关闭 Path-Style 并填写地域外网 Endpoint。
        </div>
        <div class="field-grid">
          <div class="full"><label>S3 / R2 Endpoint 地址</label><input id="s3-endpoint" placeholder="例如 https://<account_id>.r2.cloudflarestorage.com"></div>
          <div><label>Bucket 桶名</label><input id="s3-bucket" placeholder="例如 mailu-notes"></div>
          <div><label>Region（R2 填 auto，阿里云如 cn-hongkong）</label><input id="s3-region" value="auto"></div>
          <div><label>Access Key ID</label><input id="s3-ak" autocomplete="off"></div>
          <div><label>Secret Access Key</label><input id="s3-sk" type="password" autocomplete="new-password" placeholder="未修改保留原值"></div>
          <div><label>对象路径前缀（自动隔离目录）</label><input id="s3-prefix" value="mailu-notes/"></div>
          <div style="display:flex;align-items:center;padding-top:18px"><label style="display:inline-flex;align-items:center;gap:6px;margin:0;cursor:pointer;color:var(--ink)"><input id="s3-pathstyle" type="checkbox" checked>使用 Path-Style（R2 / MinIO / B2 开启，OSS / COS 关闭）</label></div>
        </div>
      </div>

      <div id="cfg-webdav-box" style="display:none;padding-top:14px;border-top:1px solid var(--line);margin-bottom:14px">
        <div class="preset-bar">
          <span style="font-size:12px;color:var(--muted);font-weight:600">一键填充 WebDAV 规则：</span>
          <button class="preset-chip" type="button" data-wd-preset="alist">Alist / OpenList</button>
          <button class="preset-chip" type="button" data-wd-preset="nextcloud">Nextcloud / OwnCloud</button>
          <button class="preset-chip" type="button" data-wd-preset="vps">另一台 VPS / 宝塔 WebDAV</button>
        </div>
        <div id="wd-rule-hint" class="guide-box" style="margin-bottom:12px">
          <b>WebDAV 地址规则说明：</b>必须以 <code>https://</code> 或 <code>http://</code> 开头，指向可读写目录。例如 Alist 为 <code>https://你的域名/dav/mailu-notes</code>（用户需开启 WebDAV 读取/管理权限）；Nextcloud 为 <code>https://你的域名/remote.php/dav/files/用户名/mailu-notes</code>（建议使用应用专用密码）。
        </div>
        <div class="field-grid">
          <div class="full"><label>WebDAV 目录 URL</label><input id="wd-url" placeholder="例如 https://dav.example.com/dav/mailu-notes"></div>
          <div><label>用户名</label><input id="wd-user" autocomplete="off"></div>
          <div><label>密码 / 应用令牌</label><input id="wd-pass" type="password" autocomplete="new-password" placeholder="未修改保留原值"></div>
        </div>
      </div>

      <div class="toolbar">
        <button id="btn-save-storage" class="btn" type="button">保存并生效存储配置</button>
        <button id="btn-test-storage" class="btn soft" type="button">真实读写回环测试</button>
        <span id="storage-test-msg" style="font-size:12.5px;color:var(--muted)"></span>
      </div>
    </div>

    <!-- Real Remote S3/WebDAV Full Snapshot Backup & Restore -->
    <div class="panel">
      <div class="panel-head">
        <div>
          <h2>远端 S3 / WebDAV 全站笔记快照备份与一键还原（文档 + 代码 + HTML + 附件全量容灾）</h2>
          <div id="rb-last-info" style="font-size:12px;color:var(--muted);margin-top:3px">不仅同步附件，更支持将全站笔记库定时打包至远端 S3 / WebDAV 的 <code>_backups/</code> 目录并随时还原</div>
        </div>
        <div class="toolbar">
          <button id="btn-rb-list" class="btn soft sm" type="button">刷新远端快照</button>
          <button id="btn-rb-batch-del" class="btn danger sm" type="button" disabled>批量删除快照</button>
        </div>
      </div>
      <div class="field-grid" style="margin-bottom:12px">
        <div><label>远端快照目标</label><select id="rb-target"><option value="s3">S3 / R2 对象存储</option><option value="webdav">WebDAV 跨服存储</option></select></div>
        <div><label>定时自动快照周期</label><select id="rb-schedule"><option value="off">关闭（仅手动触发）</option><option value="6h">每 6 小时自动快照</option><option value="daily">每天自动快照</option><option value="weekly">每周自动快照</option></select></div>
        <div><label>远端保留最近份数（超限自动清理）</label><input id="rb-keep" type="number" min="1" max="100" value="10"></div>
        <div style="display:flex;align-items:center;gap:16px;padding-top:18px;flex-wrap:wrap">
          <label style="display:inline-flex;align-items:center;gap:6px;margin:0;cursor:pointer;color:var(--ink)"><input id="rb-enabled" type="checkbox">启用定时远端快照</label>
          <label style="display:inline-flex;align-items:center;gap:6px;margin:0;cursor:pointer;color:var(--ink)"><input id="rb-inc-files" type="checkbox" checked>包含全部附件</label>
        </div>
      </div>
      <div class="toolbar" style="margin-bottom:14px">
        <button id="btn-save-rb" class="btn soft" type="button">保存快照计划</button>
        <button id="btn-rb-now" class="btn ok" type="button">立即全量快照到远端</button>
        <span id="rb-msg" style="font-size:12.5px;color:var(--muted)"></span>
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr><th style="width:32px"><input id="rb-all" type="checkbox"></th><th>远端快照文件名</th><th>大小</th><th>更新时间</th><th>操作</th></tr></thead>
          <tbody id="rb-rows"><tr><td colspan="5" style="text-align:center;padding:22px;color:var(--muted)">配置上方 S3 或 WebDAV 后，点击「立即全量快照到远端」或「刷新远端快照」即可管理异地备份</td></tr></tbody>
        </table>
      </div>
    </div>

    <div class="grid-2">
      <div class="panel">
        <div class="panel-head"><h2>一键转存 / 迁移已有附件到目标后端</h2></div>
        <p style="margin:0 0 12px;font-size:12.5px;color:var(--muted)">自动逐个校验 SHA-256 完整性并迁移所有已保存文件，平滑切换不中断在线访问。</p>
        <div id="backend-dist-text" style="font-size:12.5px;margin-bottom:12px;color:var(--ink)"></div>
        <div class="field-grid" style="margin-bottom:12px">
          <div><label>目标存储后端</label><select id="mig-target"><option value="s3">迁移至 S3 / R2 对象存储</option><option value="webdav">迁移至 WebDAV 远端服务器</option><option value="local">迁移回本机服务器存储</option></select></div>
          <div style="display:flex;align-items:center;padding-top:18px"><label style="display:inline-flex;align-items:center;gap:6px;margin:0;cursor:pointer;color:var(--ink)"><input id="mig-del-src" type="checkbox">校验成功后删除源端旧副本</label></div>
        </div>
        <div class="toolbar">
          <button id="btn-start-migrate" class="btn" type="button">开始全量迁移转存</button>
          <span id="mig-status" style="font-size:12.5px;color:var(--muted)"></span>
        </div>
        <div id="mig-errors" class="err-log"></div>
      </div>

      <div class="panel">
        <div class="panel-head"><h2>跨服务器可移植归档包（一键搬家 / 离线导入）</h2></div>
        <p style="margin:0 0 12px;font-size:12.5px;color:var(--muted)">归档包包含全站策略、全部邮箱的规范 Markdown/HTML/代码目录树与原始附件，可随时导入至任意新服务器。</p>
        <div class="toolbar">
          <a class="btn" href="../api/notes-admin/export-all">导出全站可移植归档包 (.zip)</a>
          <button id="btn-import-all" class="btn soft" type="button">上传归档包全量导入恢复</button>
          <input id="import-all-input" type="file" accept=".zip" hidden>
        </div>
      </div>
    </div>
  </section>

  <!-- Tab 3: Google Drive Backup (Baota-Style Simplified OAuth) -->
  <section id="pane-gdrive" class="tab-pane">
    <div class="panel">
      <div class="panel-head">
        <div>
          <h2>Google Drive（谷歌网盘）宝塔式直连授权与定时备份</h2>
          <div id="gd-sched-info" style="font-size:12px;color:var(--muted);margin-top:3px">后台定时调度线程运行中 · 零第三方中转，直连官方 Google Drive API v3</div>
        </div>
        <div class="toolbar">
          <a class="btn soft sm" href="https://console.cloud.google.com/apis/credentials" target="_blank" rel="noreferrer noopener">打开 Google Cloud 凭据页 ↗</a>
          <button id="btn-gd-import-file" class="btn soft sm" type="button">导入 credentials.json / Token</button>
          <input id="gd-json-file" type="file" accept=".json,application/json" hidden>
        </div>
      </div>

      <div class="guide-box">
        <b>宝塔式 2 步极简授权指南（零中转、一次授权永久自动续签）：</b><br>
        ① 在 <a href="https://console.cloud.google.com/apis/library/drive.googleapis.com" target="_blank" rel="noreferrer noopener">Google Cloud Console</a> 开启 <code>Google Drive API</code>，在「凭据 → 创建 OAuth 客户端 ID」选择 <b>Web 应用</b>（或桌面应用），下载 <code>credentials.json</code> 直接点击右上角<b>「导入 credentials.json」</b>自动填入，或手动粘贴 Client ID / Secret；<br>
        ② 若使用<b>站内自动回调模式（推荐，同宝塔体验）</b>，请将下方本机回调地址添加到 Google OAuth 客户端的「已获授权的重定向 URI」，点击「一键打开 Google 授权」同意后自动跳回本站完成保存，<b>无需手动复制任何链接或 code</b>！
        <div class="copy-row">
          <span class="badge info">本机站内回调 URI</span>
          <code id="gd-callback-uri">正在计算当前站点回调地址…</code>
          <button id="btn-copy-cb" class="btn soft sm" type="button">复制回调地址</button>
        </div>
      </div>

      <!-- Quick paste JSON box (collapsible) -->
      <details style="margin-bottom:14px">
        <summary style="cursor:pointer;font-size:12.5px;color:var(--accent);font-weight:600">已有宝塔谷歌网盘 Token / rclone JSON / credentials.json 文本？点此粘贴一键解析导入</summary>
        <div style="margin-top:8px;display:flex;flex-direction:column;gap:8px">
          <textarea id="gd-json-text" placeholder='粘贴 Google Cloud 下载的 credentials.json，或包含 client_id / client_secret / refresh_token 的 JSON 文本…'></textarea>
          <div class="toolbar">
            <button id="btn-gd-parse-text" class="btn sm" type="button">解析并自动填入（含 Refresh Token 时自动保存）</button>
          </div>
        </div>
      </details>

      <div class="field-grid" style="margin-bottom:14px">
        <div><label>Google OAuth Client ID</label><input id="gd-cid" placeholder="xxx.apps.googleusercontent.com"></div>
        <div><label>Google OAuth Client Secret</label><input id="gd-csec" type="password" autocomplete="new-password" placeholder="未修改保留原值"></div>

        <div class="full">
          <label>选择授权方式（已有 Refresh Token 可直接跳过此步）</label>
          <div class="mode-switch">
            <div class="mode-card active" data-gdmode="callback">
              <strong>模式 A：站内自动回调（推荐 · 类宝塔一键完成）</strong>
              <small>需把上方「本机站内回调 URI」填入 Google Web 应用客户端；打开授权页同意后自动回传保存</small>
            </div>
            <div class="mode-card" data-gdmode="localhost">
              <strong>模式 B：桌面应用粘贴地址（免配回调域名）</strong>
              <small>创建「桌面应用」客户端；授权后浏览器跳转到 <code>http://localhost/?code=...</code>，复制整段网址粘贴到下方换取</small>
            </div>
          </div>
          <div class="toolbar">
            <button id="btn-gd-authurl" class="btn sm" type="button">① 打开 Google 授权页</button>
            <input id="gd-code" placeholder="模式 B：粘贴授权后跳转的 http://localhost/?code=... 或纯 code" style="flex:1;height:32px;display:none">
            <button id="btn-gd-exchange" class="btn soft sm" type="button" style="display:none">② 换取并保存 Refresh Token</button>
          </div>
        </div>

        <div class="full"><label>Refresh Token（永久令牌 · 授权成功后自动填入保存）</label><input id="gd-rt" type="password" autocomplete="new-password" placeholder="授权后自动保存，也可手动粘贴"></div>
        <div><label>谷歌网盘备份目录名称（留空 Folder ID 时自动创建）</label><input id="gd-fname" value="Mailu-Notes-Backups"></div>
        <div><label>指定 Folder ID（可选，留空自动识别）</label><input id="gd-fid" placeholder="留空自动在网盘根目录创建 Mailu-Notes-Backups"></div>
        <div><label>定时自动备份周期</label><select id="gd-schedule"><option value="off">关闭（仅手动备份）</option><option value="6h">每 6 小时自动备份</option><option value="daily">每天自动备份</option><option value="weekly">每周自动备份</option></select></div>
        <div><label>云端保留最近备份份数（超限自动清理旧备份）</label><input id="gd-keep" type="number" min="1" max="100" value="10"></div>
        <div class="full" style="display:flex;gap:18px;flex-wrap:wrap">
          <label style="display:inline-flex;align-items:center;gap:6px;margin:0;cursor:pointer;color:var(--ink)"><input id="gd-enabled" type="checkbox">启用 Google Drive 自动定时备份</label>
          <label style="display:inline-flex;align-items:center;gap:6px;margin:0;cursor:pointer;color:var(--ink)"><input id="gd-inc-files" type="checkbox" checked>备份包中包含用户上传的全部附件文件</label>
        </div>
      </div>
      <div class="toolbar">
        <button id="btn-save-gd" class="btn" type="button">保存 Google Drive 配置</button>
        <button id="btn-test-gd" class="btn soft" type="button">测试网盘连接与余量</button>
        <button id="btn-backup-gd" class="btn ok" type="button">立即全量备份到谷歌网盘</button>
        <span id="gd-msg" style="font-size:12.5px;color:var(--muted)"></span>
      </div>
    </div>

    <div class="panel">
      <div class="panel-head">
        <h2>谷歌网盘历史备份列表（支持一键拉取还原与清理）</h2>
        <div class="toolbar">
          <button id="btn-gd-list" class="btn soft sm" type="button">刷新云端列表</button>
          <button id="btn-gd-batch-del" class="btn danger sm" type="button" disabled>批量删除云端备份</button>
        </div>
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr><th style="width:32px"><input id="gd-all" type="checkbox"></th><th>备份文件名</th><th>大小</th><th>备份时间</th><th>操作</th></tr></thead>
          <tbody id="gd-rows"><tr><td colspan="5" style="text-align:center;padding:24px;color:var(--muted)">配置 Google Drive 凭据后点击「刷新云端列表」查看</td></tr></tbody>
        </table>
      </div>
    </div>
  </section>
</main>

<script>
(function(){
'use strict';
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const fmtSize=b=>{b=Number(b)||0;const u=['B','KB','MB','GB'];let i=0;while(b>=1024&&i<u.length-1){b/=1024;i++}return b.toFixed(i?2:0)+' '+u[i]};
const base=location.pathname.endsWith('/')?'../api/notes-admin/':'./api/notes-admin/';
const callbackUri=new URL(base+'gdrive/callback',location.href).href;
$('#gd-callback-uri').textContent=callbackUri;

let data=null,selectedUsers=new Set(),selectedGd=new Set(),selectedRb=new Set(),activeBackend='local',gdMode='callback',migPoll=null;

async function api(path,options){
  const r=await fetch(base+path,Object.assign({credentials:'same-origin',cache:'no-store'},options||{}));
  const j=await r.json().catch(()=>({error:r.statusText}));
  if(!r.ok)throw Error(j.error||r.statusText);
  return j;
}
function setMsg(txt,kind=''){const el=$('#status-msg');el.textContent=txt;el.className='status-msg'+(kind?' '+kind:'')}

function activateTab(tab){
  $$('.tab-btn').forEach(x=>x.classList.toggle('active',x.dataset.tab===tab));
  $$('.tab-pane').forEach(x=>x.classList.toggle('active',x.id==='pane-'+tab));
  if(tab==='gdrive'&&data?.storage_config?.gdrive?.has_refresh_token)loadGdBackups();
}
$$('.tab-btn').forEach(b=>b.onclick=()=>activateTab(b.dataset.tab));

function selectBackendCard(b){
  activeBackend=b;
  $$('.backend-card').forEach(c=>c.classList.toggle('active',c.dataset.backend===b));
  $('#cfg-s3-box').style.display=b==='s3'?'block':'none';
  $('#cfg-webdav-box').style.display=b==='webdav'?'block':'none';
}
$$('.backend-card').forEach(c=>c.onclick=()=>selectBackendCard(c.dataset.backend));

// S3 / WebDAV Provider Presets
const S3_PRESETS={
  r2:{endpoint:'https://<你的AccountID>.r2.cloudflarestorage.com',region:'auto',path_style:true,hint:'<b>Cloudflare R2 填写规则：</b>在 Cloudflare 控制台 → R2 → 概览右侧复制 Account ID，Endpoint 填 <code>https://&lt;AccountID&gt;.r2.cloudflarestorage.com</code>；Region 填 <code>auto</code>；务必勾选 Path-Style；在「管理 R2 API 令牌」创建具有对象读写权限的 Key。'},
  oss:{endpoint:'https://oss-cn-hongkong.aliyuncs.com',region:'oss-cn-hongkong',path_style:false,hint:'<b>阿里云 OSS 填写规则：</b>Endpoint 填对应地域外网节点（如 <code>https://oss-cn-hongkong.aliyuncs.com</code>），Bucket 单独填在下方；<b>建议取消勾选 Path-Style</b>（使用 Virtual-Hosted 模式）。'},
  cos:{endpoint:'https://cos.ap-hongkong.myqcloud.com',region:'ap-hongkong',path_style:false,hint:'<b>腾讯云 COS 填写规则：</b>Endpoint 填 <code>https://cos.&lt;地域&gt;.myqcloud.com</code>，Bucket 填带 APPID 的完整桶名（如 <code>mailu-1250000000</code>），<b>取消勾选 Path-Style</b>。'},
  b2:{endpoint:'https://s3.us-west-004.backblazeb2.com',region:'us-west-004',path_style:true,hint:'<b>Backblaze B2 填写规则：</b>在 B2 Bucket 详情复制 S3 Compatible Endpoint（如 <code>https://s3.us-west-004.backblazeb2.com</code>），Region 填中间地域段，勾选 Path-Style。'},
  minio:{endpoint:'https://s3.your-server.com:9000',region:'us-east-1',path_style:true,hint:'<b>自建 MinIO 填写规则：</b>填写 MinIO API 地址（非控制台端口），Region 默认填 <code>us-east-1</code>，勾选 Path-Style。'},
  aws:{endpoint:'https://s3.ap-southeast-1.amazonaws.com',region:'ap-southeast-1',path_style:false,hint:'<b>AWS S3 填写规则：</b>填写对应区域 S3 Endpoint，Region 与区域一致，取消勾选 Path-Style。'}
};
const WD_PRESETS={
  alist:{url:'https://你的Alist域名/dav/mailu-notes',hint:'<b>Alist / OpenList 规则：</b>地址必须包含 <code>/dav/</code> 路径前缀，如 <code>https://pan.example.com/dav/mailu-notes</code>；在 Alist 后台给该用户勾选「WebDAV 读取 + WebDAV 管理」权限。'},
  nextcloud:{url:'https://你的Nextcloud域名/remote.php/dav/files/用户名/mailu-notes',hint:'<b>Nextcloud 规则：</b>地址格式固定为 <code>https://域名/remote.php/dav/files/&lt;用户名&gt;/&lt;目录&gt;</code>，密码推荐在 Nextcloud「安全 → 设备与应用密码」生成专用令牌。'},
  vps:{url:'https://另一台VPS域名/webdav/mailu-notes',hint:'<b>自建 Nginx / 宝塔 WebDAV 规则：</b>需在目标服务器开启 <code>dav_methods PUT DELETE MKCOL COPY MOVE; dav_ext_methods PROPFIND OPTIONS;</code> 并配置 Basic Auth 账号密码。'}
};
$$('[data-s3-preset]').forEach(b=>b.onclick=()=>{
  const p=S3_PRESETS[b.dataset.s3Preset];if(!p)return;
  $('#s3-endpoint').value=p.endpoint;$('#s3-region').value=p.region;$('#s3-pathstyle').checked=p.path_style;
  $('#s3-rule-hint').innerHTML=p.hint;
  setMsg(`已载入 ${b.textContent} 参数模板，请替换占位符与密钥后点击「真实读写回环测试」`,'ok');
});
$$('[data-wd-preset]').forEach(b=>b.onclick=()=>{
  const p=WD_PRESETS[b.dataset.wdPreset];if(!p)return;
  $('#wd-url').value=p.url;$('#wd-rule-hint').innerHTML=p.hint;
  setMsg(`已载入 ${b.textContent} 地址规则，请替换域名与账号后点击「真实读写回环测试」`,'ok');
});

// Google Drive Auth Mode Switch
function setGdMode(m){
  gdMode=m;
  $$('[data-gdmode]').forEach(c=>c.classList.toggle('active',c.dataset.gdmode===m));
  $('#gd-code').style.display=m==='localhost'?'block':'none';
  $('#btn-gd-exchange').style.display=m==='localhost'?'inline-flex':'none';
  $('#btn-gd-authurl').textContent=m==='callback'?'① 一键打开 Google 授权（自动回填保存）':'① 打开 Google 授权页（手动粘贴跳转 URL）';
}
$$('[data-gdmode]').forEach(c=>c.onclick=()=>setGdMode(c.dataset.gdmode));
setGdMode('callback');

$('#btn-copy-cb').onclick=()=>{
  navigator.clipboard.writeText(callbackUri).then(()=>setMsg('已复制站内回调地址，请粘贴到 Google OAuth 客户端的重定向 URI 中','ok')).catch(()=>prompt('复制以下回调地址：',callbackUri));
};

window.addEventListener('message',e=>{
  if(e.origin===location.origin&&e.data?.type==='mc-gdrive-ok'){
    setMsg('Google Drive 授权成功，Refresh Token 已自动保存！','ok');
    loadOverview().then(()=>loadGdBackups());
  }
});

function renderUsers(){
  const dom=$('#u-filter-dom').value,q=($('#u-filter-q').value||'').trim().toLowerCase();
  const rows=(data?.users||[]).filter(u=>(!dom||u.domain===dom)&&(!q||u.email.toLowerCase().includes(q)));
  const srcMap={user:'单邮箱覆写',domain:'继承域名',global:'全局默认'};
  $('#user-rows').innerHTML=rows.length?rows.map(u=>`<tr>
    <td><input type="checkbox" data-uchk="${esc(u.email)}" ${selectedUsers.has(u.email)?'checked':''}></td>
    <td><b>${esc(u.email)}</b>${u.global_admin?' <span class="badge info">管理员</span>':''}${u.account_enabled?'':' <span class="badge warn">邮箱已停用</span>'}</td>
    <td>${u.effective_enabled?'<span class="badge ok">已开启</span>':'<span class="badge off">未开启</span>'}</td>
    <td><span style="font-size:12px;color:var(--muted)">${srcMap[u.policy_source]||u.policy_source}</span></td>
    <td>${u.notes_count} 篇 / ${u.files_count} 文件</td>
    <td><b>${fmtSize(u.used_bytes)}</b> / ${u.quota_mb} MB</td>
    <td style="white-space:nowrap">
      <button class="btn ${u.effective_enabled?'soft':' '} sm" data-utoggle="${esc(u.email)}" data-next="${u.effective_enabled?'deny':'allow'}">${u.effective_enabled?'禁用':'开通'}</button>
      <button class="btn soft sm" data-uquota="${esc(u.email)}" data-cur="${u.override_quota_mb??u.quota_mb}">配额</button>
      ${u.policy_source==='user'?`<button class="btn soft sm" data-uinherit="${esc(u.email)}">恢复继承</button>`:''}
      ${(u.notes_count||u.files_count)?`<button class="btn danger sm" data-upurge="${esc(u.email)}">清空数据</button>`:''}
    </td>
  </tr>`).join(''):'<tr><td colspan="7" style="text-align:center;padding:24px;color:var(--muted)">没有匹配的邮箱</td></tr>';
  const n=selectedUsers.size;
  ['#u-batch-allow','#u-batch-deny','#u-batch-inherit','#u-batch-purge'].forEach(s=>$(s).disabled=!n);
  $('#u-all').checked=rows.length>0&&n===rows.length;
}

function renderOverview(j){
  data=j;
  const s=j.summary||{};
  $('#kpi-users').textContent=`${s.enabled_users||0} / ${s.total_users||0}`;
  $('#kpi-domains').textContent=`覆盖 ${s.total_domains||0} 个托管域名`;
  $('#kpi-items').textContent=`${s.total_notes||0} / ${s.total_files||0}`;
  $('#kpi-space').textContent=`${fmtSize(s.total_bytes||0)} / ${s.max_total_mb||1024} MB`;
  if(s.disk?.free)$('#kpi-disk').textContent=`服务器根分区剩余 ${(s.disk.free/1073741824).toFixed(2)} GB`;
  else if(s.disk?.warning)$('#kpi-disk').textContent=s.disk.warning;
  const bMap={local:'本地存储',s3:'S3 / R2 对象存储',webdav:'WebDAV 远端存储'};
  $('#kpi-backend').textContent=bMap[s.active_backend]||s.active_backend;
  $('#active-backend-badge').textContent='当前生效：'+(bMap[s.active_backend]||s.active_backend);

  const gd=j.storage_config?.gdrive||{};
  $('#kpi-gdrive').textContent=gd.last_backup_at?`谷歌网盘：${new Date(gd.last_backup_at*1000).toLocaleString()} (${gd.last_status})`:(gd.has_refresh_token?'Google Drive 已授权，待备份':'Google Drive 未配置');
  $('#gd-sched-info').textContent=`调度器状态：${gd.enabled&&gd.schedule!=='off'?('已开启 ('+gd.schedule+')'):'手动模式'}${gd.last_backup_at?' · 上次备份 '+new Date(gd.last_backup_at*1000).toLocaleString()+' ['+(gd.last_status||'ok')+']':''}${gd.last_error?' · 上次异常：'+gd.last_error:''}`;

  const rb=j.storage_config?.remote_backup||{};
  $('#rb-target').value=rb.target||(s.active_backend==='webdav'?'webdav':'s3');
  $('#rb-schedule').value=rb.schedule||'off';
  $('#rb-keep').value=rb.keep_count||10;
  $('#rb-enabled').checked=!!rb.enabled;
  $('#rb-inc-files').checked=rb.include_files!==false;
  if(rb.last_backup_at){
    $('#rb-last-info').textContent=`上次远端快照 (${(rb.target||'').toUpperCase()})：${new Date(rb.last_backup_at*1000).toLocaleString()} · 状态 ${rb.last_status||'ok'}${rb.last_error?' · '+rb.last_error:''}`;
  }

  const gp=j.global_policy||{};
  $('#g-enabled').value=gp.default_enabled?'1':'0';
  $('#g-quota').value=gp.default_quota_mb||50;
  $('#g-maxfile').value=gp.default_max_file_mb||10;

  $('#domain-rows').innerHTML=(j.domains||[]).map(d=>`<tr data-drow="${esc(d.domain)}">
    <td><b>${esc(d.domain)}</b></td>
    <td>${d.users_count} 个</td>
    <td><select class="d-en" style="width:120px;height:31px"><option value="1" ${d.enabled?'selected':''}>开启</option><option value="0" ${!d.enabled?'selected':''}>关闭</option></select></td>
    <td><input class="d-q" type="number" min="5" max="102400" value="${d.quota_mb}" style="width:110px;height:31px"></td>
    <td><input class="d-f" type="number" min="1" max="200" value="${d.max_file_mb}" style="width:110px;height:31px"></td>
    <td><button class="btn sm" data-dsave="${esc(d.domain)}">保存域名策略</button></td>
  </tr>`).join('');

  const curDom=$('#u-filter-dom').value;
  $('#u-filter-dom').innerHTML='<option value="">全部域名</option>'+(j.domains||[]).map(d=>`<option value="${esc(d.domain)}">${esc(d.domain)}</option>`).join('');
  $('#u-filter-dom').value=curDom;
  renderUsers();

  const sc=j.storage_config||{};
  selectBackendCard(sc.backend||'local');
  $('#st-max-total').value=sc.max_total_mb||1024;
  $('#st-min-free').value=sc.min_free_disk_gb||2;
  $('#s3-endpoint').value=sc.s3?.endpoint||'';
  $('#s3-bucket').value=sc.s3?.bucket||'';
  $('#s3-region').value=sc.s3?.region||'auto';
  $('#s3-ak').value=sc.s3?.access_key||'';
  $('#s3-sk').value=sc.s3?.secret_key||'';
  $('#s3-prefix').value=sc.s3?.prefix||'mailu-notes/';
  $('#s3-pathstyle').checked=sc.s3?.path_style!==false;
  $('#wd-url').value=sc.webdav?.base_url||'';
  $('#wd-user').value=sc.webdav?.username||'';
  $('#wd-pass').value=sc.webdav?.password||'';

  const dist=s.backend_distribution||{};
  const distParts=Object.entries(dist).map(([k,v])=>`${bMap[k]||k}：<b>${v.count}</b> 个文件 (${fmtSize(v.bytes)})`);
  $('#backend-dist-text').innerHTML='当前文件分布：'+(distParts.length?distParts.join(' · '):'<span style="color:var(--muted)">暂无已上传文件</span>');

  $('#gd-cid').value=gd.client_id||'';
  $('#gd-csec').value=gd.client_secret||'';
  $('#gd-rt').value=gd.refresh_token||'';
  $('#gd-fname').value=gd.folder_name||'Mailu-Notes-Backups';
  $('#gd-fid').value=gd.folder_id||'';
  $('#gd-schedule').value=gd.schedule||'off';
  $('#gd-keep').value=gd.keep_count||10;
  $('#gd-enabled').checked=!!gd.enabled;
  $('#gd-inc-files').checked=gd.include_files!==false;
  if(j.migration?.running)pollMigration();
}

async function loadOverview(){
  try{
    const j=await api('overview');
    renderOverview(j);
    const qs=new URLSearchParams(location.search);
    if(qs.get('gd_ok')==='1'){
      activateTab('gdrive');
      setMsg('Google Drive 授权回调已完成，Refresh Token 已自动保存！','ok');
      history.replaceState(null,'',location.pathname+'?tab=gdrive');
    }else if(qs.get('tab')){
      activateTab(qs.get('tab'));
      setMsg('云笔记与存储备份状态已同步','ok');
    }else{
      setMsg('云笔记与存储备份状态已同步','ok');
    }
  }catch(e){setMsg(e.message,'err')}
}

async function loadRemoteBackups(){
  const target=$('#rb-target').value;
  $('#rb-msg').textContent='正在读取远端快照列表…';$('#rb-msg').style.color='var(--muted)';
  try{
    const j=await api('remote/backups?target='+encodeURIComponent(target));
    const arr=j.backups||[];
    selectedRb.clear();
    $('#rb-rows').innerHTML=arr.length?arr.map(f=>`<tr>
      <td><input type="checkbox" data-rbchk="${esc(f.key)}"></td>
      <td><b>${esc(f.name)}</b> <span style="font-size:11.5px;color:var(--muted)">(${esc(f.key)})</span></td>
      <td>${fmtSize(f.size)}</td>
      <td>${esc(f.modified||'—')}</td>
      <td style="white-space:nowrap">
        <button class="btn soft sm" data-rb-restore="${esc(f.key)}" data-rb-name="${esc(f.name)}">从此快照还原</button>
        <button class="btn danger sm" data-rb-del="${esc(f.key)}">删除</button>
      </td>
    </tr>`).join(''):`<tr><td colspan="5" style="text-align:center;padding:22px;color:var(--muted)">远端 ${target.toUpperCase()} 的 _backups/ 目录中暂无快照文件</td></tr>`;
    $('#btn-rb-batch-del').disabled=true;
    $('#rb-msg').textContent=`已刷新远端 ${target.toUpperCase()} 快照（共 ${arr.length} 份）`;$('#rb-msg').style.color='var(--ok)';
  }catch(e){$('#rb-msg').textContent=e.message;$('#rb-msg').style.color='var(--danger)'}
}

async function loadGdBackups(){
  try{
    const j=await api('gdrive/backups');
    const arr=j.backups||[];
    selectedGd.clear();
    $('#gd-rows').innerHTML=arr.length?arr.map(f=>`<tr>
      <td><input type="checkbox" data-gdchk="${esc(f.id)}"></td>
      <td><b>${esc(f.name)}</b>${f.webViewLink?` <a href="${esc(f.webViewLink)}" target="_blank" rel="noreferrer noopener" style="font-size:12px">在网盘查看 ↗</a>`:''}</td>
      <td>${fmtSize(f.size)}</td>
      <td>${esc(f.createdTime||'—')}</td>
      <td style="white-space:nowrap">
        <button class="btn soft sm" data-gd-restore="${esc(f.id)}" data-gd-name="${esc(f.name)}">从此备份还原</button>
        <button class="btn danger sm" data-gd-del="${esc(f.id)}">删除</button>
      </td>
    </tr>`).join(''):'<tr><td colspan="5" style="text-align:center;padding:24px;color:var(--muted)">Google Drive 目录中暂无备份文件</td></tr>';
    $('#btn-gd-batch-del').disabled=true;
  }catch(e){$('#gd-msg').textContent=e.message;$('#gd-msg').style.color='var(--danger)'}
}

function pollMigration(){
  clearInterval(migPoll);
  migPoll=setInterval(async()=>{
    try{
      const m=await api('storage/migrate/status');
      $('#mig-status').textContent=`状态：${m.status} · 进度 ${m.done}/${m.total}（跳过 ${m.skipped}，失败 ${m.failed}，已迁移 ${fmtSize(m.bytes_moved)}）`;
      const errEl=$('#mig-errors');
      if(m.errors&&m.errors.length){errEl.style.display='block';errEl.textContent=m.errors.join('\n')}else{errEl.style.display='none'}
      if(!m.running){clearInterval(migPoll);migPoll=null;loadOverview()}
    }catch(_){clearInterval(migPoll);migPoll=null}
  },1200);
}

// Handlers
$('#btn-reload-all').onclick=loadOverview;
$('#u-filter-dom').onchange=renderUsers;
$('#u-filter-q').oninput=renderUsers;
$('#btn-save-global').onclick=async()=>{
  try{await api('policy/global',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({default_enabled:$('#g-enabled').value==='1',default_quota_mb:Number($('#g-quota').value),default_max_file_mb:Number($('#g-maxfile').value)})});await loadOverview();setMsg('全局默认策略已保存','ok')}catch(e){setMsg(e.message,'err')}
};

document.addEventListener('click',async e=>{
  const ds=e.target.closest('[data-dsave]');
  if(ds){
    const tr=ds.closest('tr');
    try{await api('policy/domain',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({domain:ds.dataset.dsave,enabled:tr.querySelector('.d-en').value==='1',quota_mb:Number(tr.querySelector('.d-q').value),max_file_mb:Number(tr.querySelector('.d-f').value)})});await loadOverview();setMsg(`域名 ${ds.dataset.dsave} 权限策略已更新`,'ok')}catch(err){setMsg(err.message,'err')}
    return;
  }
  const ut=e.target.closest('[data-utoggle]');
  if(ut){
    try{await api('policy/user',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({mailbox:ut.dataset.utoggle,mode:ut.dataset.next})});await loadOverview();setMsg(`已更新 ${ut.dataset.utoggle} 的云笔记权限`,'ok')}catch(err){setMsg(err.message,'err')}
    return;
  }
  const ui=e.target.closest('[data-uinherit]');
  if(ui){
    try{await api('policy/user',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({mailbox:ui.dataset.uinherit,mode:'inherit'})});await loadOverview();setMsg(`已恢复 ${ui.dataset.uinherit} 继承域名策略`,'ok')}catch(err){setMsg(err.message,'err')}
    return;
  }
  const uq=e.target.closest('[data-uquota]');
  if(uq){
    const val=prompt(`设置 ${uq.dataset.uquota} 的专属云笔记配额（MB，留空恢复继承）：`,uq.dataset.cur||'50');
    if(val===null)return;
    const u=data.users.find(x=>x.email===uq.dataset.uquota);
    const mode=u?.override_enabled===true?'allow':(u?.override_enabled===false?'deny':'inherit');
    try{await api('policy/user',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({mailbox:uq.dataset.uquota,mode,quota_mb:val.trim()===''?null:Number(val)})});await loadOverview();setMsg(`已更新 ${uq.dataset.uquota} 配额`,'ok')}catch(err){setMsg(err.message,'err')}
    return;
  }
  const up=e.target.closest('[data-upurge]');
  if(up){
    if(!confirm(`确定永久清空邮箱 ${up.dataset.upurge} 的全部云笔记与文件吗？此操作不可恢复。`))return;
    try{const j=await api('users/data',{method:'DELETE',headers:{'Content-Type':'application/json'},body:JSON.stringify({mailboxes:[up.dataset.upurge],confirm:true})});await loadOverview();setMsg(`已清空 ${up.dataset.upurge}：删除 ${j.deleted_notes} 篇笔记、${j.deleted_files} 个文件`,'ok')}catch(err){setMsg(err.message,'err')}
    return;
  }
  const rbr=e.target.closest('[data-rb-restore]');
  if(rbr){
    if(!confirm(`确定从远端快照「${rbr.dataset.rbName}」拉取并恢复数据吗？（增量合并导入）`))return;
    $('#rb-msg').textContent='正在从远端下载并还原快照…';
    try{const j=await api('remote/restore',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({target:$('#rb-target').value,key:rbr.dataset.rbRestore})});$('#rb-msg').textContent=`还原成功：导入 ${j.notes} 篇笔记、${j.files} 个文件`;$('#rb-msg').style.color='var(--ok)';await loadOverview()}catch(err){$('#rb-msg').textContent=err.message;$('#rb-msg').style.color='var(--danger)'}
    return;
  }
  const rbd=e.target.closest('[data-rb-del]');
  if(rbd){
    if(!confirm('确定从远端存储永久删除该快照文件吗？'))return;
    try{await api('remote/backups',{method:'DELETE',headers:{'Content-Type':'application/json'},body:JSON.stringify({target:$('#rb-target').value,keys:[rbd.dataset.rbDel]})});await loadRemoteBackups();setMsg('已删除远端快照','ok')}catch(err){setMsg(err.message,'err')}
    return;
  }
  const gdr=e.target.closest('[data-gd-restore]');
  if(gdr){
    if(!confirm(`确定从 Google Drive 备份「${gdr.dataset.gdName}」拉取并恢复数据吗？（将以增量合并方式导入到当前系统）`))return;
    $('#gd-msg').textContent='正在从 Google Drive 下载并还原…';
    try{const j=await api('gdrive/restore',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({file_id:gdr.dataset.gdRestore})});$('#gd-msg').textContent=`还原成功：导入 ${j.notes} 篇笔记、${j.files} 个文件`;$('#gd-msg').style.color='var(--ok)';await loadOverview()}catch(err){$('#gd-msg').textContent=err.message;$('#gd-msg').style.color='var(--danger)'}
    return;
  }
  const gdd=e.target.closest('[data-gd-del]');
  if(gdd){
    if(!confirm('确定从 Google Drive 删除该云端备份文件吗？'))return;
    try{await api('gdrive/backups',{method:'DELETE',headers:{'Content-Type':'application/json'},body:JSON.stringify({file_ids:[gdd.dataset.gdDel]})});await loadGdBackups();setMsg('已删除云端备份','ok')}catch(err){setMsg(err.message,'err')}
    return;
  }
});

$('#user-rows').onchange=e=>{const c=e.target.closest('[data-uchk]');if(!c)return;if(c.checked)selectedUsers.add(c.dataset.uchk);else selectedUsers.delete(c.dataset.uchk);renderUsers()};
$('#u-all').onchange=e=>{selectedUsers.clear();if(e.target.checked)$$('[data-uchk]').forEach(c=>selectedUsers.add(c.dataset.uchk));renderUsers()};
async function batchUserPolicy(mode){
  const list=[...selectedUsers];if(!list.length)return;
  try{await api('policy/user',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({mailboxes:list,mode})});selectedUsers.clear();await loadOverview();setMsg(`已批量更新 ${list.length} 个邮箱权限`,'ok')}catch(e){setMsg(e.message,'err')}
}
$('#u-batch-allow').onclick=()=>batchUserPolicy('allow');
$('#u-batch-deny').onclick=()=>batchUserPolicy('deny');
$('#u-batch-inherit').onclick=()=>batchUserPolicy('inherit');
$('#u-batch-purge').onclick=async()=>{
  const list=[...selectedUsers];if(!list.length)return;
  if(!confirm(`确定永久清空所选 ${list.length} 个邮箱的全部云笔记与文件吗？此操作不可恢复！`))return;
  try{const j=await api('users/data',{method:'DELETE',headers:{'Content-Type':'application/json'},body:JSON.stringify({mailboxes:list,confirm:true})});selectedUsers.clear();await loadOverview();setMsg(`已清空 ${list.length} 个邮箱：删除 ${j.deleted_notes} 篇笔记、${j.deleted_files} 个文件`,'ok')}catch(e){setMsg(e.message,'err')}
};

function readStoragePayload(){
  return {
    backend:activeBackend,
    max_total_mb:Number($('#st-max-total').value||1024),
    min_free_disk_gb:Number($('#st-min-free').value||2),
    s3:{endpoint:$('#s3-endpoint').value.trim(),bucket:$('#s3-bucket').value.trim(),region:$('#s3-region').value.trim()||'auto',access_key:$('#s3-ak').value.trim(),secret_key:$('#s3-sk').value,prefix:$('#s3-prefix').value.trim(),path_style:$('#s3-pathstyle').checked},
    webdav:{base_url:$('#wd-url').value.trim(),username:$('#wd-user').value.trim(),password:$('#wd-pass').value}
  };
}
$('#btn-save-storage').onclick=async()=>{
  try{await api('storage/config',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(readStoragePayload())});await loadOverview();setMsg('实时存储配置已保存生效','ok')}catch(e){setMsg(e.message,'err')}
};
$('#btn-test-storage').onclick=async()=>{
  $('#storage-test-msg').textContent='正在执行真实读写回环测试…';$('#storage-test-msg').style.color='var(--muted)';
  try{const j=await api('storage/test',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(readStoragePayload())});$('#storage-test-msg').textContent=j.latency_ms?`连通且 PUT/GET/DELETE 校验通过 (${j.latency_ms} ms)`:`本地存储正常（剩余 ${j.free_gb} GB）`;$('#storage-test-msg').style.color='var(--ok)'}catch(e){$('#storage-test-msg').textContent=e.message;$('#storage-test-msg').style.color='var(--danger)'}
};

// Remote Snapshot handlers
$('#btn-save-rb').onclick=async()=>{
  try{
    await api('storage/config',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({remote_backup:{
      enabled:$('#rb-enabled').checked,target:$('#rb-target').value,schedule:$('#rb-schedule').value,
      keep_count:Number($('#rb-keep').value||10),include_files:$('#rb-inc-files').checked
    }})});
    await loadOverview();$('#rb-msg').textContent='远端快照定时计划已保存';$('#rb-msg').style.color='var(--ok)';
  }catch(e){$('#rb-msg').textContent=e.message;$('#rb-msg').style.color='var(--danger)'}
};
$('#btn-rb-now').onclick=async()=>{
  $('#btn-rb-now').disabled=true;$('#rb-msg').textContent='正在打包全站云笔记并上传至远端存储…';$('#rb-msg').style.color='var(--muted)';
  try{
    const j=await api('remote/backup',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({target:$('#rb-target').value,include_files:$('#rb-inc-files').checked})});
    $('#rb-msg').textContent=`快照备份成功：${j.name} (${fmtSize(j.stats?.size)}，耗时 ${j.elapsed_ms} ms)`;$('#rb-msg').style.color='var(--ok)';
    await loadOverview();await loadRemoteBackups();
  }catch(e){$('#rb-msg').textContent=e.message;$('#rb-msg').style.color='var(--danger)'}finally{$('#btn-rb-now').disabled=false}
};
$('#btn-rb-list').onclick=loadRemoteBackups;
$('#rb-rows').onchange=e=>{const c=e.target.closest('[data-rbchk]');if(!c)return;if(c.checked)selectedRb.add(c.dataset.rbchk);else selectedRb.delete(c.dataset.rbchk);$('#btn-rb-batch-del').disabled=!selectedRb.size};
$('#rb-all').onchange=e=>{selectedRb.clear();$$('[data-rbchk]').forEach(c=>{c.checked=e.target.checked;if(e.target.checked)selectedRb.add(c.dataset.rbchk)});$('#btn-rb-batch-del').disabled=!selectedRb.size};
$('#btn-rb-batch-del').onclick=async()=>{
  const keys=[...selectedRb];if(!keys.length)return;
  if(!confirm(`确定从远端存储永久删除所选 ${keys.length} 份快照吗？`))return;
  try{await api('remote/backups',{method:'DELETE',headers:{'Content-Type':'application/json'},body:JSON.stringify({target:$('#rb-target').value,keys})});await loadRemoteBackups();setMsg(`已删除 ${keys.length} 份远端快照`,'ok')}catch(e){setMsg(e.message,'err')}
};

$('#btn-start-migrate').onclick=async()=>{
  const target=$('#mig-target').value,del=$('#mig-del-src').checked;
  if(!confirm(`确认将所有已上传文件迁移到 ${target} 吗？${del?'（迁移校验通过后将删除源端副本）':''}`))return;
  try{await api('storage/migrate',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({target_backend:target,delete_source:del})});$('#mig-status').textContent='迁移任务已启动…';pollMigration()}catch(e){$('#mig-status').textContent=e.message}
};
$('#btn-import-all').onclick=()=>$('#import-all-input').click();
$('#import-all-input').onchange=async e=>{
  const f=e.target.files?.[0];e.target.value='';if(!f)return;
  if(!confirm(`确认从归档包「${f.name}」全量导入云笔记与文件吗？`))return;
  const fd=new FormData();fd.append('file',f,f.name);
  try{const r=await fetch(base+'import-all',{method:'POST',body:fd,credentials:'same-origin'});const j=await r.json();if(!r.ok)throw Error(j.error||r.statusText);await loadOverview();setMsg(`全量导入完成：${j.notebooks} 个笔记本、${j.notes} 篇文档、${j.files} 个文件`,'ok')}catch(err){setMsg(err.message,'err')}
};

// Google Drive JSON Import & OAuth handlers
async function parseAndApplyGdJson(rawText){
  try{
    const j=await api('gdrive/parse-json',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({json_text:rawText,auto_save:true})});
    if(j.client_id)$('#gd-cid').value=j.client_id;
    if(j.has_client_secret)$('#gd-csec').value='********';
    if(j.has_refresh_token)$('#gd-rt').value='********';
    if(j.kind==='installed')setGdMode('localhost');
    else if(j.kind==='web')setGdMode('callback');
    $('#gd-msg').textContent=`解析成功 (${j.kind}) 并已自动保存${j.has_refresh_token?'（含永久 Refresh Token，可直接测试连接）':'，请点击「打开 Google 授权页」完成授权'}`;
    $('#gd-msg').style.color='var(--ok)';
    await loadOverview();
  }catch(e){$('#gd-msg').textContent=e.message;$('#gd-msg').style.color='var(--danger)'}
}
$('#btn-gd-import-file').onclick=()=>$('#gd-json-file').click();
$('#gd-json-file').onchange=async e=>{const f=e.target.files?.[0];e.target.value='';if(!f)return;parseAndApplyGdJson(await f.text())};
$('#btn-gd-parse-text').onclick=()=>parseAndApplyGdJson($('#gd-json-text').value);

function readGdrivePayload(){
  return {gdrive:{enabled:$('#gd-enabled').checked,client_id:$('#gd-cid').value.trim(),client_secret:$('#gd-csec').value,refresh_token:$('#gd-rt').value,folder_name:$('#gd-fname').value.trim()||'Mailu-Notes-Backups',folder_id:$('#gd-fid').value.trim(),schedule:$('#gd-schedule').value,keep_count:Number($('#gd-keep').value||10),include_files:$('#gd-inc-files').checked}};
}
$('#btn-gd-authurl').onclick=async()=>{
  try{
    const payload={mode:gdMode,client_id:$('#gd-cid').value.trim(),client_secret:$('#gd-csec').value,redirect_uri:gdMode==='callback'?callbackUri:'http://localhost'};
    const j=await api('gdrive/auth-url',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});
    window.open(j.url,'_blank','noopener,noreferrer');
    $('#gd-msg').textContent=gdMode==='callback'
      ?'已打开 Google 授权页，同意授权后将自动跳回本站并保存 Refresh Token（请确保已把上方回调 URI 加入 Google 控制台）'
      :'已打开 Google 授权页，请完成授权后将跳转地址 http://localhost/?code=... 粘贴到右侧输入框';
    $('#gd-msg').style.color='var(--accent)';
  }catch(e){$('#gd-msg').textContent=e.message;$('#gd-msg').style.color='var(--danger)'}
};
$('#btn-gd-exchange').onclick=async()=>{
  try{const j=await api('gdrive/exchange-code',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({client_id:$('#gd-cid').value.trim(),client_secret:$('#gd-csec').value,code:$('#gd-code').value.trim(),redirect_uri:'http://localhost'})});$('#gd-rt').value='********';$('#gd-code').value='';$('#gd-msg').textContent='Refresh Token 换取并自动保存成功！可点击「测试网盘连接」验证';$('#gd-msg').style.color='var(--ok)';await loadOverview()}catch(e){$('#gd-msg').textContent=e.message;$('#gd-msg').style.color='var(--danger)'}
};
$('#btn-save-gd').onclick=async()=>{
  try{await api('storage/config',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(readGdrivePayload())});await loadOverview();$('#gd-msg').textContent='Google Drive 备份配置已保存';$('#gd-msg').style.color='var(--ok)'}catch(e){$('#gd-msg').textContent=e.message;$('#gd-msg').style.color='var(--danger)'}
};
$('#btn-test-gd').onclick=async()=>{
  $('#gd-msg').textContent='正在连接 Google Drive 验证令牌与配额…';$('#gd-msg').style.color='var(--muted)';
  try{const j=await api('gdrive/test',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(readGdrivePayload().gdrive)});const free=j.quota_limit?` · 已用 ${fmtSize(j.quota_usage)} / ${fmtSize(j.quota_limit)}`:'';$('#gd-msg').textContent=`连接成功 (${j.latency_ms} ms) · 账号 ${j.email||j.display_name}${free}`;$('#gd-msg').style.color='var(--ok)';loadGdBackups()}catch(e){$('#gd-msg').textContent=e.message;$('#gd-msg').style.color='var(--danger)'}
};
$('#btn-backup-gd').onclick=async()=>{
  $('#btn-backup-gd').disabled=true;$('#gd-msg').textContent='正在打包全站云笔记并分片上传至 Google Drive…';$('#gd-msg').style.color='var(--muted)';
  try{const j=await api('gdrive/backup',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({include_files:$('#gd-inc-files').checked})});$('#gd-msg').textContent=`备份成功：${j.file?.name} (${fmtSize(j.stats?.size)}，耗时 ${j.elapsed_ms} ms)`;$('#gd-msg').style.color='var(--ok)';await loadOverview();await loadGdBackups()}catch(e){$('#gd-msg').textContent=e.message;$('#gd-msg').style.color='var(--danger)'}finally{$('#btn-backup-gd').disabled=false}
};
$('#btn-gd-list').onclick=loadGdBackups;
$('#gd-rows').onchange=e=>{const c=e.target.closest('[data-gdchk]');if(!c)return;if(c.checked)selectedGd.add(c.dataset.gdchk);else selectedGd.delete(c.dataset.gdchk);$('#btn-gd-batch-del').disabled=!selectedGd.size};
$('#gd-all').onchange=e=>{selectedGd.clear();$$('[data-gdchk]').forEach(c=>{c.checked=e.target.checked;if(e.target.checked)selectedGd.add(c.dataset.gdchk)});$('#btn-gd-batch-del').disabled=!selectedGd.size};
$('#btn-gd-batch-del').onclick=async()=>{
  const ids=[...selectedGd];if(!ids.length)return;
  if(!confirm(`确定从 Google Drive 永久删除所选 ${ids.length} 个云端备份吗？`))return;
  try{await api('gdrive/backups',{method:'DELETE',headers:{'Content-Type':'application/json'},body:JSON.stringify({file_ids:ids})});await loadGdBackups();setMsg(`已删除 ${ids.length} 个云端备份`,'ok')}catch(e){setMsg(e.message,'err')}
};

loadOverview();
})();
</script>
</body>
</html>
"""
