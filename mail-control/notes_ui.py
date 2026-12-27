#!/usr/bin/env python3
"""Modern, clean UI templates for Mailu Cloud Notes:
1. NOTES_APP_HTML   -> Imported from notes_app_html.py (Flagship SiYuan workspace + mobile app layout)
2. NOTES_ADMIN_HTML -> Admin console for domain/user permissions, quotas, S3/WebDAV migration, and Google Drive backup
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
input:not([type=checkbox]):not([type=radio]),select{width:100%;height:37px;padding:0 10px;border:1px solid var(--line);border-radius:7px;background:var(--card);color:var(--ink);font:inherit}
.btn{height:35px;padding:0 14px;border:1px solid var(--accent);border-radius:7px;background:var(--accent);color:#fff;font-size:13px;font-weight:500;cursor:pointer;display:inline-flex;align-items:center;gap:6px;text-decoration:none}
.btn:hover{filter:brightness(.94)}.btn:disabled{opacity:.45;cursor:not-allowed}
.btn.soft{background:var(--card);color:var(--ink);border-color:var(--line)}.btn.soft:hover{border-color:var(--accent);color:var(--accent)}
.btn.danger{background:var(--danger-soft);color:var(--danger);border-color:rgba(225,29,72,.3)}.btn.danger:hover{background:var(--danger);color:#fff}
.btn.sm{height:29px;padding:0 10px;font-size:12px}
.badge{display:inline-flex;align-items:center;padding:2px 8px;border-radius:99px;font-size:11.5px;font-weight:600;white-space:nowrap}
.badge.ok{background:var(--ok-soft);color:var(--ok)}.badge.off{background:var(--bg);color:var(--muted);border:1px solid var(--line)}.badge.info{background:var(--accent-soft);color:var(--accent)}.badge.warn{background:var(--warn-soft);color:var(--warn)}
.table-wrap{overflow:auto;border:1px solid var(--line);border-radius:8px}
table{width:100%;border-collapse:collapse;font-size:13px}
th,td{padding:10px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:middle}
th{background:var(--bg);color:var(--muted);font-size:12px;font-weight:600;white-space:nowrap}
tbody tr:last-child td{border-bottom:0}
.backend-card{border:1.5px solid var(--line);border-radius:10px;padding:14px;cursor:pointer;transition:all .14s}
.backend-card.active{border-color:var(--accent);background:var(--accent-soft)}
.backend-card h3{margin:0 0 4px;font-size:14.5px}.backend-card p{margin:0;font-size:12px;color:var(--muted)}
.status-msg{min-height:22px;margin:0 0 12px;font-size:13px;color:var(--muted)}.status-msg.ok{color:var(--ok)}.status-msg.err{color:var(--danger)}
.guide-box{padding:12px 14px;border:1px solid var(--line);border-left:3px solid var(--accent);border-radius:8px;background:var(--bg);font-size:12.5px;line-height:1.65;margin-bottom:14px}
.toolbar{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
/* High-specificity overrides against shared flow-tools.css */
body.flow-tools a.btn,body.flow-tools button.btn{background:var(--accent)!important;color:#fff!important;border:1px solid var(--accent)!important;box-shadow:none!important}
body.flow-tools a.btn:hover,body.flow-tools button.btn:hover{filter:brightness(.94);color:#fff!important}
body.flow-tools a.btn.soft,body.flow-tools button.btn.soft{background:var(--card)!important;color:var(--ink)!important;border:1px solid var(--line)!important}
body.flow-tools a.btn.soft:hover,body.flow-tools button.btn.soft:hover{border-color:var(--accent)!important;color:var(--accent)!important}
body.flow-tools button.btn.danger{background:var(--danger-soft)!important;color:var(--danger)!important;border:1px solid rgba(225,29,72,.3)!important}
body.flow-tools button.btn.danger:hover{background:var(--danger)!important;color:#fff!important}
body.flow-tools #btn-backup-gd{background:var(--ok)!important;border-color:var(--ok)!important;color:#fff!important}
body.flow-tools .tabs button.tab-btn{background:transparent!important;border:0!important;border-bottom:2px solid transparent!important;border-radius:0!important;color:var(--muted)!important;box-shadow:none!important}
body.flow-tools .tabs button.tab-btn.active{color:var(--accent)!important;border-bottom-color:var(--accent)!important;background:transparent!important}
@media(max-width:1080px){.kpis{grid-template-columns:repeat(2,1fr)}.grid-2,.grid-3,.field-grid{grid-template-columns:1fr}}
@media(max-width:760px){header{padding:14px 16px}main{padding:14px 14px 28px}.kpis{grid-template-columns:1fr}.panel{padding:14px}.tabs{overflow-x:auto;flex-wrap:nowrap;scrollbar-width:none}.tab-btn{white-space:nowrap;flex:none}input:not([type=checkbox]):not([type=radio]),select{font-size:16px}}
</style>
</head>
<body>
<header>
  <div>
    <a href="../" style="font-size:12px;color:var(--accent);text-decoration:none">← 返回邮件工作台</a>
    <h1>云笔记权限、跨服存储与谷歌网盘备份中心</h1>
    <p>按域名 / 单邮箱精细化开启云笔记权限与配额 · S3/WebDAV 跨服务器实时存储与一键迁移 · Google Drive 自动与手动备份还原</p>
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
    <div class="kpi"><small>实时存储后端 / 谷歌网盘备份</small><strong id="kpi-backend">本地存储</strong><div class="sub" id="kpi-gdrive">Google Drive 未配置</div></div>
  </section>

  <nav class="tabs">
    <button class="tab-btn active" data-tab="perms">域名与单邮箱权限</button>
    <button class="tab-btn" data-tab="storage">跨服存储与一键迁移</button>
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

  <!-- Tab 2: Cross-server Storage & Migration -->
  <section id="pane-storage" class="tab-pane">
    <div class="panel">
      <div class="panel-head"><h2>实时文件存储后端（支持跨服务器共享与在线通用）</h2></div>
      <div class="grid-3" style="margin-bottom:16px">
        <div class="backend-card active" data-backend="local"><h3>本地服务器存储</h3><p>存于本机 <code>/opt/mail-control/notes_files</code>，零延迟，自动受磁盘红线保护</p></div>
        <div class="backend-card" data-backend="s3"><h3>S3 / R2 兼容对象存储</h3><p>支持 Cloudflare R2 / AWS S3 / Backblaze B2 / MinIO / 阿里云 OSS，实时直写与多服通用</p></div>
        <div class="backend-card" data-backend="webdav"><h3>WebDAV 跨服存储</h3><p>支持 Nextcloud / Alist / OpenList / 任意其他 VPS Nginx WebDAV，实时在线存取</p></div>
      </div>

      <div class="field-grid" style="margin-bottom:14px">
        <div><label>全站云笔记总空间硬上限（MB）</label><input id="st-max-total" type="number" min="50" max="1048576" value="1024"></div>
        <div><label>本机磁盘最低安全预留（GB，低于此值停止新上传保护邮局）</label><input id="st-min-free" type="number" step="0.5" min="0.5" max="100" value="2"></div>
      </div>

      <div id="cfg-s3-box" class="field-grid" style="display:none;padding-top:12px;border-top:1px solid var(--line);margin-bottom:14px">
        <div class="full"><label>S3 / R2 Endpoint 地址</label><input id="s3-endpoint" placeholder="例如 https://<account_id>.r2.cloudflarestorage.com"></div>
        <div><label>Bucket 桶名</label><input id="s3-bucket" placeholder="例如 mailu-notes"></div>
        <div><label>Region（R2 填 auto）</label><input id="s3-region" value="auto"></div>
        <div><label>Access Key ID</label><input id="s3-ak" autocomplete="off"></div>
        <div><label>Secret Access Key</label><input id="s3-sk" type="password" autocomplete="new-password" placeholder="未修改保留原值"></div>
        <div><label>对象路径前缀</label><input id="s3-prefix" value="mailu-notes/"></div>
        <div style="display:flex;align-items:center;padding-top:18px"><label style="display:inline-flex;align-items:center;gap:6px;margin:0;cursor:pointer;color:var(--ink)"><input id="s3-pathstyle" type="checkbox" checked>使用 Path-Style（R2 / MinIO 推荐开启）</label></div>
      </div>

      <div id="cfg-webdav-box" class="field-grid" style="display:none;padding-top:12px;border-top:1px solid var(--line);margin-bottom:14px">
        <div class="full"><label>WebDAV 目录 URL（如另一台服务器或 Alist / Nextcloud）</label><input id="wd-url" placeholder="例如 https://dav.example.com/dav/mailu-notes"></div>
        <div><label>用户名</label><input id="wd-user" autocomplete="off"></div>
        <div><label>密码 / 应用令牌</label><input id="wd-pass" type="password" autocomplete="new-password" placeholder="未修改保留原值"></div>
      </div>

      <div class="toolbar">
        <button id="btn-save-storage" class="btn" type="button">保存存储配置</button>
        <button id="btn-test-storage" class="btn soft" type="button">测试读写连通性</button>
        <span id="storage-test-msg" style="font-size:12.5px;color:var(--muted)"></span>
      </div>
    </div>

    <div class="grid-2">
      <div class="panel">
        <div class="panel-head"><h2>一键转存 / 迁移已有文件到目标后端</h2></div>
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
      </div>

      <div class="panel">
        <div class="panel-head"><h2>跨服务器可移植归档包（一键搬家 / 异地同步）</h2></div>
        <p style="margin:0 0 12px;font-size:12.5px;color:var(--muted)">归档包包含全站策略、全部邮箱的规范 Markdown/HTML/代码目录树与原始附件，可随时导入至任意新服务器。</p>
        <div class="toolbar">
          <a class="btn" href="../api/notes-admin/export-all">导出全站可移植归档包 (.zip)</a>
          <button id="btn-import-all" class="btn soft" type="button">上传归档包全量导入恢复</button>
          <input id="import-all-input" type="file" accept=".zip" hidden>
        </div>
      </div>
    </div>
  </section>

  <!-- Tab 3: Google Drive Backup -->
  <section id="pane-gdrive" class="tab-pane">
    <div class="panel">
      <div class="panel-head"><h2>Google Drive（谷歌网盘）直连备份配置</h2></div>
      <div class="guide-box">
        <b>3 步完成个人谷歌网盘授权（零第三方中转，直连官方 Google Drive API v3）：</b><br>
        ① 在 Google Cloud Console 开启 <code>Google Drive API</code> 并创建「桌面应用」OAuth2 客户端，填入下方 <b>Client ID</b> 与 <b>Client Secret</b>；<br>
        ② 点击「生成 Google 授权链接」打开授权页并同意授权，浏览器跳转到 <code>http://localhost/?code=...</code> 后复制整个地址栏或 <code>code</code> 参数；<br>
        ③ 粘贴到下方「授权码」框点击「一键换取永久 Refresh Token」，即可自动保存并支持一键备份与定时自动备份。
      </div>
      <div class="field-grid" style="margin-bottom:14px">
        <div><label>Google OAuth Client ID</label><input id="gd-cid" placeholder="xxx.apps.googleusercontent.com"></div>
        <div><label>Google OAuth Client Secret</label><input id="gd-csec" type="password" autocomplete="new-password" placeholder="未修改保留原值"></div>
        <div class="full">
          <label>OAuth 授权码快捷换取（可选：已有 Refresh Token 可跳过）</label>
          <div class="toolbar">
            <button id="btn-gd-authurl" class="btn soft sm" type="button">① 生成 Google 授权链接</button>
            <input id="gd-code" placeholder="② 粘贴授权后跳转的 http://localhost/?code=... 或纯 code" style="flex:1;height:32px">
            <button id="btn-gd-exchange" class="btn sm" type="button">③ 换取 Refresh Token</button>
          </div>
        </div>
        <div class="full"><label>Refresh Token（永久令牌）</label><input id="gd-rt" type="password" autocomplete="new-password" placeholder="换取后自动填入，或手动粘贴"></div>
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
        <button id="btn-backup-gd" class="btn" type="button" style="background:var(--ok);border-color:var(--ok)">立即全量备份到谷歌网盘</button>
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
let data=null,selectedUsers=new Set(),selectedGd=new Set(),activeBackend='local',migPoll=null;

async function api(path,options){
  const r=await fetch(base+path,Object.assign({credentials:'same-origin',cache:'no-store'},options||{}));
  const j=await r.json().catch(()=>({error:r.statusText}));
  if(!r.ok)throw Error(j.error||r.statusText);
  return j;
}
function setMsg(txt,kind=''){const el=$('#status-msg');el.textContent=txt;el.className='status-msg'+(kind?' '+kind:'')}

$$('.tab-btn').forEach(b=>b.onclick=()=>{
  $$('.tab-btn').forEach(x=>x.classList.toggle('active',x===b));
  $$('.tab-pane').forEach(x=>x.classList.toggle('active',x.id==='pane-'+b.dataset.tab));
  if(b.dataset.tab==='gdrive'&&data?.storage_config?.gdrive?.has_refresh_token)loadGdBackups();
});

function selectBackendCard(b){
  activeBackend=b;
  $$('.backend-card').forEach(c=>c.classList.toggle('active',c.dataset.backend===b));
  $('#cfg-s3-box').style.display=b==='s3'?'grid':'none';
  $('#cfg-webdav-box').style.display=b==='webdav'?'grid':'none';
}
$$('.backend-card').forEach(c=>c.onclick=()=>selectBackendCard(c.dataset.backend));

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
  const gd=j.storage_config?.gdrive||{};
  $('#kpi-gdrive').textContent=gd.last_backup_at?`上次备份：${new Date(gd.last_backup_at*1000).toLocaleString()} (${gd.last_status})`:(gd.has_refresh_token?'Google Drive 已授权，待备份':'Google Drive 未配置');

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

  // Fill Storage & GDrive config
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
    setMsg('云笔记与存储备份状态已同步','ok');
  }catch(e){setMsg(e.message,'err')}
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
  $('#storage-test-msg').textContent='正在执行读写回环测试…';$('#storage-test-msg').style.color='var(--muted)';
  try{const j=await api('storage/test',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(readStoragePayload())});$('#storage-test-msg').textContent=j.latency_ms?`连通且读写校验通过 (${j.latency_ms} ms)`:`本地存储正常（剩余 ${j.free_gb} GB）`;$('#storage-test-msg').style.color='var(--ok)'}catch(e){$('#storage-test-msg').textContent=e.message;$('#storage-test-msg').style.color='var(--danger)'}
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

// Google Drive handlers
function readGdrivePayload(){
  return {gdrive:{enabled:$('#gd-enabled').checked,client_id:$('#gd-cid').value.trim(),client_secret:$('#gd-csec').value,refresh_token:$('#gd-rt').value,folder_name:$('#gd-fname').value.trim()||'Mailu-Notes-Backups',folder_id:$('#gd-fid').value.trim(),schedule:$('#gd-schedule').value,keep_count:Number($('#gd-keep').value||10),include_files:$('#gd-inc-files').checked}};
}
$('#btn-gd-authurl').onclick=async()=>{
  try{const j=await api('gdrive/auth-url',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({client_id:$('#gd-cid').value.trim()})});window.open(j.url,'_blank','noopener,noreferrer');$('#gd-msg').textContent='已打开 Google 授权页，请完成授权后将跳转 URL 或 code 粘贴到输入框';$('#gd-msg').style.color='var(--accent)'}catch(e){$('#gd-msg').textContent=e.message;$('#gd-msg').style.color='var(--danger)'}
};
$('#btn-gd-exchange').onclick=async()=>{
  try{const j=await api('gdrive/exchange-code',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({client_id:$('#gd-cid').value.trim(),client_secret:$('#gd-csec').value,code:$('#gd-code').value.trim()})});$('#gd-rt').value='********';$('#gd-code').value='';$('#gd-msg').textContent='Refresh Token 换取并自动保存成功！可点击「测试网盘连接」验证';$('#gd-msg').style.color='var(--ok)';await loadOverview()}catch(e){$('#gd-msg').textContent=e.message;$('#gd-msg').style.color='var(--danger)'}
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
