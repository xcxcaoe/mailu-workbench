# Mailu 邮局与邮件工作台（Mailu Workbench）

基于 **Mailu 2024.06**（Postfix + Dovecot + Rspamd + SnappyMail + Unbound + Nginx）构建的自托管企业邮局增强套件。在保留 Mailu 原生管理后台与安全体系的前提下，新增**邮件工作台（9 大核心模块）**、**投递护航反拉黑引擎**、**现代登录页与深浅色主题**、**域名全量抄送**、**全站统一附件策略**及**外部发件 API**。

---

## 一、当前邮局核心功能

### 1. 底层邮局架构（Mailu 2024.06）
- **SMTP / IMAP / POP3 收发**：Postfix + Dovecot，支持 25/465/587（SMTP）及 110/995/143/993（POP3/IMAP）。
- **反垃圾与反病毒**：Rspamd 实时过滤，支持通过工作台动态增删发件人/域名黑白名单并即时生效（`HUP` 重载）。
- **网页邮箱**：集成 SnappyMail，与管理后台统一「秩序蓝白」界面风格并支持 SSO 单点登录，内置 `mail-control-upload` 插件同步全站附件限制与上传进度审计。
- **独立 DNS 解析**：Unbound（`172.20.0.254`）保障 SPF/DKIM/DMARC 校验稳定。
- **域名邮件抄送（`mailu-domain-copy`）**：通过 Postfix `socketmap` 只读守护进程，支持同域/跨域名邮箱抄送规则。

- **现代登录页与浅色 / 深色双主题**：美化 `/sso/login` 与 `/sso/pw_change` 为居中现代卡片（密码显隐、双入口按钮、语言切换），全站工作台、原生 Mailu 管理后台及 Rspamd 统一支持浅色 / Obsidian Dark 深色主题一键切换与首屏防闪烁。
- **CDN 透传防跳源站**：通过 `cdn-proxy.inc` 与 `$effective_host` 保留前端 CDN 域名与真实客户端 IP，避免访问 CDN 域名时重定向回源站主机名。

### 2. 邮件工作台（`/admin/mail-control/`）

| 模块 | 路径 | 核心功能 |
| --- | --- | --- |
| **全局邮件查询** | `/admin/mail-control/global/` | **毫秒级全文搜索**：基于 SQLite WAL + FTS5 `trigram` 增量索引，支持全站所有域名/邮箱/文件夹的毫秒级检索；支持按域名、邮箱前缀、完整邮箱、未读状态、文件夹、日期范围（开始/结束日期）、是否含附件及关键词范围（全部含正文/仅主题/仅正文/仅发件人/仅收件人）筛选；**智能重复邮件合并**：自动按 `Message-ID` 归并跨邮箱/跨文件夹/同邮箱副本（INBOX 优先），支持一键联动删除全部副本，也可随时取消勾选查看原始物理邮件；内置安全 HTML 沙箱预览、纯文本视图、附件下载、一键拉黑/加白及垃圾邮件放行。 |
| **发送邮件查询** | `/admin/mail-control/sent/` | **全站外发邮件统一查询**：聚合 Postfix 外发无侵入归档（`sender_bcc_maps` -> 内网 `172.20.0.1:18082` 接收保存完整 `.eml`）、各邮箱 `.Sent` 文件夹以及 Postfix 投递日志；支持查看通过 SMTP、网页邮箱、v2board/外部系统、自定义发件、营销与发件 API 发出的所有邮件，展示真实投递状态（已送达 / 延迟重试 / 退信失败 / 护航拦截 / 已归档）、队列号、中继服务器与 DSN 回执；支持按发件域名、前缀、收件人、状态、附件、日期与正文关键词毫秒级检索、正文预览、附件下载及归档记录清理。 |
| **投递护航与反拉黑** | `/admin/mail-control/deliverability/` | **全链路进箱率护航中心**：① **注册/找回密码验证码发件身份自动分离**（免改业务代码，DKIM 签名前自动将 `*@example.com` 的验证码/安全邮件转换为 `auth@example.com` 专用发件号并保留原 `Reply-To`，与到期/群发提醒彻底隔离信誉）；② **Postfix 分域名平滑限速**（腾讯/网易慢速队列 `turtle:`、Gmail/主流域礼貌队列 `polite:`）与纯 IPv4 出站、自动修复 `@swift.generated` 异常头；③ **智能外部 SMTP 分流中继与 4xx 自动兜底**（支持 465 SSL / 587 STARTTLS、独立发件域重写、自动保真原邮箱 `Reply-To` 及本机直发遇 4xx 频控秒级自动兜底补发）；④ **硬退信与退订自动熔断名单（Suppression List）**；⑤ **多域名 DNS / PTR / DKIM 公钥匹配体检**（含重复 `_dmarc` / `SPF` 冲突告警）；⑥ **DMARC 聚合报表（RUA）自动解析监控面板**（自动解析 `.xml` / `.zip` / `.gz` 大厂投递合规率、SPF/DKIM 对齐率与伪造源拦截统计）。 |
| **邮件控制** | `/admin/mail-control/` | 单邮箱历史/新邮件分页查询（支持全文/主题/正文/发件人/收件人搜索与重复合并）、Rspamd 黑白名单管理、垃圾/隔离区邮件放行到收件箱（自动联动 `doveadm move` 同步 Dovecot 索引）、邮件详情删除与快捷发信。 |
| **自定义发件** | `/admin/mail-control/custom-send/` | 无需预先创建发件邮箱，即可使用本站任意已配置域名 + 任意邮箱前缀发信；支持显示名称、Reply-To、抄送/密送（**BCC 仅走 SMTP 信封，不写入邮件头，严格保护密送隐私**）、纯文本/HTML、附件即时校验及发送前 Dry-Run 检查。 |
| **附件与存储** | `/admin/mail-control/storage/` | 统一配置全站单个附件上限、附件合计上限与每封邮件最多附件数（同步写入发件工作台与 SnappyMail 网页邮箱）；展示磁盘剩余容量、邮件占用与临时文件占用；实时显示近 100 条上传接收进度；支持按邮件主题、发件人或文件名检索存储文件，并提供受保护期约束的过期临时文件安全清理。 |
| **批量邮箱** | `/admin/mail-control/accounts/` | 按域名查看配额使用情况，批量创建邮箱（支持统一密码或自动生成随机密码、一键复制全部账号密码、导出 CSV、首次登录强制改密），支持邮箱关键词搜索过滤与批量删除（全局管理员账号受保护）。 |
| **邮件营销** | `/admin/mail-control/marketing/` | 营销任务创建/复制/暂停/继续/定时发送/速率限制（每分钟发送上限），支持联系人分组与 CSV/批量导入、HTML 邮件模板管理与变量替换（`{{name}}`、`{{email}}` 等）、打开/点击追踪统计与任务投递详情日志。 |
| **验证码与链接自动提取** | 全局/发送/控制阅读区 | 打开任意邮件自动识别简/繁体中文与英文 4–8 位验证码（OTP）及验证/激活链接，阅读区顶部高亮显示一键复制条。 |
| **发件与只读接码 API** | `/admin/mail-control/marketing/?tab=api` | 管理外部发件 API 密钥（生成、重置、过期时间、IP 白名单、默认模板与发件人绑定），提供单发 `POST /mail-control/api/v1/send`、群发 `POST /mail-control/api/v1/batch-send`，并可选开启只读查信/接码权限（支持邮箱白名单 `*`、`*@域名` 或指定邮箱）提供 `GET /mail-control/api/v1/mails` 与 `GET /mail-control/api/v1/code`；支持 RFC 8058 一键退订头（`List-Unsubscribe` + `/mail-control/unsubscribe`）（支持 `X-API-Key` 或 `Authorization: Bearer` 认证，Nginx 层独立放行免 SSO 拦截），支持打开/点击追踪及在线测试命令生成。 |

---

## 二、目录结构

```text
.
├── mail-control/                  # 邮件工作台后端与覆盖配置
│   ├── mail_control.py            # 工作台主程序（API + UI + SQLite/FTS5 索引）
│   ├── mailu_domain_copy.py       # Postfix socketmap 域名抄送服务
│   ├── requirements.txt           # Python 依赖 (bcrypt)
│   ├── upload-policy.json         # 默认附件上传策略
│   └── overrides/                 # Mailu Admin / SnappyMail 挂载配置
├── webmail-plugin/                # SnappyMail 附件策略与进度同步插件
│   └── mail-control-upload/
├── mailu/                         # Mailu Docker Compose 与 Nginx/服务配置模板
│   ├── docker-compose.yml
│   ├── mailu.env.example          # 脱敏环境变量模板
│   ├── nginx-overrides/           # Mailu front Nginx 注入配置（工作台路由、API 放行、主题）
│   └── overrides/                 # Dovecot / Postfix / Rspamd 覆盖配置
└── systemd/                       # Systemd 服务单元模板
    ├── mail-control.service
    └── mailu-domain-copy.service
```

---

## 三、新服务器从零安装部署指南

### 1. 环境与前置条件
- **操作系统**：Ubuntu 22.04 / 24.04 或 Debian 12（建议 2 GiB 内存以上）
- **基础软件**：`docker`、`docker compose`（v2）、`python3`（>= 3.10，含 `python3-venv` 与 SQLite FTS5）、`git`
- **开放端口**：
  - Web：`80`、`443`
  - 邮件：`25`（**必须确认云厂商已放行 25 端口出站/入站**）、`465`、`587`、`110`、`995`、`143`、`993`
- **DNS 解析配置**：
  - `A` 记录：`mail.example.com` -> 服务器公网 IP
  - `MX` 记录：`example.com` -> `mail.example.com`（优先级 10）
  - `TXT`（SPF）：`v=spf1 mx ~all`
  - `TXT`（DMARC）：`_dmarc.example.com` -> `v=DMARC1; p=quarantine; rua=mailto:postmaster@example.com`
  - `PTR`（反向解析）：在云服务商控制台将服务器 IP 的 rDNS 设置为 `mail.example.com`
  - `DKIM`：在 Mailu 后台创建域名并生成 DKIM 后，将公钥添加到对应域名的 DNS TXT 记录。

### 2. 克隆仓库并准备目录
```bash
git clone https://github.com/xcxcaoe/mailu-workbench.git /tmp/mailu-workbench
mkdir -p /opt/mailu /opt/mail-control
```

### 3. 生成内部代理密钥并配置环境变量
生成随机 64 位十六进制 `MAIL_CONTROL_PROXY_SECRET` 和 16 位 `SECRET_KEY`：
```bash
PROXY_SECRET=$(openssl rand -hex 32)
MAILU_SECRET=$(openssl rand -hex 8)
echo "PROXY_SECRET=$PROXY_SECRET"
echo "MAILU_SECRET=$MAILU_SECRET"
```

部署 `/opt/mailu` 配置：
```bash
cp /tmp/mailu-workbench/mailu/docker-compose.yml /opt/mailu/
cp /tmp/mailu-workbench/mailu/mailu.env.example /opt/mailu/mailu.env
cp -r /tmp/mailu-workbench/mailu/nginx-overrides /opt/mailu/
mkdir -p /opt/mailu/data /opt/mailu/certs
cp -r /tmp/mailu-workbench/mailu/overrides /opt/mailu/data/
```

编辑 `/opt/mailu/mailu.env`，填入你的真实域名、主机名与 `SECRET_KEY`：
- `SECRET_KEY=<上面生成的 MAILU_SECRET>`
- `DOMAIN=example.com`
- `HOSTNAMES=mail.example.com`
- `BIND_ADDRESS4=0.0.0.0`（或服务器公网 IPv4）

将占位符 `__CHANGE_ME_PROXY_SECRET__` 替换为上面生成的 `$PROXY_SECRET`：
```bash
sed -i "s/__CHANGE_ME_PROXY_SECRET__/${PROXY_SECRET}/g" /opt/mailu/nginx-overrides/mail-control.conf
# 如使用 CDN 域名，将 example.com 替换为你的主域名（同时更新 Postfix Swift Message-ID 替换域）
sed -i "s/example\\.com/你的主域名/g; s/example.com/你的主域名/g" /opt/mailu/nginx-overrides/mail-control-admin.conf /opt/mailu/data/overrides/postfix/swift-msgid.pcre /opt/mailu/data/overrides/postfix/outclean-combined.pcre
```

### 4. 部署 `/opt/mail-control` 与 Python 虚拟环境
```bash
cp /tmp/mailu-workbench/mail-control/mail_control.py /opt/mail-control/
cp /tmp/mailu-workbench/mail-control/mailu_domain_copy.py /opt/mail-control/
cp /tmp/mailu-workbench/mail-control/upload-policy.json /opt/mail-control/
cp -r /tmp/mailu-workbench/mail-control/overrides /opt/mail-control/
chmod 750 /opt/mail-control/mail_control.py /opt/mail-control/mailu_domain_copy.py

python3 -m venv /opt/mail-control/venv
/opt/mail-control/venv/bin/pip install --upgrade pip
/opt/mail-control/venv/bin/pip install -r /tmp/mailu-workbench/mail-control/requirements.txt
```

部署 SnappyMail 网页邮箱插件：
```bash
mkdir -p /opt/mailu/data/webmail/_data_/_default_/plugins
cp -r /tmp/mailu-workbench/webmail-plugin/mail-control-upload /opt/mailu/data/webmail/_data_/_default_/plugins/
```

### 5. 配置并启动 Systemd 服务
```bash
cp /tmp/mailu-workbench/systemd/mail-control.service /etc/systemd/system/
cp /tmp/mailu-workbench/systemd/mailu-domain-copy.service /etc/systemd/system/
sed -i "s/__CHANGE_ME_PROXY_SECRET__/${PROXY_SECRET}/g" /etc/systemd/system/mail-control.service

systemctl daemon-reload
```

### 6. 启动 Mailu 容器与工作台服务
```bash
cd /opt/mailu
docker compose up -d
```
等待 `mailu-front-1`、`mailu-admin-1` 等容器状态为 `healthy` 后，创建全局管理员账户并启动工作台服务：
```bash
# 创建全局管理员（按提示输入密码）
docker compose exec admin flask mailu admin admin example.com '你的强密码'

# 启动工作台与域名抄送服务
systemctl enable --now mail-control.service mailu-domain-copy.service
```

### 7. 验证安装
```bash
# 1. 检查容器与服务状态
docker ps
systemctl status mail-control.service mailu-domain-copy.service

# 2. 检查工作台健康接口与外发归档端口
curl -s http://172.20.0.1:18080/healthz
# 预期输出：{"ok": true, "service": "mail-control"}
ss -tlnp | grep 18082
# 预期输出：172.20.0.1:18082 LISTEN

# 3. 检查 Postfix 外发归档配置与 Nginx 外部 API 放行
docker exec mailu-smtp-1 postfix check
docker exec mailu-front-1 nginx -t
curl -sk -X POST https://127.0.0.1/mail-control/api/v1/send -H 'Content-Type: application/json' -d '{}'
# 预期输出：{"error": "API 密钥无效、已停用或已过期"}（HTTP 401，而非 302 跳转登录页）
```
访问 `https://mail.example.com/admin/` 使用管理员账号登录，左侧导航栏即可看到 **「邮件工作台」** 全部功能入口。

---

## 四、安全注意事项
- 切勿将真实的 `mailu.env`、`MAIL_CONTROL_PROXY_SECRET`、`*.db`、`certs/`、`dkim/` 提交到公开仓库。
- 工作台接口仅信任携带正确 `X-Mail-Control-Proxy-Secret` 的 Nginx 内网反代请求（或全局管理员 Basic Auth），公网不可绕过鉴权。
