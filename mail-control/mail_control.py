STORAGE_HTML = '<!doctype html>\n<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>附件与存储管理</title>\n<style>\n:root{color-scheme:light;--ink:#2d3544;--muted:#77869b;--line:#e5eaf2;--accent:#3c68cb;--danger:#b84b53;--ok:#2e7d60}*{box-sizing:border-box}body{margin:0;background:#fff;color:var(--ink);font:14px/1.55 system-ui,-apple-system,"Segoe UI","Microsoft YaHei",sans-serif}header{padding:20px 24px;border-bottom:1px solid var(--line)}header a{font-size:12px;color:var(--accent);text-decoration:none}h1{font-size:23px;margin:6px 0}header p{color:var(--muted);font-size:12px;margin:5px 0 0}main{max-width:1600px;margin:auto;padding:22px 24px 32px}.panel{border:1px solid var(--line);border-radius:6px;padding:18px;margin-bottom:18px}h2{font-size:16px;margin:0 0 14px}.storage-help{padding:15px 18px;border:1px solid #dce6fb;border-left:3px solid var(--accent);border-radius:5px;background:#f7f9fe;margin-bottom:18px;color:#60728d;font-size:12px}.storage-help strong{display:block;color:#355ba9;font-size:14px;margin-bottom:5px}.storage-help p{margin:5px 0}.storage-fields{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}label{display:block;color:#63728a;font-size:12px;margin-bottom:6px}input,select{width:100%;min-width:0;border:1px solid #dce2eb;border-radius:4px;padding:9px 10px;font:inherit;color:var(--ink);background:#fff}input[type=checkbox]{width:16px;height:16px;accent-color:var(--accent);margin:0;vertical-align:middle}button{border:1px solid transparent;border-radius:4px;background:var(--accent);color:#fff;padding:9px 13px;font:inherit;cursor:pointer;white-space:nowrap}button.secondary{color:#586b88;background:#f2f5fa;border-color:var(--line)}button.danger{color:var(--danger);background:#fff5f6;border-color:#efd5d8}button:disabled{opacity:.45;cursor:default}button:focus-visible,input:focus-visible,select:focus-visible{outline:2px solid #3c68cb66;outline-offset:2px}.storage-actions{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-top:14px}.muted{color:var(--muted);font-size:12px}.storage-status{font-size:12px;margin:10px 0;min-height:20px}.storage-status.error{color:var(--danger)}.storage-status.ok{color:var(--ok)}.storage-cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-bottom:18px}.storage-card{border:1px solid var(--line);border-radius:6px;padding:16px;min-width:0}.storage-card b{display:block;font-size:23px;line-height:1.4;margin:6px 0}.storage-card p{margin:4px 0}.storage-card progress{width:100%;height:8px;accent-color:var(--accent)}.storage-card.warn progress{accent-color:var(--danger)}.storage-filter{display:grid;grid-template-columns:150px minmax(160px,1fr) minmax(180px,1.4fr) auto;gap:12px;align-items:end}.storage-table-wrap{overflow:auto;margin-top:15px;border-top:1px solid var(--line)}table{width:100%;border-collapse:collapse;text-align:left;font-size:12px}th,td{padding:12px 9px;border-bottom:1px solid var(--line);vertical-align:top}th{font-weight:600;color:#66758a;background:#fafbfe;white-space:nowrap}td:first-child{width:32px}.storage-name{max-width:450px;overflow-wrap:anywhere;font-weight:600}.storage-sub{color:var(--muted);margin-top:3px;overflow-wrap:anywhere}.storage-badge{display:inline-block;font-size:11px;padding:2px 7px;border-radius:3px;background:#edf2fc;color:#4264ab;white-space:nowrap}.storage-badge.temp{background:#ecf7f2;color:#3a7762}.storage-row-delete{font-size:12px;padding:5px 8px}details{margin-top:5px;color:#63748b}details summary{cursor:pointer}details p{margin:4px 0;font-weight:400}#inventory-empty{padding:30px;text-align:center;color:var(--muted)}.storage-pagination{display:flex;gap:10px;align-items:center;justify-content:flex-end;margin-top:14px}.storage-inline{display:flex;align-items:center;gap:8px;margin:0;font-size:12px}.storage-note{margin:10px 0 0;color:var(--muted);font-size:12px}.storage-count{color:var(--muted);font-size:12px;margin-right:auto}.storage-toolbar{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-top:15px}.storage-spinner{display:inline-block;width:8px;height:8px;border-radius:50%;background:#3c68cb;margin-right:6px}.storage-message{color:#64748b;font-size:12px;overflow-wrap:anywhere}.storage-size,.storage-time{white-space:nowrap}.storage-path{font-family:ui-monospace,monospace;font-size:11px}.storage-error{padding:12px;border:1px solid #efd5d8;color:var(--danger);border-radius:4px;background:#fff8f9;margin:10px 0}.storage-stamp{margin-left:auto;color:var(--muted);font-size:12px}@media(max-width:1100px){.storage-fields{grid-template-columns:repeat(2,minmax(0,1fr))}.storage-cards{grid-template-columns:repeat(2,minmax(0,1fr))}.storage-filter{grid-template-columns:1fr 1fr}.storage-filter>button{justify-self:start}}html[data-theme="dark"] body{background:#0b0f17;color:#e5edf8}html[data-theme="dark"] header{background:#0f1522;border-color:#1f2a3d}html[data-theme="dark"] .panel,html[data-theme="dark"] .storage-card{background:#111827;border-color:#1f2a3d}html[data-theme="dark"] .storage-help{background:#121b2c;border-color:#22324d;border-left-color:#5b8af5;color:#94a3b8}html[data-theme="dark"] .storage-help strong{color:#7aa2f7}html[data-theme="dark"] th{background:#151e2f;color:#94a3b8;border-color:#1f2a3d}html[data-theme="dark"] td{border-color:#1f2a3d}@media(max-width:600px){header{padding:16px}main{padding:16px 12px}.panel{padding:14px}.storage-fields,.storage-cards,.storage-filter{grid-template-columns:1fr}.storage-pagination{justify-content:flex-start;flex-wrap:wrap}.storage-toolbar button{flex:1}.storage-stamp{width:100%;margin-left:0}.storage-name{max-width:260px}th,td{padding:10px 7px}h1{font-size:21px}}\n</style></head><body><header><a href="../">邮件工作台</a><h1>附件与存储管理</h1><p>统一附件限制 · 上传占用 · 邮件存储与清理</p></header><main>\n<section class="storage-help"><strong>使用方法：附件与存储管理</strong><p>调整限制后，自定义发件、发件 API 和网页邮箱使用同一策略。邮件正文与 MIME 编码也占用整封邮件大小，附件达到合计上限时仍需留出正文空间。</p><p><b>示例：</b>设置单个 20 MB、合计 30 MB、10 个附件；整封邮件上限展示邮件服务器实际限制，只读。以保存后的实际生效值为准。</p><p>邮件附件属于整封邮件；删除邮件会永久删除正文及全部附件。临时文件只清理配置范围内、超过保护期且未被使用的上传文件；正在上传和最近上传的文件会受保护。不进行自动清理。</p></section>\n<section class="panel"><h2>全站附件限制</h2><form id="storage-policy-form"><div class="storage-fields"><div><label for="policy-single">单个附件上限（MB）</label><input id="policy-single" name="single_mb" type="number" min="1" step="1" required></div><div><label for="policy-total">附件合计上限（MB）</label><input id="policy-total" name="total_mb" type="number" min="1" step="1" required></div><div><label for="policy-count">每封邮件最多附件数</label><input id="policy-count" name="max_count" type="number" min="1" step="1" required></div><div><label for="policy-message">整封邮件上限（MB，含编码）</label><input id="policy-message" name="message_mb" type="number" min="1" step="1" required></div></div><div class="storage-actions"><button id="save-policy" disabled>保存并应用</button><span id="policy-effective" class="muted">正在读取限制…</span></div><p id="policy-status" class="storage-status" aria-live="polite"></p></form></section>\n<div id="storage-cards" class="storage-cards" aria-live="polite"><div class="storage-card muted">正在读取存储状态…</div></div>\n<section class="panel"><h2>实时上传记录</h2><p class="storage-note">展示最近 100 条服务器接收记录；进度为实际请求字节（含编码及正文），每 5 秒随存储状态更新。上传完成后仍需等待邮件处理结果。</p><div class="storage-table-wrap"><table><thead><tr><th>来源</th><th>操作账户</th><th>文件</th><th>服务器接收进度</th><th>状态</th><th>更新时间</th></tr></thead><tbody id="upload-events"><tr><td colspan="6" class="muted">正在读取上传记录…</td></tr></tbody></table></div></section>\n<section class="panel"><h2>存储文件</h2><form id="storage-filter" class="storage-filter"><div><label for="storage-source">来源</label><select id="storage-source"><option value="all">全部来源</option><option value="mail">邮箱邮件</option><option value="temp">临时上传</option></select></div><div><label for="storage-mailbox">精确邮箱</label><input id="storage-mailbox" type="email" placeholder="support@example.com"></div><div><label for="storage-q">文件名、路径或邮箱</label><input id="storage-q" type="search" maxlength="255" placeholder="输入关键词"></div><button type="submit">筛选</button></form>\n<div class="storage-toolbar"><button id="storage-refresh" class="secondary" type="button">刷新扫描</button><button id="storage-clean-bounces" class="danger" type="button">一键清理系统退信</button><button id="delete-temp" class="danger" type="button" disabled>删除选中临时文件</button><button id="delete-mail" class="danger" type="button" disabled>永久删除选中邮件</button><span id="storage-stamp" class="storage-stamp"></span></div>\n<p id="inventory-status" class="storage-status" aria-live="polite">正在连接…</p><div id="storage-error" class="storage-error" role="alert" hidden></div><div class="storage-table-wrap"><table><thead><tr><th><input id="storage-all" type="checkbox" aria-label="选择本页所有可删除项目"></th><th>来源</th><th>邮件 / 文件 / 附件</th><th>所属邮箱</th><th>占用</th><th>更新时间</th><th>操作</th></tr></thead><tbody id="storage-rows"></tbody></table><div id="inventory-empty" hidden>当前筛选条件下没有存储文件</div></div>\n<p id="storage-roots" class="storage-note"></p><div class="storage-pagination"><span id="storage-count" class="storage-count"></span><button id="storage-prev" class="secondary" type="button" disabled>上一页</button><button id="storage-next" class="secondary" type="button" disabled>下一页</button></div></section>\n</main><script>\n(function () {\n  \'use strict\';\n  var $ = function (selector) { return document.querySelector(selector); };\n  var state = {offset: 0, limit: 50, total: 0, items: [], selected: new Set(), timer: null, request: null, deleting: false, pending: false, force: false, revision: 0, stopped: false};\n  function escape(value) { return String(value == null ? \'\' : value).replace(/[&<>"\']/g, function (c) { return {\'&\':\'&amp;\', \'<\':\'&lt;\', \'>\':\'&gt;\', \'"\':\'&quot;\', "\'":\'&#39;\'}[c]; }); }\n  function size(value) { value = Number(value) || 0; var units = [\'B\',\'KB\',\'MB\',\'GB\',\'TB\'], index = 0; while (value >= 1024 && index < units.length - 1) { value /= 1024; index++; } return value.toFixed(index ? 1 : 0) + \' \' + units[index]; }\n  function date(value) { if (!value) return \'—\'; var result = new Date(Number(value) * 1000); return Number.isFinite(result.getTime()) ? result.toLocaleString(\'zh-CN\', {hour12: false}) : \'—\'; }\n  function status(id, message, good) { var node = $(id); node.textContent = message; node.className = \'storage-status\' + (good === false ? \' error\' : good === true ? \' ok\' : \'\'); }\n  async function api(path, options) {\n    var response = await fetch(\'../api/\' + path, Object.assign({credentials: \'same-origin\', cache: \'no-store\'}, options || {}));\n    var data; try { data = await response.json(); } catch (_) { throw Error(\'服务器响应异常，请确认登录状态（HTTP \' + response.status + \'）\'); }\n    if (!response.ok || data.error && !Array.isArray(data.items)) throw Error(data.error || \'请求失败（HTTP \' + response.status + \'）\');\n    return data;\n  }\n  function applyPolicy(policy) {\n    [\'single_mb\',\'total_mb\',\'max_count\',\'message_mb\'].forEach(function (name) { var node = $(\'#storage-policy-form [name=\' + name + \']\'); node.value = policy[name]; if (name === \'message_mb\') { node.readOnly = true; node.removeAttribute(\'max\'); node.title = \'邮件服务器实际限制，只读\'; } else if (name !== \'max_count\' && policy.hard_max_mb) node.max = policy.hard_max_mb; });\n    $(\'#policy-effective\').textContent = \'当前生效：单个 \' + policy.single_mb + \' MB / 合计 \' + policy.total_mb + \' MB / \' + policy.max_count + \' 个 / 整封 \' + policy.message_mb + \' MB\' + (policy.hard_max_mb ? \'；可配置最大 \' + policy.hard_max_mb + \' MB\' : \'\');\n    $(\'#save-policy\').disabled = false;\n  }\n  api(\'uploads/policy\').then(function (data) { applyPolicy(data.policy); }).catch(function (error) { status(\'#policy-status\', error.message, false); });\n  $(\'#storage-policy-form\').addEventListener(\'submit\', async function (event) {\n    event.preventDefault(); var button = $(\'#save-policy\'); if (button.disabled) return;\n    var data = {}; [\'single_mb\',\'total_mb\',\'max_count\'].forEach(function (name) { data[name] = Number($(\'#storage-policy-form [name=\' + name + \']\').value); });\n    if (data.single_mb > data.total_mb) { status(\'#policy-status\', \'单个附件上限不能大于附件合计上限\', false); return; }\n    button.disabled = true; status(\'#policy-status\', \'正在保存并应用到发件服务与网页邮箱…\');\n    try { var result = await api(\'uploads/policy\', {method: \'POST\', headers: {\'Content-Type\':\'application/json\'}, body: JSON.stringify(data)}); applyPolicy(result.policy); status(\'#policy-status\', \'附件限制已保存并应用。新上传按当前生效值校验。\', true); }\n    catch (error) { status(\'#policy-status\', error.message, false); } finally { button.disabled = false; }\n  });\n  function key(item) { return JSON.stringify(item.source === \'mail\' ? [\'mail\',item.mailbox,item.folder,item.id] : [\'temp\',item.root_id,item.path]); }\n  function canDelete(item) { return item.source === \'mail\' || item.deletable === true && !!item.token; }\n  function selected(source) { return state.items.filter(function (item) { return item.source === source && state.selected.has(key(item)) && canDelete(item); }); }\n  function buttons() {\n    var temp = selected(\'temp\').length, mail = selected(\'mail\').length;\n    $(\'#delete-temp\').disabled = !temp || state.deleting; $(\'#delete-temp\').textContent = \'删除选中临时文件\' + (temp ? \'（\' + temp + \'）\' : \'\');\n    $(\'#delete-mail\').disabled = !mail || state.deleting; $(\'#delete-mail\').textContent = \'永久删除选中邮件\' + (mail ? \'（\' + mail + \'）\' : \'\');\n    var available = state.items.filter(canDelete), count = available.filter(function (item) { return state.selected.has(key(item)); }).length;\n    $(\'#storage-all\').checked = available.length > 0 && count === available.length; $(\'#storage-all\').indeterminate = count > 0 && count < available.length; $(\'#storage-all\').disabled = state.deleting || !available.length;\n    $(\'#storage-prev\').disabled = state.deleting || state.offset === 0; $(\'#storage-next\').disabled = state.deleting || state.offset + state.limit >= state.total;\n    document.querySelectorAll(\'[data-storage-delete],[data-storage-check]\').forEach(function (node) { node.disabled = state.deleting || node.dataset.protected === \'true\'; });\n  }\n  function renderCards(summary) {\n    summary = summary || {}; var sources = summary.sources || {}, content = \'\';\n    (summary.disks || []).forEach(function (disk) { var percent = Math.min(100, Math.max(0, Number(disk.used_percent) || 0)); content += \'<div class="storage-card\' + (percent >= 90 ? \' warn\' : \'\') + \'"><span class="muted">\' + (disk.source === \'mail\' ? \'邮局所在磁盘\' : \'上传目录所在磁盘\') + \' · 剩余容量</span><b>\' + size(disk.free) + \'</b><progress max="100" value="\' + percent + \'" aria-label="磁盘已用 \' + percent + \'%"></progress><p class="muted">已用 \' + percent + \'% · 总容量 \' + size(disk.total) + \'</p></div>\'; });\n    [\'mail\',\'temp\'].forEach(function (name) { var info = sources[name] || {}; content += \'<div class="storage-card"><span class="muted">\' + (name === \'mail\' ? \'邮件与内含附件\' : \'临时上传文件\') + \'</span><b>\' + size(info.bytes) + \'</b><p class="muted">\' + (Number(info.files) || 0).toLocaleString() + \' \' + (name === \'mail\' ? \'封邮件（含所有文件夹）\' : \'个文件（含保护期内文件）\') + \'</p></div>\'; });\n    $(\'#storage-cards\').innerHTML = content;\n  }\n  function renderUploads(events) {\n    var labels = {uploading:\'正在上传\', uploaded:\'上传完成，等待处理\', processing:\'服务器处理中\', sent:\'已提交邮件服务器\', validated:\'验证通过，未发信\', completed:\'处理完成\', complete:\'处理完成\', success:\'处理完成\', failed:\'失败\', error:\'失败\', cancelled:\'已取消\', rejected:\'请求被拒绝\'};\n    var sources = {\'/api/custom-send\':\'自定义发件\', \'/api/send\':\'邮件控制 / 发件 API\', \'/api/v1/send\':\'发件 API\', \'custom-send\':\'自定义发件\', custom:\'自定义发件\', api:\'发件 API\', send:\'邮件控制\', webmail:\'网页邮箱\'};\n    $(\'#upload-events\').innerHTML = (Array.isArray(events) ? events : []).map(function (event) {\n      var total = Math.max(0, Number(event.total) || 0), received = Math.max(0, Number(event.received) || 0), percent = total ? Math.min(100, received / total * 100) : null;\n      var files = (event.files || []).map(function (file) { return \'<div class="storage-sub">\' + escape(file.name || file.filename || \'(未命名文件)\') + \' · \' + size(file.size) + \'</div>\'; }).join(\'\');\n      var progress = \'<div>\' + size(received) + \' / \' + (total ? size(total) : \'未知总量\') + (percent == null ? \'\' : \'（\' + percent.toFixed(1) + \'%）\') + \'</div><progress max="100"\' + (percent == null ? \'\' : \' value="\' + percent + \'"\') + \' style="width:150px;max-width:100%;height:7px;accent-color:#3c68cb" aria-label="服务器接收进度"></progress>\';\n      return \'<tr><td><span class="storage-badge">\' + escape(sources[event.source] || event.source || \'未知来源\') + \'</span></td><td class="storage-message">\' + escape(event.actor || \'—\') + \'</td><td class="storage-name">\' + (files || \'<span class="muted">\' + (event.status === \'uploading\' ? \'接收完成后解析文件信息\' : \'无附件或未完成解析\') + \'</span>\') + \'</td><td>\' + progress + \'</td><td class="storage-message">\' + escape(labels[event.status] || event.status || \'未知\') + (event.error ? \'<div style="color:#b84b53">\' + escape(event.error) + \'</div>\' : \'\') + \'</td><td class="storage-time muted">\' + date(event.updated_at) + \'</td></tr>\';\n    }).join(\'\') || \'<tr><td colspan="6" class="muted">暂无上传记录；后续新上传会显示在这里。</td></tr>\';\n  }\n  function render(data) {\n    state.items = Array.isArray(data.items) ? data.items : []; state.total = Number(data.total) || 0;\n    var existing = new Set(state.items.filter(canDelete).map(key)); state.selected.forEach(function (value) { if (!existing.has(value)) state.selected.delete(value); });\n    renderCards(data.summary); renderUploads(data.uploads);\n    $(\'#storage-rows\').innerHTML = state.items.map(function (item, index) {\n      var mail = item.source === \'mail\', allowed = canDelete(item), title = mail ? item.subject || \'(无主题)\' : item.filename;\n      var details = \'\';\n      if (mail) {\n        var attachments = Array.isArray(item.attachments) ? item.attachments : [];\n        details = \'<details><summary>附件信息（\' + attachments.length + (item.attachment_state === \'partial\' ? \'+，扫描片段\' : \'\') + \'）</summary>\' + attachments.map(function (file) { return \'<p>\' + escape(file.filename) + \' <span class="muted">\' + escape(file.content_type || \'\') + (file.size == null ? \'\' : \' · \' + size(file.size)) + \'</span></p>\'; }).join(\'\') + \'<p class="muted">\' + (item.attachment_state === \'partial\' ? \'大邮件仅解析有限元数据，附件列表可能不完整。\' : item.attachment_state === \'unavailable\' || item.attachment_state === \'changed\' ? \'元数据暂不可用，请刷新后重试。\' : attachments.length ? \'\' : \'未识别到附件。\') + \'占用列为整封邮件实际大小；附件不可与邮件分离清理。</p></details>\';\n      }\n      return \'<tr><td><input type="checkbox" data-storage-check="\' + index + \'" data-protected="\' + !allowed + \'" aria-label="选择 \' + escape(title) + \'"\' + (state.selected.has(key(item)) ? \' checked\' : \'\') + (!allowed ? \' disabled\' : \'\') + \'></td><td><span class="storage-badge\' + (mail ? \'\' : \' temp\') + \'">\' + (mail ? \'邮箱邮件\' : \'临时上传\') + \'</span></td><td><div class="storage-name">\' + escape(title) + \'</div>\' + (mail ? \'<div class="storage-sub">\' + escape(item.from || \'\') + \'</div>\' : \'\') + \'<div class="storage-sub storage-path">\' + escape(item.path) + \'</div>\' + details + (!allowed ? \'<div class="storage-sub">\' + escape(item.delete_reason || \'暂不可清理\') + \'</div>\' : \'\') + \'</td><td class="storage-message">\' + escape(item.mailbox || \'—\') + (mail ? \'<div class="storage-sub">\' + escape(item.folder) + \'</div>\' : \'\') + \'</td><td class="storage-size">\' + size(item.size) + \'</td><td class="storage-time muted">\' + date(item.mtime) + \'</td><td><button class="danger storage-row-delete" type="button" data-storage-delete="\' + index + \'" data-protected="\' + !allowed + \'"\' + (!allowed ? \' disabled\' : \'\') + \'>\' + (mail ? \'删除整封邮件\' : \'删除文件\') + \'</button></td></tr>\';\n    }).join(\'\');\n    $(\'#inventory-empty\').hidden = state.items.length > 0 || data.scanning && !data.updated_at;\n    $(\'#storage-error\').hidden = !data.error; $(\'#storage-error\').textContent = data.error || \'\';\n    $(\'#storage-stamp\').textContent = \'快照更新：\' + date(data.updated_at);\n    $(\'#storage-count\').textContent = \'共 \' + state.total.toLocaleString() + \' 项\' + (state.total ? \' · \' + (state.offset + 1) + \'–\' + Math.min(state.offset + state.limit, state.total) : \'\');\n    var roots = data.roots || []; $(\'#storage-roots\').textContent = \'每 5 秒刷新显示；目录扫描按服务器周期更新。\' + (roots.length ? \'临时上传范围：\' + roots.map(function (root) { return root.label + (root.exists ? \'\' : \'（目录未创建）\'); }).join(\'、\') + \'。\' : \'未配置可清理的专用临时上传目录。\') + (data.delete_min_age ? \'最近上传保护期至少 \' + Math.ceil(data.delete_min_age / 60) + \' 分钟。\' : \'\');\n    status(\'#inventory-status\', data.error ? \'扫描出现异常，当前保留最后一次可用快照。\' : data.partial ? \'扫描达到资源上限，当前统计为部分结果；请缩小范围或联系管理员。\' : data.scanning ? \'正在后台扫描，保留现有列表；完成后自动更新。\' : \'显示当前存储快照；新邮件和上传文件将在后续扫描中出现。\', data.error ? false : undefined);\n    buttons();\n  }\n  function schedule() { clearTimeout(state.timer); if (!state.stopped && !document.hidden) state.timer = setTimeout(function () { load(false); }, 5000); }\n  async function load(force) {\n    if (state.stopped || document.hidden) return;\n    if (state.request || state.deleting) { state.pending = true; state.force = state.force || force; return; }\n    clearTimeout(state.timer); state.pending = false; state.force = false;\n    var controller = new AbortController(), revision = state.revision; state.request = controller;\n    var params = new URLSearchParams({source: $(\'#storage-source\').value, mailbox: $(\'#storage-mailbox\').value.trim(), q: $(\'#storage-q\').value.trim(), offset: state.offset, limit: state.limit, attachments: \'1\'});\n    if (force) params.set(\'refresh\', \'1\');\n    try { var data = await api(\'storage?\' + params, {signal: controller.signal}); if (revision === state.revision && !state.stopped) render(data); }\n    catch (error) { if (error.name !== \'AbortError\') status(\'#inventory-status\', error.message + \'；稍后自动重试。\', false); }\n    finally { state.request = null; if (state.pending && !state.deleting) { var again = state.force; state.pending = false; load(again); } else schedule(); }\n  }\n  async function remove(items, source) {\n    if (state.deleting || !items.length) return;\n    var count = items.length, total = items.reduce(function (sum, item) { return sum + (Number(item.size) || 0); }, 0);\n    var prompt = source === \'mail\' ? \'将永久删除 \' + count + \' 封邮件及其全部附件（约 \' + size(total) + \'）。此操作不可恢复，不是仅删除附件。确认继续？\' : \'将删除 \' + count + \' 个临时上传文件（约 \' + size(total) + \'）。可能影响尚未发送的草稿附件。确认继续？\';\n    if (!window.confirm(prompt)) return;\n    state.deleting = true; clearTimeout(state.timer); if (state.request) state.request.abort(); buttons();\n    status(\'#inventory-status\', \'正在\' + (source === \'mail\' ? \'永久删除邮件及其附件\' : \'删除临时上传文件\') + \'…\');\n    try {\n      var payload = source === \'mail\' ? {messages: items.map(function (item) { return {mailbox:item.mailbox, id:item.id, folder:item.folder}; })} : {tokens: items.map(function (item) { return item.token; }), confirm: true};\n      var result = await api(source === \'mail\' ? \'global/messages\' : \'storage/temp\', {method:\'DELETE\', headers:{\'Content-Type\':\'application/json\'}, body:JSON.stringify(payload)});\n      items.forEach(function (item) { state.selected.delete(key(item)); });\n      var errors = result.errors || [];\n      if (errors.length) { $(\'#storage-error\').hidden = false; $(\'#storage-error\').textContent = \'部分项目未删除：\' + errors.map(function (item) { return typeof item === \'string\' ? item : item.error || item.message || \'文件可能仍在使用，请刷新\'; }).join(\'；\'); }\n      status(\'#inventory-status\', errors.length ? \'操作已完成，部分项目未删除。\' : \'删除操作已完成，正在刷新存储统计。\', !errors.length);\n      state.offset = 0;\n    } catch (error) { status(\'#inventory-status\', error.message, false); }\n    finally { state.deleting = false; buttons(); load(true); }\n  }\n  $(\'#storage-filter\').addEventListener(\'submit\', function (event) { event.preventDefault(); state.offset = 0; state.selected.clear(); state.revision++; load(false); });\n  $(\'#storage-refresh\').onclick = function () { state.revision++; load(true); };\n  $(\'#storage-clean-bounces\').onclick = function () { if (window.BounceCleaner) window.BounceCleaner.open({mailbox: $(\'#storage-mailbox\').value.trim(), onCleaned: function () { state.revision++; load(true); }}); };\n  $(\'#storage-prev\').onclick = function () { state.offset = Math.max(0, state.offset - state.limit); state.selected.clear(); state.revision++; load(false); };\n  $(\'#storage-next\').onclick = function () { if (state.offset + state.limit < state.total) { state.offset += state.limit; state.selected.clear(); state.revision++; load(false); } };\n  $(\'#storage-all\').onchange = function (event) { state.items.filter(canDelete).forEach(function (item) { if (event.target.checked) state.selected.add(key(item)); else state.selected.delete(key(item)); }); document.querySelectorAll(\'[data-storage-check]\').forEach(function (node) { node.checked = state.selected.has(key(state.items[Number(node.dataset.storageCheck)])); }); buttons(); };\n  $(\'#storage-rows\').addEventListener(\'change\', function (event) { var node = event.target.closest(\'[data-storage-check]\'); if (!node) return; var item = state.items[Number(node.dataset.storageCheck)]; if (!item || !canDelete(item)) return; if (node.checked) state.selected.add(key(item)); else state.selected.delete(key(item)); buttons(); });\n  $(\'#storage-rows\').addEventListener(\'click\', function (event) { var node = event.target.closest(\'[data-storage-delete]\'); if (!node) return; var item = state.items[Number(node.dataset.storageDelete)]; if (item && canDelete(item)) remove([item], item.source); });\n  $(\'#delete-temp\').onclick = function () { remove(selected(\'temp\'), \'temp\'); }; $(\'#delete-mail\').onclick = function () { remove(selected(\'mail\'), \'mail\'); };\n  document.addEventListener(\'visibilitychange\', function () { clearTimeout(state.timer); if (document.hidden) { if (state.request) state.request.abort(); } else load(false); });\n  window.addEventListener(\'pagehide\', function () { state.stopped = true; clearTimeout(state.timer); if (state.request) state.request.abort(); });\n  window.addEventListener(\'pageshow\', function (event) { if (event.persisted) { state.stopped = false; load(false); } });\n  load(false);\n})();\n</script></body></html>\n'
#!/usr/bin/env python3
import base64
import codecs
import csv
import datetime
import email
import email.header
import email.policy
import email.parser
import hashlib
import gzip
import hmac
import html
import io
import ipaddress
import json
import mimetypes
import os
import quopri
import re
import secrets
import smtplib
import socketserver
import subprocess
import logging
import shutil
import sqlite3
import tempfile
import threading
import time
import urllib.parse
from contextlib import contextmanager
from functools import lru_cache
from email.message import EmailMessage
from email.parser import BytesParser
from email.utils import formataddr, formatdate, make_msgid
from html.parser import HTMLParser
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import zipfile

import mail_notes
import notes_storage
import notes_ui


EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
DOMAIN_RE = re.compile(r"^[a-z0-9](?:[a-z0-9.-]{0,251}[a-z0-9])?$")
MAX_BODY = 1024 * 1024
MAX_PREVIEW = 1024 * 1024
MAX_REQUEST = 300 * 1024 * 1024
MAX_ATTACHMENT = 12 * 1024 * 1024
MAX_ATTACHMENTS = 12
MAX_TOTAL_ATTACHMENTS = 24 * 1024 * 1024
DEFAULT_USER_QUOTA = 1_000_000_000
MAX_BATCH_ACCOUNTS = 500
MAILU_BCRYPT_COST = 12

try:
    import bcrypt as _bcrypt
except ImportError:
    _bcrypt = None


class Config:
    def __init__(self):
        _default_mail = "/opt/mailu/data/mail" if Path("/opt/mailu/data/mail").is_dir() else "/opt/mailu/mail"
        _default_db = "/opt/mailu/data/data/main.db" if Path("/opt/mailu/data/data/main.db").is_file() else "/opt/mailu/data/main.db"
        self.mail_root = Path(os.environ.get("MAIL_CONTROL_MAIL_ROOT", _default_mail))
        self.db_path = Path(os.environ.get("MAIL_CONTROL_DB", _default_db))
        self.index_db_path = Path(os.environ.get("MAIL_CONTROL_INDEX_DB", "/opt/mail-control/mail_index.db"))
        self.sent_index_db_path = Path(os.environ.get("MAIL_CONTROL_SENT_INDEX_DB", "/opt/mail-control/sent_index.db"))
        self.sent_archive_dir = Path(os.environ.get("MAIL_CONTROL_SENT_ARCHIVE", "/opt/mail-control/sent_archive"))
        self.archive_smtp_port = int(os.environ.get("MAIL_CONTROL_ARCHIVE_SMTP_PORT", "18082"))
        self.guard_smtp_port = int(os.environ.get("MAIL_CONTROL_GUARD_SMTP_PORT", "18083"))
        self.marketing_db_path = Path(os.environ.get("MAIL_CONTROL_MARKETING_DB", "/opt/mail-control/marketing.db"))
        self.deliverability_path = Path(os.environ.get("MAIL_CONTROL_DELIVERABILITY", "/opt/mail-control/deliverability.json"))
        self.postfix_overrides_dir = Path(os.environ.get("MAIL_CONTROL_POSTFIX_OVERRIDES", "/opt/mailu/data/overrides/postfix"))
        self.dkim_dir = Path(os.environ.get("MAIL_CONTROL_DKIM_DIR", "/opt/mailu/data/dkim"))
        self.secret_path = Path(os.environ.get("MAIL_CONTROL_SECRET_FILE", "/opt/mail-control/.secret"))
        self.rspamd_dir = Path(os.environ.get("MAIL_CONTROL_RSPAMD_DIR", "/opt/mailu/overrides/rspamd"))
        self.bind = os.environ.get("MAIL_CONTROL_BIND", "172.20.0.1")
        self.port = int(os.environ.get("MAIL_CONTROL_PORT", "18080"))
        self.proxy_secret = os.environ.get("MAIL_CONTROL_PROXY_SECRET", "")
        self.public_url = os.environ.get("MAIL_CONTROL_PUBLIC_URL", "").rstrip("/")
        self.list_files = {
            "blacklist": self.rspamd_dir / "blacklist.inc",
            "whitelist": self.rspamd_dir / "whitelist.inc",
        }


CONFIG = Config()
WRITE_LOCK = threading.Lock()
UPLOAD_SLOTS = threading.BoundedSemaphore(1)
BODY_SEARCH_SLOTS = threading.BoundedSemaphore(1)
MARKETING_WRITE_LOCK = threading.Lock()
CAMPAIGN_THREADS = {}
CAMPAIGN_THREADS_LOCK = threading.Lock()
CAMPAIGN_STOP = threading.Event()
MARKETING_SCHEMA_ID = None


"""Shared upload policy and metadata-only, throttled upload audit."""
import json as _up_json
import os as _up_os
import re as _up_re
import sqlite3 as _up_sqlite
import stat as _up_stat
import tempfile as _up_tempfile
import threading as _up_threading
import time as _up_time
import uuid as _up_uuid
from pathlib import Path as _UPPath
from contextlib import contextmanager as _up_contextmanager

_UP_DEFAULT = {'single_mb': 12, 'total_mb': 24, 'max_count': 12,
               'message_mb': 200, 'hard_max_mb': 100}
_UP_POLICY_LOCK = _up_threading.RLock()
_UP_EVENT_LOCK = _up_threading.RLock()
_UP_AUDIT_SCHEMA = {}
_UP_ACTIVE = {}


def _up_int(value, name, lower, upper):
    if isinstance(value, bool) or not isinstance(value, int) or not lower <= value <= upper:
        raise ValueError(name + '必须为 ' + str(lower) + ' 到 ' + str(upper) + ' 的整数')
    return value


def _up_validate(value, current=None):
    if not isinstance(value, dict):
        raise ValueError('附件设置必须为 JSON 对象')
    if set(value) - set(_UP_DEFAULT):
        raise ValueError('包含未知的附件设置')
    result = dict(current or _UP_DEFAULT)
    for key, number in value.items():
        if key in {'single_mb', 'total_mb', 'max_count'}:
            result[key] = _up_int(number, key, 1, 100)
        elif isinstance(number, bool) or not isinstance(number, int) or number != _UP_DEFAULT[key]:
            raise ValueError(key + '为只读的服务器限制')
    if result['total_mb'] < result['single_mb']:
        raise ValueError('附件总大小不能小于单文件大小')
    return result


def _up_paths():
    return (_UPPath(_up_os.environ.get('MAIL_CONTROL_UPLOAD_POLICY', '/opt/mail-control/upload-policy.json')),
            _UPPath(_up_os.environ.get('MAIL_CONTROL_WEBMAIL_POLICY', '/opt/mailu/data/webmail/mail-control-upload-policy.json')))


def _up_no_links(path):
    for component in (path, *path.parents):
        try:
            if _up_stat.S_ISLNK(component.lstat().st_mode):
                raise ValueError('附件配置路径不能包含符号链接')
        except FileNotFoundError:
            continue


def upload_policy():
    """Return the effective policy; a corrupt file fails explicitly."""
    with _UP_POLICY_LOCK:
        path, _ = _up_paths()
        _up_no_links(path)
        try:
            data = path.read_text(encoding='utf-8')
        except FileNotFoundError:
            return dict(_UP_DEFAULT)
        except OSError as exc:
            raise ValueError('无法读取附件设置，请检查配置权限') from exc
        if len(data) > 8192:
            raise ValueError('附件设置文件异常，请修复后重试')
        try:
            return _up_validate(_up_json.loads(data))
        except (ValueError, TypeError) as exc:
            raise ValueError('附件设置文件无效：' + str(exc)) from exc


def _up_stage(path, content, mode=0o644):
    fd, name = _up_tempfile.mkstemp(prefix='.' + path.name + '.', suffix='.tmp', dir=str(path.parent))
    temporary = _UPPath(name)
    try:
        with _up_os.fdopen(fd, 'wb') as stream:
            stream.write(content)
            stream.flush()
            _up_os.fsync(stream.fileno())
        temporary.chmod(mode)
        return temporary
    except BaseException:
        temporary.unlink(missing_ok=True)
        raise


def _up_sync_parent(path):
    if _up_os.name == 'posix':
        fd = _up_os.open(path.parent, _up_os.O_RDONLY | _up_os.O_DIRECTORY)
        try:
            _up_os.fsync(fd)
        finally:
            _up_os.close(fd)


def save_upload_policy(payload):
    """Commit app/webmail copies together, rolling back either replacement failure."""
    with _UP_POLICY_LOCK:
        policy = _up_validate(payload, upload_policy())
        paths = _up_paths()
        if paths[0].absolute() == paths[1].absolute():
            raise ValueError('应用和网页邮箱的附件配置必须是两个独立文件')
        for path in paths:
            _up_no_links(path)
        paths[0].parent.mkdir(parents=True, exist_ok=True)
        if not paths[1].parent.is_dir():
            raise ValueError('网页邮箱配置目录不存在，请先确认实际部署路径')
        staged, originals, committed, recovery = {}, {}, [], set()
        body = (_up_json.dumps(policy, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()
        try:
            # Prepare both new copies and rollback images before mutating either.
            for path in paths:
                if path.exists():
                    if not path.is_file():
                        raise ValueError('附件配置目标不是普通文件')
                    original = path.read_bytes()
                    originals[path] = _up_stage(path, original, _up_stat.S_IMODE(path.stat().st_mode))
                else:
                    originals[path] = None
                staged[path] = _up_stage(path, body)
            for path in paths:
                _up_os.replace(staged[path], path)
                committed.append(path)
                _up_sync_parent(path)
        except Exception as exc:
            failures = []
            for path in reversed(committed):
                try:
                    if originals[path] is None:
                        path.unlink(missing_ok=True)
                    else:
                        _up_os.replace(originals[path], path)
                    _up_sync_parent(path)
                except OSError:
                    failures.append(str(path))
                    if originals[path] is not None:
                        recovery.add(originals[path])
            if failures:
                locations = '、'.join(str(path) for path in recovery)
                raise ValueError('附件设置保存失败，回滚未完成，请检查：' + '、'.join(failures)
                                 + ('；原文件保留于：' + locations if locations else '')) from exc
            raise ValueError('附件设置保存失败，原设置已保留：' + str(exc)) from exc
        finally:
            for path in list(staged.values()) + [p for p in originals.values() if p is not None]:
                if path not in recovery:
                    path.unlink(missing_ok=True)
        return policy


def _up_db_path():
    return _UPPath(_up_os.environ.get('MAIL_CONTROL_UPLOAD_DB', '/opt/mail-control/uploads.db'))


def _up_connect():
    path = _up_db_path()
    _up_no_links(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    db = _up_sqlite.connect(path, timeout=3)
    db.row_factory = _up_sqlite.Row
    identity = (path.stat().st_dev, path.stat().st_ino)
    key = str(path.absolute())
    if _UP_AUDIT_SCHEMA.get(key) != identity:
        try:
            db.execute('PRAGMA journal_mode=WAL')
            db.execute('''CREATE TABLE IF NOT EXISTS upload_events (
                id TEXT PRIMARY KEY, source TEXT NOT NULL, actor TEXT NOT NULL,
                total INTEGER NOT NULL, received INTEGER NOT NULL, status TEXT NOT NULL,
                files TEXT NOT NULL, error TEXT NOT NULL,
                created_at REAL NOT NULL, updated_at REAL NOT NULL)''')
            db.execute('CREATE INDEX IF NOT EXISTS upload_events_updated ON upload_events(updated_at DESC)')
            db.commit()
            path.chmod(0o600)
            _UP_AUDIT_SCHEMA[key] = identity
        except BaseException:
            db.close()
            raise
    return db


@_up_contextmanager
def _up_db():
    db = _up_connect()
    try:
        with db:
            yield db
    finally:
        db.close()


def _up_event_key(event_id):
    return str(_up_db_path().absolute()), str(event_id)


def _up_public_event(event):
    return {key: value for key, value in event.items() if not key.startswith('_')}


def _up_trim(db):
    db.execute('DELETE FROM upload_events WHERE id NOT IN (SELECT id FROM upload_events ORDER BY updated_at DESC, rowid DESC LIMIT 1000)')


def upload_request_start(source, actor, total):
    total = _up_int(total, '上传总大小', 0, 9223372036854775807)
    source = str(source or 'unknown').strip()[:64]
    actor = str(actor or '').strip()[:255]
    event_id = str(_up_uuid.uuid4())
    now = _up_time.time()
    event = {'id': event_id, 'source': source, 'actor': actor, 'total': total,
             'received': 0, 'status': 'uploading', 'files': [], 'error': '',
             'created_at': now, 'updated_at': now, '_last_write': _up_time.monotonic()}
    with _UP_EVENT_LOCK:
        with _up_db() as db:
            db.execute('INSERT INTO upload_events VALUES(?,?,?,?,?,?,?,?,?,?)',
                       (event_id, source, actor, total, 0, 'uploading', '[]', '', now, now))
            _up_trim(db)
        _UP_ACTIVE[_up_event_key(event_id)] = event
        # The persistent audit is limited to 1000; avoid a failed request leaking
        # an unbounded in-memory progress record too.
        if len(_UP_ACTIVE) > 1000:
            oldest = min(_UP_ACTIVE, key=lambda key: _UP_ACTIVE[key]['updated_at'])
            del _UP_ACTIVE[oldest]
    return event_id


def _up_load_event(db, event_id):
    row = db.execute('SELECT * FROM upload_events WHERE id=?', (str(event_id),)).fetchone()
    if row is None:
        return None
    result = dict(row)
    result['files'] = _up_json.loads(result['files'])
    result['_last_write'] = 0
    return result


def upload_request_progress(event_id, received):
    received = _up_int(received, '已上传大小', 0, 9223372036854775807)
    with _UP_EVENT_LOCK:
        key = _up_event_key(event_id)
        event = _UP_ACTIVE.get(key)
        if event is None:
            with _up_db() as db:
                event = _up_load_event(db, event_id)
            if event is None or event['status'] != 'uploading':
                return
            _UP_ACTIVE[key] = event
        event['received'] = min(event['total'], max(event['received'], received)) if event['total'] else max(event['received'], received)
        event['updated_at'] = _up_time.time()
        monotonic = _up_time.monotonic()
        if monotonic - event['_last_write'] < .5:
            return
        with _up_db() as db:
            db.execute('UPDATE upload_events SET received=?, updated_at=? WHERE id=?',
                       (event['received'], event['updated_at'], str(event_id)))
        event['_last_write'] = monotonic


def _up_files(files):
    if files is None:
        return None
    if not isinstance(files, list) or len(files) > 100:
        raise ValueError('附件审计元信息无效')
    result = []
    for item in files:
        if not isinstance(item, dict):
            raise ValueError('附件审计元信息无效')
        name = str(item.get('name', item.get('filename', ''))).replace('\\', '/').rsplit('/', 1)[-1]
        name = ''.join(character for character in name if ord(character) >= 32)[:255]
        result.append({'name': name, 'size': _up_int(item.get('size', 0), '附件大小', 0, 9223372036854775807)})
    return result


def upload_request_finish(event_id, status, files=None, error=''):
    status = str(status or '').strip()
    if not _up_re.fullmatch(r'[a-z][a-z0-9_-]{0,31}', status):
        raise ValueError('上传状态无效')
    prepared_files = _up_files(files)
    with _UP_EVENT_LOCK:
        key = _up_event_key(event_id)
        with _up_db() as db:
            event = _UP_ACTIVE.get(key) or _up_load_event(db, event_id)
            if event is None:
                return
            event.update(status=status, error=str(error or '')[:1024], updated_at=_up_time.time())
            if prepared_files is not None:
                event['files'] = prepared_files
            db.execute('UPDATE upload_events SET received=?, status=?, files=?, error=?, updated_at=? WHERE id=?',
                       (event['received'], event['status'], _up_json.dumps(event['files'], ensure_ascii=False),
                        event['error'], event['updated_at'], str(event_id)))
            _up_trim(db)
        _UP_ACTIVE.pop(key, None)


def upload_request_snapshot():
    with _UP_EVENT_LOCK:
        with _up_db() as db:
            rows = db.execute('SELECT * FROM upload_events ORDER BY updated_at DESC, rowid DESC LIMIT 100').fetchall()
        events = {}
        for row in rows:
            event = dict(row)
            event['files'] = _up_json.loads(event['files'])
            events[event['id']] = event
        path = str(_up_db_path().absolute())
        for (database, event_id), event in _UP_ACTIVE.items():
            if database == path:
                events[event_id] = _up_public_event(event)
        return sorted(events.values(), key=lambda event: (event['updated_at'], event['created_at']), reverse=True)[:100]

"""Bounded, asynchronous inventory of Maildir messages and allowlisted uploads.

Embedded by build_ui.py into mail_control.py; CONFIG is the application's config.
This module never removes Maildir files. Message deletion stays in Dovecot.
"""
import base64 as _sm_b64
import email.parser as _sm_parser
import email.policy as _sm_policy
import hashlib as _sm_hashlib
import hmac as _sm_hmac
import json as _sm_json
import math as _sm_math
import logging as _sm_logging
import os as _sm_os
import re as _sm_re
import secrets as _sm_secrets
import shutil as _sm_shutil
import stat as _sm_stat
import threading as _sm_threading
import time as _sm_time
from functools import lru_cache as _sm_lru_cache
from pathlib import Path as _SMPath

_SM_LOCK = _sm_threading.Lock()
_SM_DELETE_LOCK = _sm_threading.Lock()
_SM_SECRET = _sm_secrets.token_bytes(32)
_SM_STATE = {'key': None, 'items': [], 'summary': {}, 'updated_at': None,
             'scanning': False, 'error': '', 'partial': False, 'started_at': None}
_SM_MAILBOX = _sm_re.compile(r'^[^\s@/\\]+@[^\s@/\\]+\.[^\s@/\\]+$')
_SM_REFRESH_SECONDS = 10
_SM_METADATA_BYTES = 256 * 1024
_SM_DISCOVERY_LOCK = _sm_threading.Lock()
_SM_DISCOVERY = {'key': None, 'time': 0, 'roots': [], 'partial': False}


def _sm_int(value, name, minimum, maximum):
    try:
        number = int(value)
    except (TypeError, ValueError, OverflowError):
        raise ValueError(name + '无效')
    if not minimum <= number <= maximum:
        raise ValueError(name + '超出范围')
    return number


def _sm_has_symlink(path):
    path = _SMPath(path)
    for current in (path, *path.parents):
        try:
            if _sm_stat.S_ISLNK(current.lstat().st_mode):
                return True
        except FileNotFoundError:
            continue
    return False


def _sm_roots():
    mail = _SMPath(CONFIG.mail_root).absolute()
    if _sm_has_symlink(mail):
        raise ValueError('邮件存储根目录不能是符号链接')
    mail = mail.resolve()
    raw = _sm_os.environ.get('MAIL_CONTROL_UPLOAD_ROOTS', '[]')
    try:
        entries = _sm_json.loads(raw)
    except (ValueError, TypeError):
        raise ValueError('MAIL_CONTROL_UPLOAD_ROOTS 必须为目录的 JSON 数组')
    if not isinstance(entries, list) or len(entries) > 16:
        raise ValueError('上传目录配置无效，最多允许 16 个专用目录')
    roots = []
    forbidden = {'/', '/tmp', '/var', '/var/tmp', '/opt', '/opt/mailu',
                 '/opt/mailu/data', '/home', '/root', str(_SMPath.home())}
    for value in entries:
        if not isinstance(value, str) or not value or not _SMPath(value).is_absolute():
            raise ValueError('上传目录必须使用绝对路径')
        path = _SMPath(value)
        if _sm_has_symlink(path):
            raise ValueError('上传目录不能包含符号链接')
        path = path.resolve()
        if (str(path) in forbidden or path == _SMPath(path.anchor)
                or path == mail or path in mail.parents or mail in path.parents):
            raise ValueError('只能配置专用临时上传目录，不能使用邮件目录或宽泛的系统目录')
        if any(path == other or path in other.parents or other in path.parents for other in roots):
            raise ValueError('上传目录不能重复或嵌套')
        roots.append(path)
    webmail, _ = _sm_webmail_roots()
    for path in webmail:
        if path == mail or path in mail.parents or mail in path.parents:
            continue
        if not any(path == other or path in other.parents or other in path.parents for other in roots):
            roots.append(path)
    return mail, roots


def _sm_webmail_storage():
    path = _SMPath(_sm_os.environ.get('MAIL_CONTROL_WEBMAIL_STORAGE_ROOT',
                                    '/opt/mailu/data/webmail/_data_/_default_/storage'))
    if not path.is_absolute() or _sm_has_symlink(path):
        raise ValueError('网页邮箱存储目录必须是无符号链接的绝对路径')
    return path.resolve()


def _sm_webmail_roots():
    """Discover only SnappyMail .files leaves, never the account storage itself."""
    root = _sm_webmail_storage()
    key = str(root)
    with _SM_DISCOVERY_LOCK:
        if _SM_DISCOVERY['key'] == key and _sm_time.monotonic() - _SM_DISCOVERY['time'] < 10:
            return list(_SM_DISCOVERY['roots']), _SM_DISCOVERY['partial']
        found, partial = [], False
        stack, count = [(root, 0)], 0
        deadline = _sm_time.monotonic() + .5
        while stack:
            directory, depth = stack.pop()
            if depth >= 4 or not directory.is_dir() or _sm_has_symlink(directory):
                continue
            try:
                with _sm_os.scandir(directory) as entries:
                    for entry in entries:
                        count += 1
                        if count > 20000 or len(found) >= 2000 or _sm_time.monotonic() > deadline:
                            partial = True
                            break
                        if entry.is_symlink() or not entry.is_dir(follow_symlinks=False):
                            continue
                        path = _SMPath(entry.path)
                        if entry.name == '.files':
                            if not _sm_has_symlink(path) and root in path.resolve().parents:
                                found.append(path.resolve())
                        elif not entry.name.startswith('.'):
                            stack.append((path, depth + 1))
            except (FileNotFoundError, PermissionError, NotADirectoryError):
                continue
            if partial:
                break
        _SM_DISCOVERY.update(key=key, time=_sm_time.monotonic(), roots=found, partial=partial)
        return list(found), partial


def _sm_temp_mailbox(root):
    try:
        parts = root.relative_to(_sm_webmail_storage()).parts
    except ValueError:
        return ''
    if 3 <= len(parts) <= 4 and parts[-1] == '.files':
        if len(parts) == 4 and _SM_MAILBOX.fullmatch(parts[2]):
            return parts[2]
        mailbox = parts[1] + '@' + parts[0]
        return mailbox if _SM_MAILBOX.fullmatch(mailbox) else ''
    return ''


def _sm_webmail_filename(path, identity):
    """Use plugin metadata only as a display label, never as a file authority."""
    try:
        storage = _sm_webmail_storage()
        if storage not in path.parents or path.parent.name != '.files':
            return None
        # Production storage is <data>/_data_/_default_/storage. Container
        # paths are what the plugin hashes; the host mount may live elsewhere.
        host_data = storage.parents[2]
        relative = path.relative_to(host_data).as_posix()
        container_root = _sm_os.environ.get('MAIL_CONTROL_WEBMAIL_CONTAINER_DATA_ROOT', '/data').rstrip('/')
        if not container_root.startswith('/') or '\\' in container_root:
            return None
        container_path = container_root + '/' + relative
        events = _SMPath(_sm_os.environ.get('MAIL_CONTROL_WEBMAIL_EVENTS_ROOT',
                                           str(host_data / 'mail-control-upload-events')))
        if not events.is_absolute() or _sm_has_symlink(events):
            return None
        metadata = events / (_sm_hashlib.sha256(container_path.encode()).hexdigest() + '.json')
        st = metadata.lstat()
        if not _sm_stat.S_ISREG(st.st_mode) or st.st_size > 8192 or _sm_has_symlink(metadata):
            return None
        with metadata.open('rb') as stream:
            raw = stream.read(8193)
        if len(raw) > 8192:
            return None
        value = _sm_json.loads(raw)
        if (not isinstance(value, dict) or value.get('path') != container_path
                or isinstance(value.get('size'), bool) or value.get('size') != identity[2]
                or isinstance(value.get('mtime'), bool)
                or not isinstance(value.get('mtime'), (int, float))):
            return None
        # PHP filemtime records whole seconds; reject metadata for any different
        # second and retain the actual filesystem identity for deletion tokens.
        if int(value['mtime']) != identity[3] // 1000000000:
            return None
        name = value.get('filename')
        if not isinstance(name, str):
            return None
        name = name.replace('\\', '/').rsplit('/', 1)[-1]
        name = ''.join(char for char in name if ord(char) >= 32 and not 127 <= ord(char) < 160)[:255].strip()
        if not name or name in {'.', '..'}:
            return None
        return name
    except (OSError, ValueError, TypeError, IndexError, OverflowError):
        return None


def storage_webmail_upload_events():
    """Read bounded, authenticated-plugin progress reports for display only.

    These are browser-reported upload observations, not SMTP delivery receipts.
    Their filenames/metadata never confer temporary-file deletion authority.
    """
    storage = _sm_webmail_storage()
    try:
        default = storage.parents[2] / 'mail-control-upload-events'
    except IndexError:
        return []
    root = _SMPath(_sm_os.environ.get('MAIL_CONTROL_WEBMAIL_EVENTS_ROOT', str(default)))
    if not root.is_absolute() or _sm_has_symlink(root) or not root.is_dir():
        return []
    now, deadline = _sm_time.time(), _sm_time.monotonic() + .5
    candidates = []
    try:
        with _sm_os.scandir(root) as entries:
            for count, entry in enumerate(entries):
                if count >= 10000 or _sm_time.monotonic() > deadline:
                    break
                match = _sm_re.fullmatch(r'progress-([a-f0-9]{64})\.json', entry.name)
                if not match or entry.is_symlink() or not entry.is_file(follow_symlinks=False):
                    continue
                path = _SMPath(entry.path)
                st = path.lstat()
                if not _sm_stat.S_ISREG(st.st_mode) or st.st_size > 8192 or st.st_mtime < now - 86400:
                    continue
                candidates.append((st.st_mtime, path, match.group(1), _sm_identity(st)))
    except OSError:
        return []
    candidates.sort(key=lambda item: item[0], reverse=True)
    result = []
    statuses = {'uploading', 'processing', 'completed', 'failed', 'cancelled'}
    for _, path, digest, identity in candidates[:1000]:
        if len(result) >= 100 or _sm_time.monotonic() > deadline:
            break
        try:
            if _sm_has_symlink(path) or _sm_identity(path.lstat()) != identity:
                continue
            with path.open('rb') as stream:
                raw = stream.read(8193)
            if len(raw) > 8192:
                continue
            value = _sm_json.loads(raw)
            if (not isinstance(value, dict) or value.get('id') != 'webmail-' + digest
                    or value.get('source') != 'webmail' or value.get('reported_by') != 'client'
                    or value.get('status') not in statuses
                    or not isinstance(value.get('actor'), str) or not _SM_MAILBOX.fullmatch(value['actor'])):
                continue
            total, received = value.get('total'), value.get('received')
            if any(isinstance(number, bool) or not isinstance(number, int) or not 0 <= number <= 1024 * 1024 * 1024
                   for number in (total, received)) or received > total:
                continue
            created, updated = value.get('created_at'), value.get('updated_at')
            if any(isinstance(number, bool) or not isinstance(number, (int, float))
                   or not _sm_math.isfinite(number) for number in (created, updated)):
                continue
            if not 0 < created <= updated <= now + 300 or updated < now - 86400:
                continue
            if value['status'] in {'uploading', 'processing'} and updated < now - 7200:
                continue
            files = value.get('files')
            if not isinstance(files, list) or len(files) > 100:
                continue
            sanitized = []
            for item in files:
                if not isinstance(item, dict) or not isinstance(item.get('filename'), str):
                    raise ValueError('invalid file metadata')
                size = item.get('size')
                if isinstance(size, bool) or not isinstance(size, int) or not 0 <= size <= 1024 * 1024 * 1024:
                    raise ValueError('invalid size')
                name = item['filename'].replace('\\', '/').rsplit('/', 1)[-1]
                name = ''.join(c for c in name if ord(c) >= 32 and not 127 <= ord(c) < 160).strip()[:255]
                if not name or name in {'.', '..'}:
                    raise ValueError('invalid filename')
                sanitized.append({'name': name, 'size': size})
            error = value.get('error', '')
            if not isinstance(error, str):
                continue
            result.append({'id': value['id'], 'source': 'webmail', 'actor': value['actor'][:255],
                           'total': total, 'received': received, 'status': value['status'],
                           'files': sanitized, 'error': error[:1024], 'created_at': created,
                           'updated_at': updated, 'reported_by': 'client'})
        except (OSError, ValueError, TypeError):
            continue
    return sorted(result, key=lambda item: item['updated_at'], reverse=True)[:100]


def _sm_root_id(root):
    return _sm_hashlib.sha256(str(root).encode()).hexdigest()[:20]


def _sm_identity(st):
    return [st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns]


def _sm_token(root, relative, st):
    payload = _sm_json.dumps({'root': _sm_root_id(root), 'path': relative,
                             'file': _sm_identity(st), 'expires': int(_sm_time.time()) + 3600},
                            separators=(',', ':'), ensure_ascii=True).encode()
    value = _sm_b64.urlsafe_b64encode(payload).rstrip(b'=')
    signature = _sm_hmac.new(_SM_SECRET, value, _sm_hashlib.sha256).hexdigest().encode()
    return (value + b'.' + signature).decode()


def _sm_decode_token(token):
    try:
        if not isinstance(token, str) or len(token) > 8192:
            raise ValueError()
        value, signature = token.encode('ascii').split(b'.', 1)
        expected = _sm_hmac.new(_SM_SECRET, value, _sm_hashlib.sha256).hexdigest().encode()
        if not _sm_hmac.compare_digest(signature, expected):
            raise ValueError()
        item = _sm_json.loads(_sm_b64.urlsafe_b64decode(value + b'=' * (-len(value) % 4)))
        if int(item.get('expires', 0)) < _sm_time.time():
            raise ValueError()
        relative = item['path']
        if (not isinstance(relative, str) or not relative or '\\' in relative
                or _SMPath(relative).is_absolute() or any(p in {'', '.', '..'} for p in relative.split('/'))):
            raise ValueError()
        return item
    except (ValueError, TypeError, KeyError, UnicodeError):
        raise ValueError('文件标识无效或已过期，请刷新后重新选择')


def _sm_walk(root, deadline, budget):
    if not root.is_dir():
        return
    stack = [(root, 0)]
    while stack:
        directory, depth = stack.pop()
        if depth > 32 or _sm_time.monotonic() > deadline or budget[0] <= 0:
            budget[1] = True
            return
        if _sm_has_symlink(directory) or (directory != root and root not in directory.resolve().parents):
            continue
        try:
            with _sm_os.scandir(directory) as entries:
                for entry in entries:
                    budget[0] -= 1
                    if budget[0] < 0 or _sm_time.monotonic() > deadline:
                        budget[1] = True
                        return
                    if entry.is_symlink():
                        continue
                    if entry.is_dir(follow_symlinks=False):
                        stack.append((_SMPath(entry.path), depth + 1))
                    elif entry.is_file(follow_symlinks=False):
                        # Path.lstat supplies the inode/device identity on Windows
                        # too; DirEntry.stat may report both as zero there.
                        path = _SMPath(entry.path)
                        current = path.lstat()
                        if _sm_stat.S_ISREG(current.st_mode):
                            yield path, current
        except (FileNotFoundError, PermissionError, NotADirectoryError):
            continue


def _sm_summary(items, roots):
    sources = {name: {'bytes': 0, 'files': 0} for name in ('mail', 'temp')}
    for item in items:
        sources[item['source']]['bytes'] += item['size']
        sources[item['source']]['files'] += 1
    disks = []
    seen = set()
    for source, root in roots:
        current = root
        while not current.exists() and current != current.parent:
            current = current.parent
        try:
            device = current.stat().st_dev
            if device in seen:
                continue
            seen.add(device)
            usage = _sm_shutil.disk_usage(current)
            disks.append({'source': source, 'total': usage.total, 'used': usage.used,
                          'free': usage.free, 'used_percent': round(usage.used * 100 / usage.total, 1) if usage.total else 0})
        except OSError:
            continue
    return {'sources': sources, 'disks': disks,
            'bytes': sum(v['bytes'] for v in sources.values()), 'files': len(items)}


def _sm_scan(key, mail, uploads):
    items, error, partial = [], '', False
    deadline = _sm_time.monotonic() + 30
    budget = [250000, False]
    try:
        if mail.is_dir():
            with _sm_os.scandir(mail) as boxes:
                for box in boxes:
                    if not _SM_MAILBOX.fullmatch(box.name) or not box.is_dir(follow_symlinks=False) or box.is_symlink():
                        continue
                    root = _SMPath(box.path)
                    for path, st in _sm_walk(root, deadline, budget):
                        relative = path.relative_to(root).as_posix()
                        parts = relative.split('/')
                        if len(parts) < 2 or parts[-2] not in {'new', 'cur'}:
                            continue
                        folder = '/'.join(parts[:-2]) or 'INBOX'
                        items.append({'source': 'mail', 'root_id': _sm_root_id(mail), 'mailbox': box.name,
                                      'id': path.name.split(':2,', 1)[0], 'folder': folder,
                                      'path': relative, 'filename': path.name, 'size': st.st_size,
                                      'mtime': st.st_mtime, 'attachment_state': 'not_loaded',
                                      'delete_mode': 'message', '_path': str(path), '_file': _sm_identity(st)})
                    if budget[1]:
                        break
        for root in uploads:
            mailbox = _sm_temp_mailbox(root)
            for path, st in _sm_walk(root, deadline, budget):
                items.append({'source': 'temp', 'root_id': _sm_root_id(root), 'mailbox': mailbox,
                              'path': path.relative_to(root).as_posix(), 'filename': path.name,
                              'size': st.st_size, 'mtime': st.st_mtime, 'delete_mode': 'temp',
                              'filename_note': '网页邮箱临时文件标识（原附件名未映射）' if root.name == '.files' else '',
                              '_path': str(path), '_file': _sm_identity(st)})
        partial = bool(budget[1])
        items.sort(key=lambda item: (item['mtime'], item['filename']), reverse=True)
    except Exception:
        _sm_logging.exception('Storage inventory failed')
        error = '存储扫描失败，请检查目录权限及后台日志'
    summary = _sm_summary(items, [('mail', mail)] + [('temp', p) for p in uploads])
    with _SM_LOCK:
        if _SM_STATE['key'] == key:
            _SM_STATE.update(items=items, summary=summary, updated_at=_sm_time.time(),
                             scanning=False, error=error, partial=partial)


@_sm_lru_cache(maxsize=512)
def _sm_metadata(path, identity):
    try:
        candidate = _SMPath(path)
        st = candidate.lstat()
        if _sm_stat.S_ISLNK(st.st_mode) or tuple(_sm_identity(st)) != identity or _sm_has_symlink(candidate):
            return {'attachment_state': 'changed'}
        with candidate.open('rb') as stream:
            raw = stream.read(_SM_METADATA_BYTES)
        msg = _sm_parser.BytesParser(policy=_sm_policy.default).parsebytes(raw)
        attachments = []
        for part in msg.walk():
            filename = part.get_filename()
            if filename or part.get_content_disposition() == 'attachment':
                attachments.append({'filename': str(filename or '(未命名附件)'),
                                    'content_type': part.get_content_type(), 'size': None,
                                    'inline': part.get_content_disposition() == 'inline'})
        return {'subject': str(msg.get('subject', '')), 'from': str(msg.get('from', '')),
                'date': str(msg.get('date', '')), 'attachments': attachments,
                'attachment_state': 'partial' if st.st_size > len(raw) else 'complete',
                'attachments_note': '附件属于邮件 MIME 内容，删除邮件会同时删除其全部附件。附件字节数不作截断估算。'}
    except (OSError, ValueError):
        return {'attachment_state': 'unavailable'}


def _sm_mail_search_meta():
    path = CONFIG.index_db_path
    if not path.exists():
        return {}
    try:
        with sqlite3.connect(path, timeout=2) as db:
            rows = db.execute("SELECT mailbox, relpath, subject_norm, from_norm FROM messages").fetchall()
        return {(r[0], r[1]): f"{r[2]} {r[3]}" for r in rows}
    except sqlite3.Error:
        return {}


def storage_snapshot(query=None):
    """Return a cached page immediately; at most one background scan per config."""
    query = query or {}
    def value(name, default=''):
        result = query.get(name, default)
        return result[0] if isinstance(result, list) and result else result
    source = str(value('source', 'all'))
    if source not in {'all', 'mail', 'temp'}:
        raise ValueError('存储来源无效')
    mailbox = str(value('mailbox')).strip().lower()
    if mailbox and not _SM_MAILBOX.fullmatch(mailbox):
        raise ValueError('邮箱地址无效')
    search = str(value('q')).strip().lower()[:255]
    offset = _sm_int(value('offset', 0), '偏移量', 0, 1000000)
    limit = _sm_int(value('limit', 25), '每页数量', 1, 100)
    min_age = max(300, _sm_int(_sm_os.environ.get('MAIL_CONTROL_UPLOAD_DELETE_MIN_AGE', 300), '清理保护时长', 0, 31536000))
    mail, uploads = _sm_roots()
    key = (str(mail), tuple(str(root) for root in uploads))
    with _SM_LOCK:
        if _SM_STATE['key'] != key:
            _SM_STATE.update(key=key, items=[], summary={}, updated_at=None,
                             scanning=False, error='', partial=False, started_at=None)
        stale = not _SM_STATE['updated_at'] or _sm_time.time() - _SM_STATE['updated_at'] >= _SM_REFRESH_SECONDS
        if not _SM_STATE['scanning'] and (stale or str(value('refresh', '0')) == '1'):
            _SM_STATE.update(scanning=True, started_at=_sm_time.time())
            _sm_threading.Thread(target=_sm_scan, args=(key, mail, uploads), daemon=True,
                                 name='mail-storage-inventory').start()
        state = {key: value for key, value in _SM_STATE.items() if key != 'items'}
        mail_search_meta = _sm_mail_search_meta() if (search and source in {'all', 'mail'}) else {}
        selected = [item for item in _SM_STATE['items'] if
                    (source == 'all' or item['source'] == source) and
                    (not mailbox or item['mailbox'].lower() == mailbox) and
                    (not search or search in (item['filename'] + ' ' + item['path'] + ' ' + item['mailbox'] + ' ' + mail_search_meta.get((item['mailbox'], item['path']), '')).lower())]
        page = [dict(item) for item in selected[offset:offset + limit]]
    roots = {_sm_root_id(root): root for root in uploads}
    for item in page:
        if item['source'] == 'temp':
            root = roots.get(item['root_id'])
            latest_change = max(item['mtime'], item['_file'][4] / 1000000000)
            item['deletable'] = _sm_time.time() - latest_change >= min_age
            item['delete_reason'] = '' if item['deletable'] else '正在保护最近上传的文件，请至少等待 ' + str(min_age // 60) + ' 分钟'
            try:
                path = _SMPath(item['_path'])
                st = path.lstat()
                if not root or _sm_has_symlink(path) or _sm_identity(st) != item['_file']:
                    raise ValueError()
                item['token'] = _sm_token(root, item['path'], st)
                filename = _sm_webmail_filename(path, item['_file'])
                if filename:
                    item['temporary_id'] = item['filename']
                    item['filename'] = filename
                    item['filename_note'] = '来自网页邮箱上传记录的原文件名；删除仅作用于对应临时文件'
            except (OSError, ValueError):
                item['deletable'] = False
                item['delete_reason'] = '文件位置或内容已变化，请刷新'
        elif str(value('attachments', '1')) == '1':
            item.update(_sm_metadata(item['_path'], tuple(item['_file'])))
        item.pop('_path', None)
        item.pop('_file', None)
    state.pop('key', None)
    webmail_storage = _sm_webmail_storage()
    _, discovery_partial = _sm_webmail_roots()
    state['partial'] = state['partial'] or discovery_partial
    state.update(items=page, total=len(selected), offset=offset, limit=limit,
                 refresh_seconds=_SM_REFRESH_SECONDS, delete_min_age=min_age,
                 webmail_storage={'path': str(webmail_storage), 'exists': webmail_storage.is_dir(),
                                  'discovery_partial': discovery_partial},
                 roots=[{'id': _sm_root_id(root), 'label': root.name, 'source': 'temp', 'exists': root.is_dir()} for root in uploads])
    return state


def _sm_is_open(st):
    """Refuse active Linux uploads, including files with old modification times."""
    proc = _SMPath('/proc')
    if _sm_os.name != 'posix' or not proc.is_dir():
        return False
    deadline, count = _sm_time.monotonic() + 3, 0
    try:
        with _sm_os.scandir(proc) as processes:
            for process in processes:
                if not process.name.isdigit():
                    continue
                try:
                    with _sm_os.scandir(_SMPath(process.path) / 'fd') as fds:
                        for fd in fds:
                            count += 1
                            if count > 50000 or _sm_time.monotonic() > deadline:
                                raise ValueError('无法及时确认文件是否正在使用，请稍后重试')
                            try:
                                current = fd.stat(follow_symlinks=True)
                                if current.st_dev == st.st_dev and current.st_ino == st.st_ino:
                                    return True
                            except FileNotFoundError:
                                pass
                except (FileNotFoundError, ProcessLookupError):
                    pass
                except PermissionError:
                    raise ValueError('无法确认文件是否正在使用，请检查存储服务权限')
    except OSError as exc:
        raise ValueError('无法确认文件是否正在使用，请稍后重试') from exc
    return False


def _sm_remove_temp(root, item, min_age):
    path = root / item['path']
    if _sm_has_symlink(path) or root not in path.resolve().parents:
        raise ValueError('文件路径不再有效，请刷新')
    st = path.lstat()
    if not _sm_stat.S_ISREG(st.st_mode) or _sm_identity(st) != item['file']:
        raise ValueError('文件内容已变化，请刷新')
    if _sm_time.time() - max(st.st_mtime, st.st_ctime) < min_age:
        raise ValueError('文件正在上传或处于最近上传保护期')
    if _sm_is_open(st):
        raise ValueError('文件正在使用，不能删除')
    # dir_fd + O_NOFOLLOW prevents a renamed intermediate directory escaping the
    # allowlist between validation and unlink. No Maildir path reaches this branch.
    if _sm_os.name == 'posix' and _sm_os.unlink in _sm_os.supports_dir_fd:
        descriptor = _sm_os.open(root, _sm_os.O_RDONLY | _sm_os.O_DIRECTORY | _sm_os.O_NOFOLLOW)
        try:
            parts = item['path'].split('/')
            for part in parts[:-1]:
                child = _sm_os.open(part, _sm_os.O_RDONLY | _sm_os.O_DIRECTORY | _sm_os.O_NOFOLLOW, dir_fd=descriptor)
                _sm_os.close(descriptor)
                descriptor = child
            current = _sm_os.stat(parts[-1], dir_fd=descriptor, follow_symlinks=False)
            if not _sm_stat.S_ISREG(current.st_mode) or _sm_identity(current) != item['file']:
                raise ValueError('文件内容已变化，请刷新')
            _sm_os.unlink(parts[-1], dir_fd=descriptor)
        finally:
            _sm_os.close(descriptor)
    else:
        if _sm_identity(path.lstat()) != item['file'] or _sm_has_symlink(path):
            raise ValueError('文件内容已变化，请刷新')
        path.unlink()
    return str(path)


def delete_storage_temp(payload):
    """Delete only signed, unchanged, old, inactive files in configured roots."""
    if not isinstance(payload, dict) or payload.get('confirm') is not True:
        raise ValueError('请明确确认删除选中的临时文件')
    tokens = payload.get('tokens')
    if not isinstance(tokens, list) or not 1 <= len(tokens) <= 100 or any(not isinstance(token, str) for token in tokens):
        raise ValueError('每次请选择 1 到 100 个临时文件')
    _, configured = _sm_roots()
    roots = {_sm_root_id(root): root for root in configured}
    plans = []
    for token in dict.fromkeys(tokens):
        item = _sm_decode_token(token)
        root = roots.get(item['root'])
        if root is None:
            raise ValueError('文件目录已不在允许清理的范围内')
        plans.append((token, root, item))
    min_age = max(300, _sm_int(_sm_os.environ.get('MAIL_CONTROL_UPLOAD_DELETE_MIN_AGE', 300), '清理保护时长', 0, 31536000))
    deleted, errors = [], []
    with _SM_DELETE_LOCK:
        for token, root, item in plans:
            try:
                path = _sm_remove_temp(root, item, min_age)
                deleted.append({'token': token, 'filename': _SMPath(item['path']).name, 'size': item['file'][2]})
                with _SM_LOCK:
                    _SM_STATE['items'] = [row for row in _SM_STATE['items'] if row['_path'] != path]
                    _SM_STATE['updated_at'] = None
                _sm_logging.warning('Global admin deleted expired temporary upload: root=%s filename=%r size=%s',
                                    _sm_root_id(root), _SMPath(item['path']).name, item['file'][2])
            except (OSError, ValueError) as exc:
                errors.append({'token': token, 'error': str(exc)})
    return {'deleted': deleted, 'errors': errors}


def verify_bcrypt_sha256(password, encoded):
    if not encoded or not encoded.startswith("$bcrypt-sha256$"):
        return False
    try:
        _, scheme, params, salt, digest = encoded.split("$", 4)
        if scheme != "bcrypt-sha256" or not params.startswith("v=2"):
            return False
        values = dict(item.split("=", 1) for item in params.split(","))
        variant = values.get("t", "2b")
        rounds = int(values.get("r", "12"))
        if variant not in {"2a", "2b", "2y"} or len(salt) != 22:
            return False
        digest_input = hmac.new(
            salt.encode("ascii"), password.encode("utf-8"), hashlib.sha256
        ).digest()
        bcrypt_input = base64.b64encode(digest_input)
        bcrypt_salt = "\x24" + variant + "\x24" + f"{rounds:02d}" + "\x24" + salt
        expected = bcrypt_salt + digest
        if _bcrypt is not None:
            actual = _bcrypt.hashpw(bcrypt_input, bcrypt_salt.encode("ascii")).decode("ascii")
        else:
            import crypt
            actual = crypt.crypt(bcrypt_input.decode("ascii"), bcrypt_salt)
        return hmac.compare_digest(actual, expected)
    except (ImportError, ValueError, TypeError, UnicodeError, OSError):
        return False


def is_global_admin(username):
    username = str(username or "").strip().lower()
    if not EMAIL_RE.fullmatch(username) or not CONFIG.db_path.exists():
        return False
    try:
        with sqlite3.connect(CONFIG.db_path) as db:
            row = db.execute(
                "SELECT password FROM user WHERE email = ? AND enabled = 1 AND global_admin = 1",
                (username,),
            ).fetchone()
        return bool(row)
    except sqlite3.Error:
        return False


def verify_mailu_admin(username, password):
    username = str(username or "").strip().lower()
    if not is_global_admin(username):
        return False
    try:
        with sqlite3.connect(CONFIG.db_path) as db:
            row = db.execute(
                "SELECT password FROM user WHERE email = ? AND enabled = 1 AND global_admin = 1",
                (username,),
            ).fetchone()
        return bool(row and verify_bcrypt_sha256(password, row[0]))
    except sqlite3.Error:
        return False


def hash_mailu_password(password):
    password = str(password or "")
    if not password:
        raise ValueError("密码不能为空")
    if _bcrypt is not None:
        salt_record = _bcrypt.gensalt(rounds=MAILU_BCRYPT_COST, prefix=b"2b")
        salt_record = salt_record.decode("ascii")
        hashed = _bcrypt.hashpw(
            base64.b64encode(
                hmac.new(
                    salt_record.rsplit("$", 1)[-1][:22].encode("ascii"),
                    password.encode("utf-8"),
                    hashlib.sha256,
                ).digest()
            ),
            salt_record.encode("ascii"),
        ).decode("ascii")
    else:
        import crypt
        # crypt.mksalt expects the actual Blowfish rounds (2**cost), while
        # bcrypt.gensalt expects the cost value itself.
        salt_record = crypt.mksalt(crypt.METHOD_BLOWFISH, rounds=1 << MAILU_BCRYPT_COST)
        salt = salt_record.rsplit("$", 1)[-1][:22]
        digest_input = base64.b64encode(
            hmac.new(salt.encode("ascii"), password.encode("utf-8"), hashlib.sha256).digest()
        )
        hashed = crypt.crypt(digest_input.decode("ascii"), salt_record)
    if not hashed or not hashed.startswith("$2"):
        raise RuntimeError("无法生成 Mailu 密码哈希")
    parts = hashed.split("$")
    if len(parts) != 4:
        raise RuntimeError("Mailu 密码哈希格式异常")
    variant, rounds, salt_and_digest = parts[1], parts[2], parts[3]
    salt = salt_and_digest[:22]
    digest = salt_and_digest[22:]
    return f"$bcrypt-sha256$v=2,t={variant},r={int(rounds)}${salt}${digest}"


def marketing_now():
    return datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat()


@contextmanager
def marketing_db():
    CONFIG.marketing_db_path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(CONFIG.marketing_db_path, timeout=30, check_same_thread=False)
    db.row_factory = sqlite3.Row
    try:
        yield db
    finally:
        db.close()


def init_marketing_db():
    global MARKETING_SCHEMA_ID
    with MARKETING_WRITE_LOCK:
        path = CONFIG.marketing_db_path.resolve()
        if path.exists():
            stat = path.stat()
            if MARKETING_SCHEMA_ID == (path, stat.st_dev, stat.st_ino):
                return
        with marketing_db() as db:
            db.executescript(
                """
                PRAGMA journal_mode=WAL;
                CREATE TABLE IF NOT EXISTS mc_groups (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL UNIQUE,
                    description TEXT NOT NULL DEFAULT '',
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS mc_contacts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    email TEXT NOT NULL,
                    name TEXT NOT NULL DEFAULT '',
                    group_id INTEGER,
                    active INTEGER NOT NULL DEFAULT 1,
                    attributes_json TEXT NOT NULL DEFAULT '{}',
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    UNIQUE(email, group_id),
                    FOREIGN KEY(group_id) REFERENCES mc_groups(id) ON DELETE SET NULL
                );
                CREATE INDEX IF NOT EXISTS mc_contacts_group_idx ON mc_contacts(group_id, active);
                CREATE TABLE IF NOT EXISTS mc_templates (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL UNIQUE,
                    subject TEXT NOT NULL DEFAULT '',
                    text_body TEXT NOT NULL DEFAULT '',
                    html_body TEXT NOT NULL DEFAULT '',
                    active INTEGER NOT NULL DEFAULT 1,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS mc_campaigns (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    sender TEXT NOT NULL,
                    sender_name TEXT NOT NULL DEFAULT '',
                    subject TEXT NOT NULL,
                    text_body TEXT NOT NULL DEFAULT '',
                    html_body TEXT NOT NULL DEFAULT '',
                    group_id INTEGER,
                    unsubscribe INTEGER NOT NULL DEFAULT 1,
                    track_open INTEGER NOT NULL DEFAULT 1,
                    track_click INTEGER NOT NULL DEFAULT 1,
                    rate_per_minute INTEGER NOT NULL DEFAULT 0,
                    threads INTEGER NOT NULL DEFAULT 0,
                    warmup INTEGER NOT NULL DEFAULT 0,
                    send_at TEXT NOT NULL,
                    status TEXT NOT NULL DEFAULT 'draft',
                    public_url TEXT NOT NULL DEFAULT '',
                    note TEXT NOT NULL DEFAULT '',
                    total INTEGER NOT NULL DEFAULT 0,
                    sent INTEGER NOT NULL DEFAULT 0,
                    failed INTEGER NOT NULL DEFAULT 0,
                    opened INTEGER NOT NULL DEFAULT 0,
                    clicked INTEGER NOT NULL DEFAULT 0,
                    last_error TEXT NOT NULL DEFAULT '',
                    created_at TEXT NOT NULL,
                    started_at TEXT,
                    finished_at TEXT,
                    updated_at TEXT NOT NULL,
                    FOREIGN KEY(group_id) REFERENCES mc_groups(id) ON DELETE SET NULL
                );
                CREATE INDEX IF NOT EXISTS mc_campaigns_status_idx ON mc_campaigns(status, send_at);
                CREATE TABLE IF NOT EXISTS mc_campaign_recipients (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    campaign_id INTEGER NOT NULL,
                    email TEXT NOT NULL,
                    name TEXT NOT NULL DEFAULT '',
                    attributes_json TEXT NOT NULL DEFAULT '{}',
                    status TEXT NOT NULL DEFAULT 'pending',
                    error TEXT NOT NULL DEFAULT '',
                    message_id TEXT NOT NULL DEFAULT '',
                    sent_at TEXT,
                    opened_at TEXT,
                    clicked_at TEXT,
                    UNIQUE(campaign_id, email),
                    FOREIGN KEY(campaign_id) REFERENCES mc_campaigns(id) ON DELETE CASCADE
                );
                CREATE INDEX IF NOT EXISTS mc_campaign_recipients_idx ON mc_campaign_recipients(campaign_id, status, id);
                CREATE TABLE IF NOT EXISTS mc_api_keys (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    key_prefix TEXT NOT NULL,
                    key_hash TEXT NOT NULL UNIQUE,
                    sender TEXT NOT NULL DEFAULT '',
                    sender_name TEXT NOT NULL DEFAULT '',
                    subject TEXT NOT NULL DEFAULT '',
                    template_id INTEGER NOT NULL DEFAULT 0,
                    group_id INTEGER,
                    unsubscribe INTEGER NOT NULL DEFAULT 1,
                    track_open INTEGER NOT NULL DEFAULT 1,
                    track_click INTEGER NOT NULL DEFAULT 1,
                    ip_whitelist TEXT NOT NULL DEFAULT '[]',
                    can_read INTEGER NOT NULL DEFAULT 0,
                    read_mailboxes TEXT NOT NULL DEFAULT '',
                    active INTEGER NOT NULL DEFAULT 1,
                    expires_at TEXT,
                    created_at TEXT NOT NULL,
                    last_used_at TEXT
                );
                CREATE TABLE IF NOT EXISTS mc_send_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    api_key_id INTEGER,
                    campaign_id INTEGER,
                    recipient TEXT NOT NULL,
                    sender TEXT NOT NULL,
                    subject TEXT NOT NULL DEFAULT '',
                    status TEXT NOT NULL,
                    error TEXT NOT NULL DEFAULT '',
                    message_id TEXT NOT NULL DEFAULT '',
                    opened_at TEXT,
                    clicked_at TEXT,
                    bounced_at TEXT,
                    created_at TEXT NOT NULL,
                    FOREIGN KEY(api_key_id) REFERENCES mc_api_keys(id) ON DELETE SET NULL,
                    FOREIGN KEY(campaign_id) REFERENCES mc_campaigns(id) ON DELETE SET NULL
                );
                CREATE INDEX IF NOT EXISTS mc_send_logs_created_idx ON mc_send_logs(created_at, status);
                CREATE INDEX IF NOT EXISTS mc_send_logs_apikey_idx ON mc_send_logs(api_key_id, created_at);
                CREATE INDEX IF NOT EXISTS mc_send_logs_campaign_idx ON mc_send_logs(campaign_id);
                """
            )
            campaign_columns = {row[1] for row in db.execute("PRAGMA table_info(mc_campaigns)").fetchall()}
            for column, definition in {
                "unsubscribe": "INTEGER NOT NULL DEFAULT 1",
                "threads": "INTEGER NOT NULL DEFAULT 0",
                "warmup": "INTEGER NOT NULL DEFAULT 0",
            }.items():
                if column not in campaign_columns:
                    db.execute(f"ALTER TABLE mc_campaigns ADD COLUMN {column} {definition}")
            api_columns = {row[1] for row in db.execute("PRAGMA table_info(mc_api_keys)").fetchall()}
            for column, definition in {
                "sender_name": "TEXT NOT NULL DEFAULT ''",
                "subject": "TEXT NOT NULL DEFAULT ''",
                "template_id": "INTEGER NOT NULL DEFAULT 0",
                "group_id": "INTEGER",
                "unsubscribe": "INTEGER NOT NULL DEFAULT 1",
                "track_open": "INTEGER NOT NULL DEFAULT 1",
                "track_click": "INTEGER NOT NULL DEFAULT 1",
                "ip_whitelist": "TEXT NOT NULL DEFAULT '[]'",
                "can_read": "INTEGER NOT NULL DEFAULT 0",
                "read_mailboxes": "TEXT NOT NULL DEFAULT ''",
            }.items():
                if column not in api_columns:
                    db.execute(f"ALTER TABLE mc_api_keys ADD COLUMN {column} {definition}")
            log_columns = {row[1] for row in db.execute("PRAGMA table_info(mc_send_logs)").fetchall()}
            for column in ("opened_at", "clicked_at", "bounced_at"):
                if column not in log_columns:
                    db.execute(f"ALTER TABLE mc_send_logs ADD COLUMN {column} TEXT")
            db.commit()
            stat = path.stat()
            MARKETING_SCHEMA_ID = (path, stat.st_dev, stat.st_ino)


def _json_object(value):
    if isinstance(value, dict):
        return value
    try:
        parsed = json.loads(value or "{}")
        return parsed if isinstance(parsed, dict) else {}
    except (TypeError, ValueError):
        return {}


def _iso_datetime(value, default_now=True):
    value = str(value or "").strip()
    if not value:
        return marketing_now() if default_now else ""
    try:
        parsed = datetime.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("发送时间格式无效") from exc
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=datetime.timezone.utc)
    return parsed.astimezone(datetime.timezone.utc).replace(microsecond=0).isoformat()


def _contact_entries(value):
    if value in (None, ""):
        return []
    entries = []
    if isinstance(value, list):
        for item in value:
            if isinstance(item, dict):
                entries.append(item)
            else:
                entries.append(str(item))
    else:
        for row in csv.reader(io.StringIO(str(value))):
            if not row or not any(str(cell).strip() for cell in row):
                continue
            entries.append({
                "email": row[0].strip(),
                "name": row[1].strip() if len(row) > 1 else "",
            })
    result = []
    seen = set()
    for item in entries:
        if isinstance(item, dict):
            address = str(item.get("email") or item.get("address") or "").strip().lower()
            name = str(item.get("name") or item.get("display_name") or "").strip()[:160]
            attributes = item.get("attributes") if isinstance(item.get("attributes"), dict) else {}
        else:
            address = str(item).strip().lower()
            name = ""
            attributes = {}
        if not EMAIL_RE.fullmatch(address):
            raise ValueError(f"联系人邮箱无效: {address}")
        if address not in seen:
            seen.add(address)
            result.append({"email": address, "name": name, "attributes": attributes})
    return result


def marketing_groups():
    init_marketing_db()
    with marketing_db() as db:
        rows = db.execute(
            """
            SELECT g.id, g.name, g.description, g.created_at, COUNT(c.id) AS total,
                   SUM(CASE WHEN c.active = 1 THEN 1 ELSE 0 END) AS active
            FROM mc_groups g LEFT JOIN mc_contacts c ON c.group_id = g.id
            GROUP BY g.id ORDER BY g.name
            """
        ).fetchall()
    return [
        {
            "id": row["id"],
            "name": row["name"],
            "description": row["description"],
            "created_at": row["created_at"],
            "total": row["total"],
            "active": row["active"] or 0,
        }
        for row in rows
    ]


def create_marketing_group(payload):
    init_marketing_db()
    name = str(payload.get("name") or "").strip()[:160]
    if not name:
        raise ValueError("联系人分组名称不能为空")
    now = marketing_now()
    try:
        with marketing_db() as db:
            cursor = db.execute(
                "INSERT INTO mc_groups(name, description, created_at, updated_at) VALUES (?, ?, ?, ?)",
                (name, str(payload.get("description") or "")[:500], now, now),
            )
            db.commit()
            return {"id": cursor.lastrowid, "name": name}
    except sqlite3.IntegrityError as exc:
        raise ValueError("联系人分组已存在") from exc


def import_marketing_contacts(payload):
    init_marketing_db()
    group_id = payload.get("group_id")
    group_name = str(payload.get("group_name") or "").strip()[:160]
    if group_id in (None, "") and group_name:
        existing = next((item for item in marketing_groups() if item["name"] == group_name), None)
        group_id = existing["id"] if existing else create_marketing_group({"name": group_name})["id"]
    if group_id not in (None, ""):
        try:
            group_id = int(group_id)
        except (TypeError, ValueError) as exc:
            raise ValueError("联系人分组无效") from exc
        with marketing_db() as db:
            if not db.execute("SELECT 1 FROM mc_groups WHERE id = ?", (group_id,)).fetchone():
                raise ValueError("联系人分组不存在")
    contacts = _contact_entries(payload.get("contacts") or payload.get("file_data"))
    if not contacts:
        raise ValueError("没有可导入的联系人")
    now = marketing_now()
    imported = 0
    with marketing_db() as db:
        for contact in contacts:
            db.execute(
                """
                INSERT INTO mc_contacts(email, name, group_id, active, attributes_json, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(email, group_id) DO UPDATE SET
                    name = excluded.name,
                    active = excluded.active,
                    attributes_json = excluded.attributes_json,
                    updated_at = excluded.updated_at
                """,
                (
                    contact["email"], contact["name"], group_id,
                    1 if payload.get("active", True) else 0,
                    json.dumps(contact["attributes"], ensure_ascii=False), now, now,
                ),
            )
            imported += 1
        db.commit()
    return {"imported": imported, "group_id": group_id}


def marketing_contacts(group_id=None, query="", limit=500):
    init_marketing_db()
    clauses = []
    params = []
    if group_id not in (None, "", "all"):
        clauses.append("c.group_id = ?")
        params.append(int(group_id))
    if query:
        clauses.append("(c.email LIKE ? OR c.name LIKE ?)")
        params.extend([f"%{query}%", f"%{query}%"])
    where = " WHERE " + " AND ".join(clauses) if clauses else ""
    with marketing_db() as db:
        rows = db.execute(
            f"""
            SELECT c.id, c.email, c.name, c.group_id, c.active, c.attributes_json,
                   c.created_at, g.name AS group_name
            FROM mc_contacts c LEFT JOIN mc_groups g ON g.id = c.group_id
            {where} ORDER BY c.id DESC LIMIT ?
            """,
            params + [min(1000, max(1, int(limit)))],
        ).fetchall()
    return [
        {
            "id": row["id"], "email": row["email"], "name": row["name"],
            "group_id": row["group_id"], "group_name": row["group_name"] or "未分组",
            "active": bool(row["active"]), "attributes": _json_object(row["attributes_json"]),
            "created_at": row["created_at"],
        }
        for row in rows
    ]


def delete_marketing_contacts(payload):
    init_marketing_db()
    emails = _contact_entries(payload.get("emails") or payload.get("contacts"))
    if not emails:
        raise ValueError("请选择要删除的联系人")
    addresses = [item["email"] for item in emails]
    with marketing_db() as db:
        placeholders = ",".join("?" for _ in addresses)
        cursor = db.execute(f"DELETE FROM mc_contacts WHERE email IN ({placeholders})", addresses)
        db.commit()
    return {"deleted": cursor.rowcount}


def marketing_templates():
    init_marketing_db()
    with marketing_db() as db:
        rows = db.execute(
            "SELECT id, name, subject, text_body, html_body, active, created_at, updated_at FROM mc_templates ORDER BY updated_at DESC"
        ).fetchall()
    return [dict(row) for row in rows]


def save_marketing_template(payload):
    init_marketing_db()
    name = str(payload.get("name") or "").strip()[:160]
    subject = str(payload.get("subject") or "").strip()[:500]
    html_body = str(payload.get("html") or payload.get("html_body") or "")[:MAX_BODY]
    text_body = str(payload.get("text") or payload.get("text_body") or "")[:MAX_BODY]
    if not name or not subject or not html_body and not text_body:
        raise ValueError("模板名称、主题和正文不能为空")
    now = marketing_now()
    try:
        with marketing_db() as db:
            template_id = payload.get("id")
            if template_id:
                db.execute(
                    "UPDATE mc_templates SET name = ?, subject = ?, text_body = ?, html_body = ?, updated_at = ? WHERE id = ?",
                    (name, subject, text_body, sanitize_html(html_body), now, int(template_id)),
                )
            else:
                cursor = db.execute(
                    "INSERT INTO mc_templates(name, subject, text_body, html_body, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?)",
                    (name, subject, text_body, sanitize_html(html_body), now, now),
                )
                template_id = cursor.lastrowid
            db.commit()
    except sqlite3.IntegrityError as exc:
        raise ValueError("模板名称已存在") from exc
    return {"id": int(template_id), "name": name}


def delete_marketing_template(template_id):
    init_marketing_db()
    with marketing_db() as db:
        db.execute("DELETE FROM mc_templates WHERE id = ?", (int(template_id),))
        db.commit()
    return {"deleted": int(template_id)}


def _template_values(value, contact):
    values = {"email": contact.get("email", ""), "name": contact.get("name", "")}
    values.update(_json_object(contact.get("attributes")))
    return re.sub(
        r"{{\s*([A-Za-z0-9_.-]+)\s*}}",
        lambda match: str(values.get(match.group(1), "")),
        str(value or ""),
    )


def _tracked_campaign_html(body, campaign_id, recipient_id, public_url, track_open, track_click):
    body = sanitize_html(body)
    base = str(public_url or CONFIG.public_url or "").rstrip("/")
    if not base:
        return body
    if track_click:
        def replace_link(match):
            target = match.group(2)
            if target.lower().startswith(("mailto:", "javascript:", "cid:")):
                return match.group(0)
            tracking = f"{base}/track/click?c={campaign_id}&r={recipient_id}&u={urllib.parse.quote(target, safe='')}"
            return f"{match.group(1)}{tracking}{match.group(3)}"

        body = re.sub(
            r"(?i)(href\s*=\s*[\"'])(https?://[^\"']+)([\"'])",
            replace_link,
            body,
        )
    if track_open:
        pixel = f'<img src="{html.escape(base)}/track/open?c={campaign_id}&r={recipient_id}" width="1" height="1" alt="" style="display:none">'
        body = f"{body}{pixel}"
    return body


def create_marketing_campaign(payload):
    init_marketing_db()
    sender = str(payload.get("from") or payload.get("sender") or "").strip().lower()
    if sender not in mailboxes():
        raise ValueError("发件人必须是当前 Mailu 中已启用的邮箱")
    template = None
    if payload.get("template_id"):
        with marketing_db() as db:
            template = db.execute("SELECT * FROM mc_templates WHERE id = ? AND active = 1", (int(payload["template_id"]),)).fetchone()
        if not template:
            raise ValueError("邮件模板不存在")
    subject = str(payload.get("subject") or (template["subject"] if template else "")).strip()[:500]
    html_body = str(payload.get("html") or payload.get("html_body") or (template["html_body"] if template else ""))[:MAX_BODY]
    text_body = str(payload.get("text") or payload.get("text_body") or (template["text_body"] if template else ""))[:MAX_BODY]
    if html_body and not text_body:
        text_body = html_to_text(html_body)[:MAX_BODY]
    if not subject or not html_body and not text_body:
        raise ValueError("营销任务主题和正文不能为空")
    group_id = payload.get("group_id")
    if group_id in (None, "", "all"):
        group_id = None
    else:
        group_id = int(group_id)
    contacts = _contact_entries(payload.get("recipients"))
    if group_id is not None:
        with marketing_db() as db:
            group = db.execute("SELECT id FROM mc_groups WHERE id = ?", (group_id,)).fetchone()
            if not group:
                raise ValueError("联系人分组不存在")
            rows = db.execute(
                "SELECT email, name, attributes_json FROM mc_contacts WHERE group_id = ? AND active = 1 ORDER BY id",
                (group_id,),
            ).fetchall()
        existing = {item["email"] for item in contacts}
        contacts.extend(
            {"email": row["email"], "name": row["name"], "attributes": _json_object(row["attributes_json"])}
            for row in rows if row["email"] not in existing
        )
    if not contacts:
        raise ValueError("请指定联系人分组或收件人")
    now = marketing_now()
    send_at = _iso_datetime(payload.get("send_at"))
    status = "scheduled" if send_at > now else "draft"
    try:
        rate = max(0, int(payload.get("rate_per_minute") or 0))
    except (TypeError, ValueError) as exc:
        raise ValueError("每分钟发送量无效") from exc
    if rate > 6000:
        raise ValueError("每分钟发送量不能超过 6000")
    with marketing_db() as db:
        cursor = db.execute(
            """
            INSERT INTO mc_campaigns(
                name, sender, sender_name, subject, text_body, html_body, group_id,
                unsubscribe, track_open, track_click, rate_per_minute, threads, warmup,
                send_at, status, public_url,
                note, total, created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                str(payload.get("name") or f"营销任务 {now[:10]}")[:160], sender,
                str(payload.get("sender_name") or payload.get("full_name") or "")[:160],
                subject, text_body, sanitize_html(html_body), group_id,
                1 if payload.get("unsubscribe", True) else 0,
                1 if payload.get("track_open", True) else 0,
                1 if payload.get("track_click", True) else 0,
                rate, max(0, int(payload.get("threads") or 0)),
                1 if payload.get("warmup", False) else 0,
                send_at, status, str(payload.get("public_url") or CONFIG.public_url).rstrip("/"),
                str(payload.get("note") or "")[:1000], len(contacts), now, now,
            ),
        )
        campaign_id = cursor.lastrowid
        db.executemany(
            "INSERT INTO mc_campaign_recipients(campaign_id, email, name, attributes_json) VALUES (?, ?, ?, ?)",
            [(campaign_id, item["email"], item["name"], json.dumps(item["attributes"], ensure_ascii=False)) for item in contacts],
        )
        db.commit()
    return {"id": campaign_id, "status": status, "total": len(contacts)}


def marketing_campaigns():
    init_marketing_db()
    with marketing_db() as db:
        rows = db.execute(
            "SELECT id, name, sender, sender_name, subject, text_body, html_body, group_id, unsubscribe, track_open, track_click, rate_per_minute, threads, warmup, send_at, status, public_url, note, total, sent, failed, opened, clicked, last_error, created_at, started_at, finished_at, updated_at FROM mc_campaigns ORDER BY id DESC"
        ).fetchall()
    return [dict(row) for row in rows]


def marketing_campaign_logs(campaign_id):
    init_marketing_db()
    with marketing_db() as db:
        rows = db.execute(
            "SELECT email, name, status, error, message_id, sent_at, opened_at, clicked_at FROM mc_campaign_recipients WHERE campaign_id = ? ORDER BY id DESC LIMIT 1000",
            (int(campaign_id),),
        ).fetchall()
    return [dict(row) for row in rows]


def _campaign_row(campaign_id):
    with marketing_db() as db:
        return db.execute("SELECT * FROM mc_campaigns WHERE id = ?", (int(campaign_id),)).fetchone()


def _campaign_send(campaign, recipient):
    contact = {
        "email": recipient["email"], "name": recipient["name"],
        "attributes": _json_object(recipient["attributes_json"]),
    }
    subject = _template_values(campaign["subject"], contact)
    text_body = _template_values(campaign["text_body"], contact)
    html_body = _template_values(campaign["html_body"], contact)
    html_body = _tracked_campaign_html(
        html_body, campaign["id"], recipient["id"], campaign["public_url"],
        campaign["track_open"], campaign["track_click"],
    )
    return send_message({
        "from": campaign["sender"], "from_name": campaign["sender_name"],
        "to": recipient["email"], "subject": subject, "text": text_body, "html": html_body,
        "unsubscribe": bool(campaign["unsubscribe"]), "public_url": campaign["public_url"],
    })


def _run_campaign(campaign_id):
    try:
        while not CAMPAIGN_STOP.is_set():
            with marketing_db() as db:
                campaign = db.execute("SELECT * FROM mc_campaigns WHERE id = ?", (campaign_id,)).fetchone()
                if not campaign or campaign["status"] != "sending":
                    return
                recipient = db.execute(
                    "SELECT * FROM mc_campaign_recipients WHERE campaign_id = ? AND status = 'pending' ORDER BY id LIMIT 1",
                    (campaign_id,),
                ).fetchone()
            if not recipient:
                now = marketing_now()
                with marketing_db() as db:
                    db.execute("UPDATE mc_campaigns SET status = 'completed', finished_at = ?, updated_at = ? WHERE id = ?", (now, now, campaign_id))
                    db.commit()
                return
            try:
                result = _campaign_send(campaign, recipient)
                with marketing_db() as db:
                    db.execute(
                        "UPDATE mc_campaign_recipients SET status = 'sent', message_id = ?, sent_at = ? WHERE id = ?",
                        (result.get("message_id", ""), marketing_now(), recipient["id"]),
                    )
                    db.execute("UPDATE mc_campaigns SET sent = sent + 1, updated_at = ? WHERE id = ?", (marketing_now(), campaign_id))
                    db.commit()
            except Exception as exc:
                with marketing_db() as db:
                    db.execute(
                        "UPDATE mc_campaign_recipients SET status = 'failed', error = ?, sent_at = ? WHERE id = ?",
                        (str(exc)[:1000], marketing_now(), recipient["id"]),
                    )
                    db.execute("UPDATE mc_campaigns SET failed = failed + 1, last_error = ?, updated_at = ? WHERE id = ?", (str(exc)[:1000], marketing_now(), campaign_id))
                    db.commit()
            delay = 60.0 / max(1, int(campaign["rate_per_minute"])) if campaign["rate_per_minute"] else 0
            if delay:
                CAMPAIGN_STOP.wait(delay)
    finally:
        with CAMPAIGN_THREADS_LOCK:
            CAMPAIGN_THREADS.pop(int(campaign_id), None)


def start_marketing_campaign(campaign_id):
    init_marketing_db()
    campaign_id = int(campaign_id)
    with marketing_db() as db:
        campaign = db.execute("SELECT * FROM mc_campaigns WHERE id = ?", (campaign_id,)).fetchone()
        if not campaign:
            raise ValueError("营销任务不存在")
        if campaign["status"] in {"completed", "canceled"}:
            raise ValueError("营销任务已结束")
        if campaign["total"] <= 0:
            raise ValueError("营销任务没有收件人")
        db.execute("UPDATE mc_campaigns SET status = 'sending', started_at = COALESCE(started_at, ?), updated_at = ? WHERE id = ?", (marketing_now(), marketing_now(), campaign_id))
        db.commit()
    with CAMPAIGN_THREADS_LOCK:
        thread = CAMPAIGN_THREADS.get(campaign_id)
        if thread and thread.is_alive():
            return {"started": True, "id": campaign_id}
        thread = threading.Thread(target=_run_campaign, args=(campaign_id,), daemon=True, name=f"mail-campaign-{campaign_id}")
        CAMPAIGN_THREADS[campaign_id] = thread
        thread.start()
    return {"started": True, "id": campaign_id}


def marketing_campaign_action(campaign_id, action):
    init_marketing_db()
    campaign_id = int(campaign_id)
    action = str(action or "").lower()
    if action in {"start", "resume"}:
        return start_marketing_campaign(campaign_id)
    if action not in {"pause", "cancel"}:
        raise ValueError("营销任务操作无效")
    status = "paused" if action == "pause" else "canceled"
    with marketing_db() as db:
        cursor = db.execute("UPDATE mc_campaigns SET status = ?, updated_at = ? WHERE id = ? AND status NOT IN ('completed', 'canceled')", (status, marketing_now(), campaign_id))
        db.commit()
    if not cursor.rowcount:
        raise ValueError("营销任务不存在或已结束")
    return {"id": campaign_id, "status": status}


def delete_marketing_campaign(campaign_id):
    init_marketing_db()
    campaign_id = int(campaign_id)
    with marketing_db() as db:
        row = db.execute("SELECT status FROM mc_campaigns WHERE id = ?", (campaign_id,)).fetchone()
        if not row:
            raise ValueError("营销任务不存在")
        if row["status"] == "sending":
            raise ValueError("发送中的任务请先暂停")
        db.execute("DELETE FROM mc_campaigns WHERE id = ?", (campaign_id,))
        db.commit()
    return {"deleted": campaign_id}


def marketing_summary():
    init_marketing_db()
    with marketing_db() as db:
        campaigns = db.execute("SELECT COUNT(*) FROM mc_campaigns").fetchone()[0]
        contacts = db.execute("SELECT COUNT(*) FROM mc_contacts WHERE active = 1").fetchone()[0]
        templates = db.execute("SELECT COUNT(*) FROM mc_templates WHERE active = 1").fetchone()[0]
        api_keys = db.execute("SELECT COUNT(*) FROM mc_api_keys WHERE active = 1").fetchone()[0]
        camp_row = db.execute(
            "SELECT COALESCE(SUM(CASE WHEN status = 'sent' THEN 1 ELSE 0 END), 0), "
            "COALESCE(SUM(CASE WHEN status = 'failed' THEN 1 ELSE 0 END), 0), "
            "COALESCE(SUM(CASE WHEN opened_at IS NOT NULL THEN 1 ELSE 0 END), 0), "
            "COALESCE(SUM(CASE WHEN clicked_at IS NOT NULL THEN 1 ELSE 0 END), 0) "
            "FROM mc_campaign_recipients"
        ).fetchone()
        api_row = db.execute(
            "SELECT COUNT(*), "
            "COALESCE(SUM(CASE WHEN status = 'sent' THEN 1 ELSE 0 END), 0), "
            "COALESCE(SUM(CASE WHEN status = 'failed' THEN 1 ELSE 0 END), 0), "
            "COALESCE(SUM(CASE WHEN opened_at IS NOT NULL THEN 1 ELSE 0 END), 0), "
            "COALESCE(SUM(CASE WHEN clicked_at IS NOT NULL THEN 1 ELSE 0 END), 0) "
            "FROM mc_send_logs WHERE api_key_id IS NOT NULL"
        ).fetchone()
    sent = int(camp_row[0] or 0) + int(api_row[1] or 0)
    failed = int(camp_row[1] or 0) + int(api_row[2] or 0)
    total = int(camp_row[0] or 0) + int(camp_row[1] or 0) + int(api_row[0] or 0)
    opened = int(camp_row[2] or 0) + int(api_row[3] or 0)
    clicked = int(camp_row[3] or 0) + int(api_row[4] or 0)
    return {
        "campaigns": campaigns, "contacts": contacts, "templates": templates, "api_keys": api_keys,
        "total": total, "sent": sent, "failed": failed,
        "delivery_rate": round(sent / total * 100, 2) if total else 0,
        "open_rate": round(opened / sent * 100, 2) if sent else 0,
        "click_rate": round(clicked / sent * 100, 2) if sent else 0,
    }


def _api_ip_values(value):
    if isinstance(value, list):
        raw_values = value
    elif isinstance(value, str) and value.strip().startswith("["):
        try:
            parsed = json.loads(value)
        except json.JSONDecodeError:
            parsed = None
        if isinstance(parsed, list):
            raw_values = parsed
        else:
            raw_values = re.split(r"[,;\n]+", value)
    else:
        raw_values = re.split(r"[,;\n]+", str(value or ""))
    values = []
    for raw in raw_values:
        item = str(raw or "").strip()
        if not item:
            continue
        try:
            values.append(str(ipaddress.ip_network(item, strict=False)) if "/" in item else str(ipaddress.ip_address(item)))
        except ValueError as exc:
            raise ValueError(f"IP 白名单格式无效：{item}") from exc
    return list(dict.fromkeys(values))


def _api_time_bound(value, end=False):
    value = str(value or "").strip()
    if not value:
        return ""
    try:
        parsed = datetime.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("时间范围格式无效") from exc
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=datetime.timezone.utc)
    if end and len(value) <= 10:
        parsed += datetime.timedelta(days=1)
    return parsed.astimezone(datetime.timezone.utc).replace(microsecond=0).isoformat()


def _api_template(template_id):
    if not template_id:
        return None
    with marketing_db() as db:
        row = db.execute(
            "SELECT id, subject, text_body, html_body FROM mc_templates WHERE id = ? AND active = 1",
            (int(template_id),),
        ).fetchone()
    if not row:
        raise ValueError("API 邮件模板不存在")
    return row


def _api_settings(payload, existing=None):
    existing = dict(existing) if existing else {}
    name = str(payload.get("name", existing.get("name", "默认发件 API")) or "默认发件 API").strip()[:160]
    sender = str(payload.get("sender", existing.get("sender", "")) or "").strip().lower()
    if not sender:
        raise ValueError("API 默认发件人不能为空")
    if sender not in mailboxes():
        raise ValueError("API 默认发件人必须是当前 Mailu 中已启用的邮箱")
    template_id = int(payload.get("template_id", existing.get("template_id", 0)) or 0)
    _api_template(template_id)
    return {
        "name": name,
        "sender": sender,
        "sender_name": str(payload.get("sender_name", existing.get("sender_name", "")) or "").strip()[:160],
        "subject": str(payload.get("subject", existing.get("subject", "")) or "").strip()[:500],
        "template_id": template_id,
        "group_id": int(payload.get("group_id", existing.get("group_id", 0)) or 0) or None,
        "unsubscribe": 1 if payload.get("unsubscribe", existing.get("unsubscribe", 1)) else 0,
        "track_open": 1 if payload.get("track_open", existing.get("track_open", 1)) else 0,
        "track_click": 1 if payload.get("track_click", existing.get("track_click", 1)) else 0,
        "ip_whitelist": _api_ip_values(payload.get("ip_whitelist", existing.get("ip_whitelist", []))),
        "can_read": 1 if payload.get("can_read", existing.get("can_read", 0)) else 0,
        "read_mailboxes": _api_read_scopes(payload.get("read_mailboxes", existing.get("read_mailboxes", ""))),
        "active": 1 if payload.get("active", existing.get("active", 1)) else 0,
        "expires_at": _iso_datetime(payload.get("expires_at", existing.get("expires_at")), default_now=False) or None,
    }


def create_marketing_api_key(payload):
    init_marketing_db()
    settings = _api_settings(payload)
    raw_key = "mc_live_" + secrets.token_urlsafe(27)
    now = marketing_now()
    with marketing_db() as db:
        cursor = db.execute(
            """
            INSERT INTO mc_api_keys(
                name, key_prefix, key_hash, sender, sender_name, subject, template_id, group_id,
                unsubscribe, track_open, track_click, ip_whitelist, can_read, read_mailboxes, active, expires_at, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                settings["name"], raw_key[:16], hashlib.sha256(raw_key.encode("utf-8")).hexdigest(),
                settings["sender"], settings["sender_name"], settings["subject"], settings["template_id"],
                settings["group_id"], settings["unsubscribe"], settings["track_open"], settings["track_click"],
                json.dumps(settings["ip_whitelist"], ensure_ascii=False), settings["can_read"], settings["read_mailboxes"],
                settings["active"], settings["expires_at"], now,
            ),
        )
        db.commit()
    return {"id": cursor.lastrowid, "name": settings["name"], "key": raw_key, **settings}


def _api_row_dict(row):
    values = dict(row)
    values["api_key"] = f"{values.pop('key_prefix', '')}..."
    values.pop("key_hash", None)
    values["api_name"] = values.get("name", "")
    values["addresser"] = values.get("sender", "")
    values["full_name"] = values.get("sender_name", "")
    values["active"] = bool(values.get("active", 0)) and not (values.get("expires_at") and values["expires_at"] <= marketing_now())
    values["ip_whitelist"] = _api_ip_values(values.get("ip_whitelist", []))
    values["can_read"] = bool(values.get("can_read", 0))
    values["read_mailboxes"] = str(values.get("read_mailboxes") or "")
    values["server_addresser"] = f"{CONFIG.public_url}/api/v1/send" if CONFIG.public_url else "/mail-control/api/v1/send"
    values["create_time"] = values.get("created_at", "")
    return values


def marketing_api_keys(filters=None):
    init_marketing_db()
    filters = filters or {}
    page = max(1, int(filters.get("page", 1) or 1))
    page_size = min(100, max(1, int(filters.get("page_size", 10) or 10)))
    keyword = str(filters.get("keyword", "") or "").strip()
    active = filters.get("active", -1)
    start = _api_time_bound(filters.get("start_time"))
    end = _api_time_bound(filters.get("end_time"), end=True)
    where = []
    where_params = []
    join_params = []
    if keyword:
        where.append("(k.name LIKE ? OR k.sender LIKE ? OR k.subject LIKE ?)")
        where_params.extend([f"%{keyword}%"] * 3)
    if str(active) in {"0", "1"}:
        where.append("k.active = ?")
        where_params.append(int(active))
    if start:
        where.append("k.created_at >= ?")
        where_params.append(start)
    if end:
        where.append("k.created_at < ?")
        where_params.append(end)
    where_sql = " WHERE " + " AND ".join(where) if where else ""
    log_filter = ""
    if start:
        log_filter += " AND l.created_at >= ?"
        join_params.append(start)
    if end:
        log_filter += " AND l.created_at < ?"
        join_params.append(end)
    select = f"""
        SELECT k.*, COUNT(l.id) AS send_count,
               COALESCE(SUM(CASE WHEN l.status = 'sent' THEN 1 ELSE 0 END), 0) AS success_count,
               COALESCE(SUM(CASE WHEN l.status = 'failed' THEN 1 ELSE 0 END), 0) AS fail_count,
               COALESCE(SUM(CASE WHEN l.status = 'bounced' OR l.bounced_at IS NOT NULL THEN 1 ELSE 0 END), 0) AS bounce_count,
               COALESCE(SUM(CASE WHEN l.opened_at IS NOT NULL THEN 1 ELSE 0 END), 0) AS opened_count,
               COALESCE(SUM(CASE WHEN l.clicked_at IS NOT NULL THEN 1 ELSE 0 END), 0) AS clicked_count
        FROM mc_api_keys k
        LEFT JOIN mc_send_logs l ON l.api_key_id = k.id{log_filter}
        {where_sql}
        GROUP BY k.id
        ORDER BY k.id DESC
        LIMIT ? OFFSET ?
    """
    count_sql = f"SELECT COUNT(*) FROM mc_api_keys k{where_sql}"
    with marketing_db() as db:
        total = db.execute(count_sql, where_params).fetchone()[0]
        rows = db.execute(select, join_params + where_params + [page_size, (page - 1) * page_size]).fetchall()
    result = []
    for row in rows:
        item = _api_row_dict(row)
        sent = int(item.get("success_count") or 0)
        total_sent = int(item.get("send_count") or 0)
        item["open_rate"] = round(int(item.get("opened_count") or 0) / sent * 100, 2) if sent else 0
        item["click_rate"] = round(int(item.get("clicked_count") or 0) / sent * 100, 2) if sent else 0
        item["bounce_rate"] = round(int(item.get("bounce_count") or 0) / total_sent * 100, 2) if total_sent else 0
        item["delivery_rate"] = round(sent / total_sent * 100, 2) if total_sent else 0
        result.append(item)
    return {"list": result, "total": total, "page": page, "page_size": page_size}


def marketing_api_overview(start_time="", end_time=""):
    init_marketing_db()
    start = _api_time_bound(start_time)
    end = _api_time_bound(end_time, end=True)
    where = ["api_key_id IS NOT NULL"]
    params = []
    if start:
        where.append("created_at >= ?")
        params.append(start)
    if end:
        where.append("created_at < ?")
        params.append(end)
    with marketing_db() as db:
        row = db.execute(
            f"""
            SELECT COUNT(*) AS total_send,
                   COALESCE(SUM(CASE WHEN status = 'sent' THEN 1 ELSE 0 END), 0) AS delivered,
                   COALESCE(SUM(CASE WHEN status = 'failed' THEN 1 ELSE 0 END), 0) AS failed,
                   COALESCE(SUM(CASE WHEN status = 'bounced' OR bounced_at IS NOT NULL THEN 1 ELSE 0 END), 0) AS bounced,
                   COALESCE(SUM(CASE WHEN opened_at IS NOT NULL THEN 1 ELSE 0 END), 0) AS opened,
                   COALESCE(SUM(CASE WHEN clicked_at IS NOT NULL THEN 1 ELSE 0 END), 0) AS clicked
            FROM mc_send_logs WHERE {' AND '.join(where)}
            """,
            params,
        ).fetchone()
    total = int(row["total_send"] or 0)
    delivered = int(row["delivered"] or 0)
    return {
        "total_send": total,
        "avg_delivery_rate": round(delivered / total * 100, 2) if total else 0,
        "avg_open_rate": round(int(row["opened"] or 0) / delivered * 100, 2) if delivered else 0,
        "avg_click_rate": round(int(row["clicked"] or 0) / delivered * 100, 2) if delivered else 0,
        "avg_bounce_rate": round(int(row["bounced"] or 0) / total * 100, 2) if total else 0,
        "failed": int(row["failed"] or 0),
    }


def update_marketing_api_key(payload):
    init_marketing_db()
    key_id = int(payload.get("id") or 0)
    with marketing_db() as db:
        existing = db.execute("SELECT * FROM mc_api_keys WHERE id = ?", (key_id,)).fetchone()
        if not existing:
            raise ValueError("发件 API 不存在")
        settings = _api_settings(payload, existing)
        raw_key = "mc_live_" + secrets.token_urlsafe(27) if payload.get("reset_key") else ""
        columns = [
            "name = ?", "sender = ?", "sender_name = ?", "subject = ?", "template_id = ?", "group_id = ?",
            "unsubscribe = ?", "track_open = ?", "track_click = ?", "ip_whitelist = ?",
            "can_read = ?", "read_mailboxes = ?", "active = ?", "expires_at = ?",
        ]
        params = [
            settings["name"], settings["sender"], settings["sender_name"], settings["subject"], settings["template_id"],
            settings["group_id"], settings["unsubscribe"], settings["track_open"], settings["track_click"],
            json.dumps(settings["ip_whitelist"], ensure_ascii=False),
            settings["can_read"], settings["read_mailboxes"], settings["active"], settings["expires_at"],
        ]
        if raw_key:
            columns.extend(["key_prefix = ?", "key_hash = ?"])
            params.extend([raw_key[:16], hashlib.sha256(raw_key.encode("utf-8")).hexdigest()])
        params.append(key_id)
        db.execute(f"UPDATE mc_api_keys SET {', '.join(columns)} WHERE id = ?", params)
        db.commit()
    return {"id": key_id, "key": raw_key, **settings}


def delete_marketing_api_key(key_id):
    init_marketing_db()
    with marketing_db() as db:
        cursor = db.execute("UPDATE mc_api_keys SET active = 0 WHERE id = ?", (int(key_id),))
        db.commit()
    if not cursor.rowcount:
        raise ValueError("发件 API 不存在")
    return {"deleted": int(key_id)}


def find_marketing_api_key(value):
    value = str(value or "").strip()
    if not value:
        return None
    if value.lower().startswith("bearer "):
        value = value[7:].strip()
    if len(value) > 200:
        return None
    init_marketing_db()
    with marketing_db() as db:
        row = db.execute(
            "SELECT * FROM mc_api_keys WHERE key_hash = ? AND active = 1",
            (hashlib.sha256(value.encode("utf-8")).hexdigest(),),
        ).fetchone()
        if not row:
            return None
        if row["expires_at"] and row["expires_at"] <= marketing_now():
            return None
        db.execute("UPDATE mc_api_keys SET last_used_at = ? WHERE id = ?", (marketing_now(), row["id"]))
        db.commit()
        return row


def api_key_ip_allowed(api_key, remote_ip):
    whitelist = _api_ip_values(api_key["ip_whitelist"] if "ip_whitelist" in api_key.keys() else [])
    if not whitelist:
        return True
    try:
        address = ipaddress.ip_address(str(remote_ip or "").strip())
    except ValueError:
        return False
    for item in whitelist:
        try:
            if address in ipaddress.ip_network(item, strict=False):
                return True
        except ValueError:
            continue
    return False


def log_marketing_send(api_key_id, campaign_id, recipient, sender, subject, status, error="", message_id=""):
    try:
        init_marketing_db()
        with marketing_db() as db:
            cursor = db.execute(
                "INSERT INTO mc_send_logs(api_key_id, campaign_id, recipient, sender, subject, status, error, message_id, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (api_key_id, campaign_id, recipient, sender, subject, status, error[:1000], message_id, marketing_now()),
            )
            db.commit()
            return cursor.lastrowid
    except sqlite3.Error:
        return None


def update_marketing_send(log_id, status, error="", message_id="", subject=None):
    if not log_id:
        return
    try:
        init_marketing_db()
        with marketing_db() as db:
            if subject is not None:
                db.execute(
                    "UPDATE mc_send_logs SET status = ?, error = ?, message_id = ?, subject = ? WHERE id = ?",
                    (status, error[:1000], message_id, str(subject)[:500], int(log_id)),
                )
            else:
                db.execute(
                    "UPDATE mc_send_logs SET status = ?, error = ?, message_id = ? WHERE id = ?",
                    (status, error[:1000], message_id, int(log_id)),
                )
            db.commit()
    except sqlite3.Error:
        pass


def _tracked_api_html(body, log_id, public_url, track_open, track_click):
    body = sanitize_html(body)
    base = str(public_url or CONFIG.public_url or "").rstrip("/")
    if not base:
        return body
    if track_click:
        def replace_link(match):
            target = match.group(2)
            if target.lower().startswith(("mailto:", "javascript:", "cid:")):
                return match.group(0)
            tracking = f"{base}/track/click?a=1&l={log_id}&u={urllib.parse.quote(target, safe='')}"
            return f"{match.group(1)}{tracking}{match.group(3)}"

        body = re.sub(r"(?i)(href\s*=\s*[\"'])(https?://[^\"']+)([\"'])", replace_link, body)
    if track_open:
        body += f'<img src="{html.escape(base)}/track/open?a=1&l={log_id}" width="1" height="1" alt="" style="display:none">'
    return body


def _api_payload_for_recipient(payload, api_key, recipient, log_id, public_url):
    if isinstance(recipient, dict):
        address = str(recipient.get("email") or recipient.get("recipient") or "").strip().lower()
        name = str(recipient.get("name") or "").strip()
        attributes = recipient.get("attributes") or recipient.get("attribs") or {}
    else:
        address, name, attributes = str(recipient).strip().lower(), "", {}
    if not isinstance(attributes, dict):
        attributes = {}
    template = _api_template(api_key["template_id"]) if api_key["template_id"] else None
    contact = {"email": address, "name": name, "attributes": attributes}
    item = dict(payload)
    item["from"] = str(payload.get("from") or api_key["sender"] or "").strip().lower()
    item["from_name"] = str(payload.get("from_name") or payload.get("sender_name") or api_key["sender_name"] or "").strip()
    item["subject"] = _template_values(str(payload.get("subject") or api_key["subject"] or (template["subject"] if template else "")), contact)
    item["text"] = _template_values(str(payload.get("text") or (template["text_body"] if template else "")), contact)
    item["html"] = _template_values(str(payload.get("html") or (template["html_body"] if template else "")), contact)
    eff_open = bool(payload["track_open"]) if "track_open" in payload else bool(api_key["track_open"])
    eff_click = bool(payload["track_click"]) if "track_click" in payload else bool(api_key["track_click"])
    if item["html"] and log_id:
        item["html"] = _tracked_api_html(item["html"], log_id, public_url, eff_open, eff_click)
    item["to"] = address
    item.setdefault("unsubscribe", bool(api_key["unsubscribe"]))
    item["public_url"] = public_url or CONFIG.public_url
    item.pop("recipients", None)
    item.pop("recipient", None)
    item.pop("attribs", None)
    item.pop("attributes", None)
    return item


def send_api_message(payload, api_key, public_url=""):
    recipients = payload.get("recipients")
    if recipients is None:
        recipients = payload.get("recipient") or payload.get("to")
    if isinstance(recipients, dict):
        recipients = [recipients]
    if isinstance(recipients, str):
        recipients = [item.strip() for item in recipients.replace(";", ",").split(",") if item.strip()]
    if not isinstance(recipients, list) or not recipients:
        raise ValueError("请提供 recipient、to 或 recipients")
    if len(recipients) > MAX_BATCH_ACCOUNTS:
        raise ValueError(f"一次最多发送 {MAX_BATCH_ACCOUNTS} 个收件人")
    sender = str(payload.get("from") or api_key["sender"] or "").strip().lower()
    allow_unlisted = False
    if sender not in mailboxes():
        if "@" not in sender:
            raise ValueError("发件人必须是当前 Mailu 中已启用邮箱或已托管域名的合法前缀")
        _sprefix, _sdom = sender.rsplit("@", 1)
        _hosted = {d["name"].lower() for d in list_domains()}
        if _sdom not in _hosted or len(_sprefix) > 64 or not CUSTOM_LOCAL_RE.fullmatch(_sprefix):
            raise ValueError("发件人必须是当前 Mailu 中已启用邮箱或已托管域名的合法前缀")
        allow_unlisted = True
    results = []
    for recipient in recipients:
        address = str(recipient.get("email") if isinstance(recipient, dict) else recipient).strip().lower()
        log_id = log_marketing_send(api_key["id"], None, address, sender, str(payload.get("subject") or api_key["subject"] or ""), "pending")
        item = _api_payload_for_recipient(payload, api_key, recipient, log_id, public_url)
        try:
            result = send_message(item, allow_unlisted_sender=allow_unlisted)
            message_id = result.get("message_id", "")
            update_marketing_send(log_id, "sent", message_id=message_id, subject=item.get("subject", ""))
            results.append({"recipient": address, "sent": True, "message_id": message_id, "log_id": log_id})
        except Exception as exc:
            update_marketing_send(log_id, "failed", str(exc), subject=item.get("subject", ""))
            if len(recipients) == 1:
                raise
            results.append({"recipient": address, "sent": False, "error": str(exc), "log_id": log_id})
    if len(results) == 1:
        return results[0]
    return {
        "sent": sum(1 for item in results if item.get("sent")),
        "failed": sum(1 for item in results if not item.get("sent")),
        "results": results,
    }


# --- MassMail Panel Integration API v1 Helpers ---
_LAST_DELIV_API_SYNC = 0.0

def api_v1_get_meta(api_key):
    cfg = deliverability_config(mask_secret=True)
    doms = [d["name"] for d in list_domains()]
    SENT_INDEX._ensure_ready()
    db = SENT_INDEX._connect()
    try:
        sup_cnt = int(db.execute("SELECT COUNT(*) FROM suppressed_recipients").fetchone()[0] or 0)
        today_start = time.mktime(time.localtime()[:3] + (0, 0, 0, 0, 0, -1))
        today_sent = int(db.execute("SELECT COUNT(*) FROM sent_messages WHERE sent_at >= ?", (today_start,)).fetchone()[0] or 0)
        since_15m = time.time() - 900
        recent_rows = db.execute(
            "SELECT delivery_status, COUNT(*) FROM sent_messages WHERE sent_at >= ? GROUP BY delivery_status",
            (since_15m,),
        ).fetchall()
    finally:
        db.close()
    recent_map = {str(r[0]): int(r[1]) for r in recent_rows}
    default_pool = []
    for d in doms[:4]:
        default_pool.append(f"notice@{d}")
        default_pool.append(f"notices@{d}")
    return {
        "ok": True,
        "domains": doms,
        "default_sender_pool": default_pool,
        "deliverability": {
            "turtle_domains": cfg.get("turtle_domains", []),
            "turtle_concurrency": cfg.get("turtle_concurrency", 2),
            "turtle_rate_delay_sec": cfg.get("turtle_rate_delay_sec", 4),
            "polite_domains": cfg.get("polite_domains", []),
            "polite_concurrency": cfg.get("polite_concurrency", 4),
            "polite_rate_delay_sec": cfg.get("polite_rate_delay_sec", 1),
            "daily_quota": cfg.get("daily_quota", 1500),
            "today_sent": today_sent,
            "relay_enabled": bool(cfg.get("relay_enabled")),
            "relay_domains": cfg.get("relay_domains", []),
            "relay_as_fallback": bool(cfg.get("relay_as_fallback")),
            "relay_allowed_sender_domains": list(cfg.get("relay_allowed_sender_domains") or []),
            "otp_sender_email": cfg.get("otp_sender_email", ""),
            "auto_suppress_bounces": bool(cfg.get("auto_suppress_bounces", True)),
        },
        "suppressed_count": sup_cnt,
        "recent_15m": recent_map,
    }


def api_v1_list_suppressions(api_key, limit=10000):
    SENT_INDEX._ensure_ready()
    db = SENT_INDEX._connect()
    try:
        rows = db.execute(
            "SELECT email, source, reason, updated_at FROM suppressed_recipients ORDER BY updated_at DESC LIMIT ?",
            (min(20000, max(1, int(limit or 10000))),),
        ).fetchall()
        total = int(db.execute("SELECT COUNT(*) FROM suppressed_recipients").fetchone()[0] or 0)
    finally:
        db.close()
    return {
        "ok": True,
        "total": total,
        "emails": [str(r[0]).lower() for r in rows if r[0]],
        "items": [{"email": str(r[0]).lower(), "source": str(r[1]), "reason": str(r[2])[:200]} for r in rows[:500]],
    }


def api_v1_delivery_status(payload, api_key):
    global _LAST_DELIV_API_SYNC
    mids_raw = payload.get("message_ids") or []
    if not isinstance(mids_raw, list):
        raise ValueError("message_ids 必须为数组")
    now = time.monotonic()
    if now - _LAST_DELIV_API_SYNC >= 5.0:
        _LAST_DELIV_API_SYNC = now
        SENT_INDEX.trigger_log_sync(tail=4000)
    clean_mids = []
    for m in mids_raw[:500]:
        s = str(m or "").strip()
        if s:
            clean_mids.append(s)
            if not s.startswith("<"):
                clean_mids.append("<" + s + ">")
            else:
                clean_mids.append(s.strip("<>"))
    clean_mids = list(dict.fromkeys(clean_mids))
    statuses = {}
    SENT_INDEX._ensure_ready()
    db = SENT_INDEX._connect()
    try:
        if clean_mids:
            for i in range(0, len(clean_mids), 200):
                chunk = clean_mids[i:i+200]
                ph = ",".join("?" for _ in chunk)
                rows = db.execute(
                    f"SELECT message_id, delivery_status, dsn, status_detail, relay, sent_at FROM sent_messages WHERE message_id IN ({ph})",
                    chunk,
                ).fetchall()
                for r in rows:
                    mid = str(r[0] or "")
                    info = {
                        "status": str(r[1] or "archived"),
                        "dsn": str(r[2] or ""),
                        "detail": str(r[3] or "")[:300],
                        "relay": str(r[4] or ""),
                        "sent_at": float(r[5] or 0),
                    }
                    statuses[mid] = info
                    statuses[mid.strip("<>")] = info
        since_15m = time.time() - 900
        recent_rows = db.execute(
            "SELECT delivery_status, dsn, status_detail, sender FROM sent_messages WHERE sent_at >= ? ORDER BY sent_at DESC LIMIT 300",
            (since_15m,),
        ).fetchall()
    finally:
        db.close()
    r_total = len(recent_rows)
    r_deferred = 0
    r_policy_5xx = 0
    r_hard_bounce = 0
    dom_freq_limited = {}
    for st, dsn, det, snd in recent_rows:
        st_l = str(st or "").lower()
        det_s = str(det or "")
        if st_l == "deferred":
            r_deferred += 1
        elif st_l == "bounced":
            if is_hard_bounce(dsn, det_s):
                r_hard_bounce += 1
            elif "domain frequency limited" in det_s.lower():
                s_low = str(snd or "").strip().lower()
                s_dom = s_low.rsplit("@", 1)[-1] if "@" in s_low else "unknown"
                dom_freq_limited[s_dom] = dom_freq_limited.get(s_dom, 0) + 1
            elif POLICY_BLOCK_EXCLUDE_RE.search(det_s):
                r_policy_5xx += 1
    return {
        "ok": True,
        "statuses": statuses,
        "health_15m": {
            "total": r_total,
            "deferred": r_deferred,
            "deferred_ratio": round(r_deferred / r_total, 4) if r_total else 0.0,
            "hard_bounce": r_hard_bounce,
            "policy_5xx": r_policy_5xx,
            "domain_freq_limited_domains": dom_freq_limited,
        },
    }


def test_marketing_api_key(key_id, payload, public_url=""):
    init_marketing_db()
    with marketing_db() as db:
        api_key = db.execute("SELECT * FROM mc_api_keys WHERE id = ? AND active = 1", (int(key_id),)).fetchone()
    if not api_key:
        raise ValueError("发件 API 不存在、已停用或已过期")
    if api_key["expires_at"] and api_key["expires_at"] <= marketing_now():
        raise ValueError("发件 API 已过期")
    recipient = str(payload.get("recipient") or "").strip().lower()
    if not recipient:
        raise ValueError("测试邮箱不能为空")
    template = _api_template(api_key["template_id"]) if api_key["template_id"] else None
    test_payload = {"recipient": recipient}
    if not api_key["subject"] and not (template and template["subject"]):
        test_payload["subject"] = "API 测试邮件"
    if not (template and (template["text_body"] or template["html_body"])):
        test_payload["text"] = "这是一封 API 测试邮件，用于验证发件 API 配置。"
    return send_api_message(test_payload, api_key, public_url)


def track_open(campaign_id, recipient_id):
    init_marketing_db()
    with marketing_db() as db:
        row = db.execute("SELECT opened_at FROM mc_campaign_recipients WHERE id = ? AND campaign_id = ?", (int(recipient_id), int(campaign_id))).fetchone()
        if row and not row["opened_at"]:
            now = marketing_now()
            db.execute("UPDATE mc_campaign_recipients SET opened_at = ? WHERE id = ?", (now, int(recipient_id)))
            db.execute("UPDATE mc_campaigns SET opened = opened + 1, updated_at = ? WHERE id = ?", (now, int(campaign_id)))
            db.commit()


def track_click(campaign_id, recipient_id):
    init_marketing_db()
    with marketing_db() as db:
        row = db.execute("SELECT clicked_at FROM mc_campaign_recipients WHERE id = ? AND campaign_id = ?", (int(recipient_id), int(campaign_id))).fetchone()
        if row and not row["clicked_at"]:
            now = marketing_now()
            db.execute("UPDATE mc_campaign_recipients SET clicked_at = ? WHERE id = ?", (now, int(recipient_id)))
            db.execute("UPDATE mc_campaigns SET clicked = clicked + 1, updated_at = ? WHERE id = ?", (now, int(campaign_id)))
            db.commit()


def track_api_open(log_id):
    init_marketing_db()
    with marketing_db() as db:
        db.execute(
            "UPDATE mc_send_logs SET opened_at = COALESCE(opened_at, ?) WHERE id = ? AND api_key_id IS NOT NULL",
            (marketing_now(), int(log_id)),
        )
        db.commit()


def track_api_click(log_id):
    init_marketing_db()
    with marketing_db() as db:
        db.execute(
            "UPDATE mc_send_logs SET clicked_at = COALESCE(clicked_at, ?) WHERE id = ? AND api_key_id IS NOT NULL",
            (marketing_now(), int(log_id)),
        )
        db.commit()


def marketing_scheduler():
    while not CAMPAIGN_STOP.wait(10):
        try:
            init_marketing_db()
            now = marketing_now()
            with marketing_db() as db:
                rows = db.execute(
                    "SELECT id FROM mc_campaigns WHERE status = 'scheduled' AND send_at <= ? OR status = 'sending'",
                    (now,),
                ).fetchall()
            for row in rows:
                try:
                    start_marketing_campaign(row["id"])
                except (ValueError, OSError, sqlite3.Error):
                    continue
        except (OSError, sqlite3.Error):
            continue


def decode_value(value):
    if not value:
        return ""
    try:
        return str(email.header.make_header(email.header.decode_header(value)))
    except (ValueError, UnicodeError):
        return value


class EmailHTMLSanitizer(HTMLParser):
    """Keep normal email markup while removing active content and unsafe URLs."""

    DROP_TAGS = {"form", "iframe", "object", "script"}
    DROP_VOID = {"base", "embed", "input", "link", "meta"}
    VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}

    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.parts = []
        self.drop_depth = 0

    @staticmethod
    def safe_url(value, tag, attribute):
        value = str(value or "").strip()
        scheme = urllib.parse.urlsplit(value).scheme.lower()
        if scheme in {"javascript", "vbscript"}:
            return ""
        if scheme == "data" and not (tag == "img" and attribute == "src"):
            return ""
        if scheme == "cid" and tag != "img":
            return ""
        return value

    def _attrs(self, tag, attrs):
        output = []
        for name, value in attrs:
            name = name.lower()
            if name.startswith("on") or name in {"srcdoc", "formaction"}:
                continue
            if value is not None and name in {"href", "src", "action"}:
                value = self.safe_url(value, tag, name)
                if not value:
                    continue
            if value is None:
                output.append(f" {name}")
            else:
                output.append(f' {name}="{html.escape(value, quote=True)}"')
        return "".join(output)

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        if self.drop_depth:
            if tag in self.DROP_TAGS and tag not in self.VOID_TAGS:
                self.drop_depth += 1
            return
        if tag in self.DROP_VOID:
            return
        if tag in self.DROP_TAGS:
            self.drop_depth = 1
            return
        self.parts.append(f"<{tag}{self._attrs(tag, attrs)}>")

    def handle_startendtag(self, tag, attrs):
        tag = tag.lower()
        if self.drop_depth or tag in self.DROP_TAGS or tag in self.DROP_VOID:
            return
        self.parts.append(f"<{tag}{self._attrs(tag, attrs)} />")

    def handle_endtag(self, tag):
        tag = tag.lower()
        if self.drop_depth:
            if tag in self.DROP_TAGS:
                self.drop_depth -= 1
            return
        if tag not in self.VOID_TAGS:
            self.parts.append(f"</{tag}>")

    def handle_data(self, data):
        if not self.drop_depth:
            self.parts.append(data)

    def handle_entityref(self, name):
        if not self.drop_depth:
            self.parts.append(f"&{name};")

    def handle_charref(self, name):
        if not self.drop_depth:
            self.parts.append(f"&#{name};")

    def handle_comment(self, data):
        if not self.drop_depth:
            self.parts.append(f"<!--{data}-->")


def sanitize_html(value):
    parser = EmailHTMLSanitizer()
    try:
        parser.feed(str(value or ""))
        parser.close()
        return "".join(parser.parts)
    except (TypeError, ValueError):
        return html.escape(str(value or ""))


class PlainTextExtractor(HTMLParser):
    BREAK_TAGS = {"br", "div", "li", "p", "section", "table", "tr"}
    SKIP_TAGS = {"style", "script", "head", "noscript"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self._skip = 0

    def handle_starttag(self, tag, attrs):
        t = tag.lower()
        if t in self.SKIP_TAGS:
            self._skip += 1
        elif not self._skip and t in self.BREAK_TAGS:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        t = tag.lower()
        if t in self.SKIP_TAGS and self._skip:
            self._skip -= 1
        elif not self._skip and t in self.BREAK_TAGS:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self._skip:
            self.parts.append(data)


def html_to_text(value):
    parser = PlainTextExtractor()
    try:
        parser.feed(str(value or ""))
        parser.close()
        return re.sub(r"\n{3,}", "\n\n", "".join(parser.parts)).strip()
    except (TypeError, ValueError):
        return re.sub(r"<[^>]+>", " ", str(value or "")).strip()


def content_id(value):
    value = re.sub(r"[^A-Za-z0-9_.-]", "", str(value or ""))
    return value[:120]


def decode_attachment(item, index):
    if not isinstance(item, dict):
        raise ValueError("附件格式无效")
    filename = str(item.get("filename") or f"attachment-{index}").strip()
    filename = Path(filename).name[:255]
    if not filename or filename in {".", ".."}:
        filename = f"attachment-{index}"
    data_value = item.get("data_url") or item.get("data_base64") or item.get("data") or ""
    if not isinstance(data_value, str):
        raise ValueError("附件数据无效")
    data_url = ""
    content_type = str(item.get("content_type") or "").strip().lower()
    if data_value.startswith("data:"):
        header, separator, encoded = data_value.partition(",")
        if not separator or ";base64" not in header.lower():
            raise ValueError("附件必须使用 base64 数据")
        data_url = data_value
        metadata = header[5:].split(";", 1)[0].strip().lower()
        if metadata:
            content_type = content_type or metadata
        data_value = encoded
    try:
        raw = base64.b64decode(data_value, validate=True)
    except (ValueError, TypeError, base64.binascii.Error) as exc:
        raise ValueError("附件 base64 数据无效") from exc
    limit = upload_policy()["single_mb"] * 1024 * 1024
    if len(raw) > limit:
        raise ValueError(f"单个附件不能超过 {limit // 1024 // 1024} MB")
    content_type = content_type or mimetypes.guess_type(filename)[0] or "application/octet-stream"
    if "/" not in content_type:
        content_type = "application/octet-stream"
    cid = content_id(item.get("content_id"))
    inline = bool(item.get("inline")) or bool(cid)
    if inline and not cid:
        cid = f"mail-control-image-{secrets.token_hex(8)}"
    return {
        "filename": filename,
        "content_type": content_type,
        "data": raw,
        "data_url": data_url,
        "cid": cid,
        "inline": inline,
    }


def parse_attachments(items):
    if items in (None, ""):
        return []
    policy = upload_policy()
    if not isinstance(items, list) or len(items) > policy["max_count"]:
        raise ValueError(f"附件数量不能超过 {policy['max_count']} 个")
    attachments = []
    total = 0
    for index, item in enumerate(items, 1):
        attachment = decode_attachment(item, index)
        total += len(attachment["data"])
        if total > policy["total_mb"] * 1024 * 1024:
            raise ValueError(f"附件总大小不能超过 {policy['total_mb']} MB")
        attachments.append(attachment)
    return attachments


def normalize_entry(value):
    value = str(value or "").strip().lower()
    if value.startswith("@"):
        domain = value[1:]
        if not DOMAIN_RE.fullmatch(domain):
            raise ValueError("无效的域名")
        return "@" + domain
    if not EMAIL_RE.fullmatch(value):
        raise ValueError("请输入完整邮箱地址，或以 @ 开头的域名")
    return value


def read_map(kind):
    path = CONFIG.list_files[kind]
    if not path.exists():
        return []
    entries = []
    seen = set()
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        try:
            item = normalize_entry(line)
        except ValueError:
            continue
        if item not in seen:
            seen.add(item)
            entries.append(item)
    return sorted(entries)


def write_map(kind, entries):
    path = CONFIG.list_files[kind]
    path.parent.mkdir(parents=True, exist_ok=True)
    body = "# Managed by Mail Control\n" + "\n".join(entries) + "\n"
    with WRITE_LOCK:
        fd, temp_path = tempfile.mkstemp(prefix=f".{kind}.", dir=path.parent)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as stream:
                stream.write(body)
                stream.flush()
                os.fsync(stream.fileno())
            os.chmod(temp_path, 0o640)
            os.replace(temp_path, path)
        finally:
            if os.path.exists(temp_path):
                os.unlink(temp_path)


def reload_rspamd():
    # Rspamd watches maps, but a HUP makes the change visible immediately.
    try:
        subprocess.run(["docker", "kill", "-s", "HUP", "mailu-antispam-1"],
                       capture_output=True, timeout=10)
    except (OSError, subprocess.SubprocessError):
        pass


def mailboxes():
    values = []
    if CONFIG.db_path.exists():
        try:
            with sqlite3.connect(CONFIG.db_path) as db:
                rows = db.execute(
                    "SELECT email FROM user WHERE enabled = 1 ORDER BY email"
                ).fetchall()
                values = [row[0] for row in rows if row[0]]
        except sqlite3.Error:
            values = []
    if not values and CONFIG.mail_root.exists():
        values = sorted(p.name for p in CONFIG.mail_root.iterdir() if p.is_dir() and "@" in p.name)
    return values


def normalize_domain(value):
    value = str(value or "").strip().lower().rstrip(".")
    if not DOMAIN_RE.fullmatch(value):
        raise ValueError("域名无效")
    return value


def normalize_localpart(value, domain):
    value = str(value or "").strip().lower()
    if "@" in value:
        localpart, supplied_domain = value.rsplit("@", 1)
        if supplied_domain != domain:
            raise ValueError(f"邮箱 {value} 不属于域名 {domain}")
    else:
        localpart = value
    if not localpart or len(localpart) > 80 or not EMAIL_RE.fullmatch(f"{localpart}@{domain}"):
        raise ValueError(f"邮箱前缀无效: {value}")
    return localpart


def list_domains():
    if not CONFIG.db_path.exists():
        return []
    with sqlite3.connect(CONFIG.db_path) as db:
        rows = db.execute(
            """
            SELECT d.name, d.max_users, d.max_quota_bytes, COUNT(u.email)
            FROM domain d LEFT JOIN user u ON u.domain_name = d.name
            GROUP BY d.name, d.max_users, d.max_quota_bytes
            ORDER BY d.name
            """
        ).fetchall()
    result = []
    for name, max_users, max_quota_bytes, used in rows:
        result.append({
            "name": name,
            "max_users": max_users,
            "max_quota_bytes": max_quota_bytes,
            "used": used,
            "remaining": None if max_users == -1 else max(0, max_users - used),
        })
    return result


def list_accounts(domain):
    domain = normalize_domain(domain)
    if not CONFIG.db_path.exists():
        return []
    with sqlite3.connect(CONFIG.db_path) as db:
        rows = db.execute(
            "SELECT email, global_admin, enabled, quota_bytes, created_at, comment "
            "FROM user WHERE domain_name = ? ORDER BY email",
            (domain,),
        ).fetchall()
    return [
        {
            "email": email,
            "global_admin": bool(global_admin),
            "enabled": bool(enabled),
            "quota_bytes": quota_bytes,
            "created_at": created_at,
            "comment": comment or "",
        }
        for email, global_admin, enabled, quota_bytes, created_at, comment in rows
    ]


def parse_batch_localparts(value, domain):
    if isinstance(value, str):
        values = re.split(r"[\r\n,;]+", value)
    elif isinstance(value, list):
        values = value
    else:
        values = []
    result = []
    seen = set()
    for item in values:
        localpart = normalize_localpart(item, domain)
        if localpart not in seen:
            seen.add(localpart)
            result.append(localpart)
    if not result:
        raise ValueError("请至少填写一个邮箱前缀")
    if len(result) > MAX_BATCH_ACCOUNTS:
        raise ValueError(f"一次最多处理 {MAX_BATCH_ACCOUNTS} 个邮箱")
    return result


def create_batch_accounts(payload):
    domain = normalize_domain(payload.get("domain"))
    localparts = parse_batch_localparts(payload.get("localparts"), domain)
    generate_password = bool(payload.get("generate_password"))
    common_password = str(payload.get("password") or "")
    if not generate_password and not common_password:
        raise ValueError("请输入非空统一密码，或选择自动生成密码")
    change_pw_next_login = bool(payload.get("change_pw_next_login"))
    created = []
    skipped = []
    credentials = []
    today = datetime.date.today().isoformat()
    with WRITE_LOCK:
        with sqlite3.connect(CONFIG.db_path) as db:
            db.row_factory = sqlite3.Row
            domain_row = db.execute(
                "SELECT name, max_users, max_quota_bytes FROM domain WHERE name = ?",
                (domain,),
            ).fetchone()
            if not domain_row:
                raise ValueError(f"域名不存在: {domain}")
            existing = {
                row[0] for row in db.execute(
                    "SELECT localpart FROM user WHERE domain_name = ?", (domain,)
                ).fetchall()
            }
            new_localparts = [item for item in localparts if item not in existing]
            skipped = [f"{item}@{domain}" for item in localparts if item in existing]
            max_users = domain_row["max_users"]
            if max_users != -1 and len(existing) + len(new_localparts) > max_users:
                raise ValueError(
                    f"域名 {domain} 配额不足：当前 {len(existing)}/{max_users}，本次还需要 {len(new_localparts)} 个名额"
                )
            quota_bytes = int(payload.get("quota_bytes") or domain_row["max_quota_bytes"] or DEFAULT_USER_QUOTA)
            if quota_bytes <= 0:
                raise ValueError("邮箱配额必须大于 0")
            if domain_row["max_quota_bytes"] and quota_bytes > domain_row["max_quota_bytes"]:
                raise ValueError("邮箱配额不能超过域名配额上限")
            try:
                for localpart in new_localparts:
                    email_address = f"{localpart}@{domain}"
                    password = secrets.token_urlsafe(12) if generate_password else common_password
                    db.execute(
                        """
                        INSERT INTO user (
                            created_at, updated_at, comment, localpart, password,
                            quota_bytes, global_admin, enable_imap, enable_pop,
                            forward_enabled, forward_destination, reply_enabled,
                            reply_subject, reply_body, displayed_name, spam_enabled,
                            domain_name, email, spam_threshold, forward_keep,
                            reply_enddate, enabled, quota_bytes_used, reply_startdate,
                            spam_mark_as_read, allow_spoofing, change_pw_next_login
                        ) VALUES (?, NULL, '', ?, ?, ?, 0, 1, 1, 0, NULL, 0,
                                  NULL, NULL, '', 1, ?, ?, 80, 1, '2999-12-31',
                                  1, 0, '1900-01-01', 1, 0, ?)
                        """,
                        (
                            today,
                            localpart,
                            hash_mailu_password(password),
                            quota_bytes,
                            domain,
                            email_address,
                            int(change_pw_next_login),
                        ),
                    )
                    created.append(email_address)
                    if generate_password:
                        credentials.append({"email": email_address, "password": password})
                db.commit()
            except Exception:
                db.rollback()
                raise
    return {"created": created, "skipped": skipped, "credentials": credentials}


def delete_batch_accounts(payload):
    domain = normalize_domain(payload.get("domain"))
    raw_emails = payload.get("emails")
    if not isinstance(raw_emails, list) or not raw_emails:
        raise ValueError("请选择至少一个邮箱")
    emails = []
    seen = set()
    for item in raw_emails:
        localpart = normalize_localpart(item, domain)
        email_address = f"{localpart}@{domain}"
        if email_address not in seen:
            seen.add(email_address)
            emails.append(email_address)
    if len(emails) > MAX_BATCH_ACCOUNTS:
        raise ValueError(f"一次最多处理 {MAX_BATCH_ACCOUNTS} 个邮箱")
    purge_data = bool(payload.get("purge_data", True))
    deleted = []
    protected = []
    missing = []
    data_errors = []
    with WRITE_LOCK:
        with sqlite3.connect(CONFIG.db_path) as db:
            try:
                for email_address in emails:
                    row = db.execute(
                        "SELECT global_admin FROM user WHERE email = ? AND domain_name = ?",
                        (email_address, domain),
                    ).fetchone()
                    if row is None:
                        missing.append(email_address)
                        continue
                    if row[0]:
                        protected.append(email_address)
                        continue
                    for table in ("fetch", "manager", "token"):
                        try:
                            db.execute(f"DELETE FROM {table} WHERE user_email = ?", (email_address,))
                        except sqlite3.OperationalError:
                            pass
                    db.execute("DELETE FROM user WHERE email = ?", (email_address,))
                    deleted.append(email_address)
                db.commit()
            except Exception:
                db.rollback()
                raise
        if purge_data:
            root = CONFIG.mail_root.resolve()
            for email_address in deleted:
                mailbox_path = (CONFIG.mail_root / email_address).resolve()
                if root not in mailbox_path.parents:
                    data_errors.append(f"{email_address}: 邮箱路径无效")
                    continue
                try:
                    if mailbox_path.is_symlink():
                        mailbox_path.unlink()
                    elif mailbox_path.is_dir():
                        shutil.rmtree(mailbox_path)
                except OSError as exc:
                    data_errors.append(f"{email_address}: {exc}")
    if deleted:
        MAIL_INDEX.delete_mailboxes(deleted)
        if purge_data:
            try:
                mail_notes.purge_mailbox_notes(deleted)
            except Exception:
                logging.exception("Failed to purge notes for deleted mailboxes")
    return {
        "deleted": deleted,
        "protected": protected,
        "missing": missing,
        "data_errors": data_errors,
    }


def safe_mailbox(value):
    if value not in mailboxes():
        raise ValueError("邮箱不存在或已停用")
    path = (CONFIG.mail_root / value).resolve()
    root = CONFIG.mail_root.resolve()
    if root not in path.parents or not path.is_dir():
        raise ValueError("邮箱路径无效")
    return path


def message_files(mailbox, new_only=False, folder=""):
    root = safe_mailbox(mailbox)
    return _message_files(root, new_only, folder)


def _message_files(root, new_only=False, folder=""):
    folders = []
    # Walk mailbox directories, never message files, tmp or virtual indexes.
    for directory, children, _ in os.walk(root, followlinks=False):
        parent = Path(directory)
        for name in ("new", "cur"):
            candidate = parent / name
            if name not in children or candidate.is_symlink() or (new_only and name != "new"):
                continue
            relative = parent.relative_to(root).as_posix()
            folder_name = "INBOX" if relative == "." else relative
            if not folder or folder == "ALL" or folder_name == folder:
                folders.append((candidate, folder_name))
        children[:] = [name for name in children if name not in {"new", "cur", "tmp", "virtual"}]
    result = []
    for folder_path, folder_name in folders:
        with os.scandir(folder_path) as entries:
            for item in entries:
                try:
                    if item.is_file(follow_symlinks=False) and not item.name.startswith("."):
                        relative = Path(item.path).relative_to(root).as_posix()
                        result.append((item.stat().st_mtime, relative, folder_name))
                except FileNotFoundError:
                    continue  # IMAP can rename a message while it is being listed.
    return sorted(result, reverse=True)


def safe_message(mailbox, relative):
    root = safe_mailbox(mailbox)
    relative = urllib.parse.unquote(relative or "")
    path = (root / relative).resolve()
    if root not in path.parents or path.parent.name not in {"new", "cur"} or not path.is_file():
        raise ValueError("邮件路径无效")
    return path


def release_message(mailbox, relative):
    root = safe_mailbox(mailbox)
    relative = urllib.parse.unquote(relative or "")
    path = (root / relative).resolve()
    if root not in path.parents or path.parent.name not in {"new", "cur"}:
        raise ValueError("邮件路径无效")
    junk_folders = {".Junk", ".Spam", ".Quarantine", "Junk", "Spam", "Quarantine"}
    folder_dir = path.parent.parent.name
    if folder_dir not in junk_folders or not path.is_file():
        raise ValueError("只有垃圾邮件或隔离区中的邮件可以放行")
    storage_id = path.name.split(":2,", 1)[0]
    dove_folder = folder_dir[1:] if folder_dir.startswith(".") else folder_dir
    moved_via_doveadm = False
    try:
        output = _doveadm("fetch", "-u", mailbox, "uid storageid", "mailbox", dove_folder)
        uid = ""
        for block in output.split("\f"):
            rec = dict(line.split(": ", 1) for line in block.strip().splitlines() if ": " in line)
            if rec.get("storageid") == storage_id and rec.get("uid", "").isdigit():
                uid = rec["uid"]
                break
        if uid:
            with WRITE_LOCK:
                _doveadm("move", "-u", mailbox, "INBOX", "mailbox", dove_folder, "uid", uid)
            moved_via_doveadm = True
    except (ValueError, OSError):
        moved_via_doveadm = False
    new_rel = ""
    if moved_via_doveadm:
        for sub in ("new", "cur"):
            d = root / sub
            if d.is_dir():
                for entry in d.iterdir():
                    if entry.name.split(":2,", 1)[0] == storage_id and entry.is_file():
                        new_rel = entry.relative_to(root).as_posix()
                        break
            if new_rel:
                break
    else:
        target_dir = root / path.parent.name
        target_dir.mkdir(parents=True, exist_ok=True)
        target = target_dir / path.name
        if target.exists():
            target = target_dir / f"{path.name}.released-{secrets.token_hex(6)}"
        with WRITE_LOCK:
            os.replace(path, target)
        new_rel = target.relative_to(root).as_posix()
        try:
            _doveadm("force-resync", "-u", mailbox, "INBOX")
        except (ValueError, OSError):
            pass
    MAIL_INDEX.sync(force=True)
    with _SM_LOCK:
        _SM_STATE["updated_at"] = None
    return {
        "released": True,
        "mailbox": mailbox,
        "from": relative,
        "path": new_rel,
    }


def parse_message(path):
    raw = path.read_bytes()
    message = BytesParser(policy=email.policy.default).parsebytes(raw)
    text_parts = []
    html_parts = []
    attachments = []
    inline_images = {}
    for part_index, part in enumerate(message.walk()):
        if part.is_multipart():
            continue
        disposition = part.get_content_disposition()
        filename = part.get_filename()
        content_type = part.get_content_type()
        payload = part.get_payload(decode=True) or b""
        cid = str(part.get("Content-ID") or "").strip().strip("<>")
        if cid and content_type.startswith("image/") and payload:
            inline_images[cid] = f"data:{content_type};base64,{base64.b64encode(payload).decode('ascii')}"
        if disposition == "attachment" or (filename and not cid):
            attachments.append({
                "part": part_index,
                "filename": decode_value(filename or "attachment"),
                "content_type": content_type,
                "size": len(payload),
            })
            continue
        if content_type not in {"text/plain", "text/html"}:
            continue
        try:
            content = part.get_content()
        except (LookupError, UnicodeError):
            content = payload.decode("utf-8", "replace")
        if not isinstance(content, str):
            content = payload.decode("utf-8", "replace")
        if content_type == "text/html":
            html_parts.append(content)
        elif content_type == "text/plain":
            text_parts.append(content)
    html_body = "\n\n".join(html_parts)
    for cid, data_url in inline_images.items():
        html_body = html_body.replace(f"cid:{cid}", data_url).replace(f"cid:<{cid}>", data_url)
    subj_decoded = decode_value(message.get("subject"))
    text_joined = "\n\n".join(text_parts)
    clean_html = sanitize_html(html_body)
    return {
        "subject": subj_decoded,
        "from": decode_value(message.get("from")),
        "to": decode_value(message.get("to")),
        "cc": decode_value(message.get("cc")),
        "date": decode_value(message.get("date")),
        "message_id": decode_value(message.get("message-id")),
        "text": text_joined,
        "html": clean_html,
        "insights": extract_mail_insights(subj_decoded, text_joined, clean_html),
        "attachments": attachments,
        "size": len(raw),
    }


@lru_cache(maxsize=4096)
def _message_headers(path, file_id):
    # Stop at the MIME header boundary instead of reading attachments for a list.
    headers = bytearray()
    with path.open("rb") as stream:
        for line in stream:
            headers.extend(line)
            if line in {b"\n", b"\r\n"} or len(headers) >= MAX_BODY:
                break
    message = email.parser.BytesHeaderParser(policy=email.policy.default).parsebytes(headers)
    return {key: decode_value(message.get(key)) for key in ("subject", "from", "to", "cc", "date")}



class MailSearchIndex:
    """Persistent incremental SQLite (+ FTS5 trigram) index for fast Maildir search."""

    BODY_LIMIT = 128 * 1024

    def __init__(self):
        self._lock = threading.Lock()
        self._last_sync = 0.0
        self._throttle = 4.0
        self._schema_ready = False
        self._has_trigram = None
        self._dir_mtimes = {}
        self._sync_event = threading.Event()
        self._bg_started = False
        self._syncing = False

    def _connect(self):
        path = CONFIG.index_db_path
        path.parent.mkdir(parents=True, exist_ok=True)
        db = sqlite3.connect(path, timeout=15, check_same_thread=False)
        db.execute("PRAGMA busy_timeout=10000")
        db.execute("PRAGMA journal_mode=WAL")
        db.execute("PRAGMA synchronous=NORMAL")
        db.execute("PRAGMA temp_store=MEMORY")
        db.execute("PRAGMA cache_size=-16384")
        if not self._schema_ready:
            self._init_schema(db)
        return db

    def _init_schema(self, db):
        db.executescript(
            """
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                mailbox TEXT NOT NULL,
                domain TEXT NOT NULL,
                relpath TEXT NOT NULL,
                msg_id TEXT NOT NULL,
                folder TEXT NOT NULL,
                unread INTEGER NOT NULL DEFAULT 0,
                mtime REAL NOT NULL,
                size INTEGER NOT NULL,
                dev INTEGER NOT NULL,
                ino INTEGER NOT NULL,
                mtime_ns INTEGER NOT NULL,
                ctime_ns INTEGER NOT NULL,
                subject TEXT NOT NULL DEFAULT '',
                from_addr TEXT NOT NULL DEFAULT '',
                to_addr TEXT NOT NULL DEFAULT '',
                cc_addr TEXT NOT NULL DEFAULT '',
                date_str TEXT NOT NULL DEFAULT '',
                message_id TEXT NOT NULL DEFAULT '',
                dedup_key TEXT NOT NULL DEFAULT '',
                has_attachments INTEGER NOT NULL DEFAULT 0,
                subject_norm TEXT NOT NULL DEFAULT '',
                from_norm TEXT NOT NULL DEFAULT '',
                to_norm TEXT NOT NULL DEFAULT '',
                body_norm TEXT NOT NULL DEFAULT '',
                all_norm TEXT NOT NULL DEFAULT '',
                UNIQUE(mailbox, relpath)
            );
            CREATE INDEX IF NOT EXISTS idx_msg_mtime ON messages(mtime DESC, mailbox, relpath);
            CREATE INDEX IF NOT EXISTS idx_msg_domain_mtime ON messages(domain, mtime DESC);
            CREATE INDEX IF NOT EXISTS idx_msg_box_mtime ON messages(mailbox, mtime DESC, id DESC);
            CREATE INDEX IF NOT EXISTS idx_msg_box_folder_mtime ON messages(mailbox, folder, mtime DESC);
            CREATE INDEX IF NOT EXISTS idx_msg_unread_mtime ON messages(unread, mtime DESC);
            """
        )
        cols = {r[1] for r in db.execute("PRAGMA table_info(messages)").fetchall()}
        if "message_id" not in cols:
            db.execute("ALTER TABLE messages ADD COLUMN message_id TEXT NOT NULL DEFAULT ''")
        if "dedup_key" not in cols:
            db.execute("ALTER TABLE messages ADD COLUMN dedup_key TEXT NOT NULL DEFAULT ''")
        db.execute("CREATE INDEX IF NOT EXISTS idx_msg_dedup ON messages(dedup_key, mtime DESC)")
        db.execute("CREATE INDEX IF NOT EXISTS idx_msg_mid ON messages(message_id)")
        self._backfill_dedup(db)
        if self._has_trigram is None:
            try:
                db.execute(
                    "CREATE VIRTUAL TABLE IF NOT EXISTS messages_fts USING fts5("
                    "subject_norm, from_norm, to_norm, body_norm, mailbox, "
                    "content='messages', content_rowid='id', tokenize='trigram')"
                )
                db.executescript(
                    """
                    CREATE TRIGGER IF NOT EXISTS messages_ai AFTER INSERT ON messages BEGIN
                        INSERT INTO messages_fts(rowid, subject_norm, from_norm, to_norm, body_norm, mailbox)
                        VALUES (new.id, new.subject_norm, new.from_norm, new.to_norm, new.body_norm, new.mailbox);
                    END;
                    CREATE TRIGGER IF NOT EXISTS messages_ad AFTER DELETE ON messages BEGIN
                        INSERT INTO messages_fts(messages_fts, rowid, subject_norm, from_norm, to_norm, body_norm, mailbox)
                        VALUES ('delete', old.id, old.subject_norm, old.from_norm, old.to_norm, old.body_norm, old.mailbox);
                    END;
                    CREATE TRIGGER IF NOT EXISTS messages_au AFTER UPDATE OF subject_norm, from_norm, to_norm, body_norm, mailbox ON messages BEGIN
                        INSERT INTO messages_fts(messages_fts, rowid, subject_norm, from_norm, to_norm, body_norm, mailbox)
                        VALUES ('delete', old.id, old.subject_norm, old.from_norm, old.to_norm, old.body_norm, old.mailbox);
                        INSERT INTO messages_fts(rowid, subject_norm, from_norm, to_norm, body_norm, mailbox)
                        VALUES (new.id, new.subject_norm, new.from_norm, new.to_norm, new.body_norm, new.mailbox);
                    END;
                    """
                )
                self._has_trigram = True
            except sqlite3.OperationalError:
                self._has_trigram = False
        db.commit()
        try:
            CONFIG.index_db_path.chmod(0o600)
        except OSError:
            pass
        self._schema_ready = True

    @staticmethod
    def _make_dedup_key(message_id, subj_norm, from_norm, date_str, size, relpath):
        mid = str(message_id or "").strip().lower()
        if mid:
            return "mid:" + mid[:500]
        if subj_norm or from_norm:
            return f"hdr:{subj_norm[:120]}|{from_norm[:120]}|{str(date_str or '').strip()[:40]}|{size}"
        return "path:" + relpath

    def _backfill_dedup(self, db):
        rows = db.execute(
            "SELECT id, mailbox, relpath, subject_norm, from_norm, date_str, size FROM messages WHERE dedup_key = ''"
        ).fetchall()
        if not rows:
            return
        updates = []
        for row_id, box, relpath, subj_norm, from_norm, date_str, size in rows:
            msg_path = CONFIG.mail_root / box / relpath
            mid = ""
            if msg_path.is_file():
                try:
                    hdr_bytes = bytearray()
                    with msg_path.open("rb") as stream:
                        for line in stream:
                            hdr_bytes.extend(line)
                            if line in {b"\n", b"\r\n"} or len(hdr_bytes) >= MAX_BODY:
                                break
                    parsed = email.parser.BytesHeaderParser(policy=email.policy.default).parsebytes(hdr_bytes)
                    mid = str(parsed.get("message-id") or "").strip()
                except OSError:
                    mid = ""
            dkey = self._make_dedup_key(mid, subj_norm, from_norm, date_str, size, relpath)
            updates.append((mid, dkey, row_id))
        if updates:
            with db:
                db.executemany("UPDATE messages SET message_id=?, dedup_key=? WHERE id=?", updates)

    @staticmethod
    def _extract_message(path):
        headers = {"subject": "", "from": "", "to": "", "cc": "", "date": "", "message_id": ""}
        has_attachments = 0
        body_chunks = []
        body_len = 0

        class _Collector:
            def __init__(self, part_headers):
                self.pending = b""
                self.transfer = str(part_headers.get("Content-Transfer-Encoding", "")).strip().lower()
                try:
                    charset = part_headers.get_content_charset() or "utf-8"
                    b"a".decode(charset, errors="replace")
                    decoder = codecs.getincrementaldecoder(charset)
                except (LookupError, TypeError):
                    decoder = codecs.getincrementaldecoder("utf-8")
                self.decoder = decoder(errors="replace")
                self.html = _SearchHTMLText(self.emit) if part_headers.get_content_type() == "text/html" else None

            def emit(self, chunk):
                nonlocal body_len
                if body_len >= MailSearchIndex.BODY_LIMIT:
                    return
                norm = _normalize_search_text(chunk)
                if norm:
                    take = norm[:MailSearchIndex.BODY_LIMIT - body_len]
                    body_chunks.append(take)
                    body_len += len(take)

            def feed(self, raw=b"", final=False):
                if body_len >= MailSearchIndex.BODY_LIMIT:
                    return
                if self.transfer == "base64":
                    data = self.pending + re.sub(rb"[^A-Za-z0-9+/=]", b"", raw)
                    length = len(data) if final else len(data) // 4 * 4
                    encoded, self.pending = data[:length], data[length:]
                    if final:
                        encoded += b"=" * (-len(encoded) % 4)
                    try:
                        decoded = base64.b64decode(encoded) if encoded else b""
                    except (ValueError, base64.binascii.Error):
                        decoded = b""
                elif self.transfer == "quoted-printable":
                    data = self.pending + raw
                    incomplete = None if final else re.search(rb"=(?:[0-9A-Fa-f]|\r)?$", data)
                    if incomplete:
                        self.pending = data[incomplete.start():]
                        data = data[:incomplete.start()]
                    else:
                        self.pending = b""
                    decoded = quopri.decodestring(data)
                else:
                    decoded = raw
                text = self.decoder.decode(decoded, final=final)
                if self.html:
                    self.html.feed(text)
                    if final:
                        self.html.close()
                else:
                    self.emit(text)

        with path.open("rb") as stream:
            boundaries = []

            def begin(part_headers, is_root=False):
                nonlocal has_attachments
                if is_root:
                    for key in ("subject", "from", "to", "cc", "date"):
                        headers[key] = decode_value(part_headers.get(key))
                    headers["message_id"] = str(part_headers.get("message-id") or "").strip()
                if part_headers.get_content_disposition() == "attachment" or part_headers.get_filename():
                    has_attachments = 1
                    return None
                if part_headers.get_content_maintype() == "multipart":
                    boundary = part_headers.get_boundary()
                    if boundary:
                        boundaries.append(boundary.encode("utf-8", "replace"))
                    return None
                if part_headers.get_content_type() in {"text/plain", "text/html"}:
                    return _Collector(part_headers)
                return None

            part = begin(_search_part_headers(stream), is_root=True)
            line_start = True
            while True:
                raw = stream.readline(64 * 1024)
                if not raw:
                    if part:
                        part.feed(final=True)
                    break
                boundary_match = None
                if line_start and raw.startswith(b"--"):
                    marker = raw.rstrip(b"\r\n").rstrip(b" \t")
                    for index in range(len(boundaries) - 1, -1, -1):
                        boundary = b"--" + boundaries[index]
                        if marker in {boundary, boundary + b"--"}:
                            boundary_match = (index, marker == boundary + b"--")
                            break
                line_start = raw.endswith(b"\n")
                if boundary_match:
                    if part:
                        part.feed(final=True)
                    index, closing = boundary_match
                    del boundaries[index if closing else index + 1:]
                    part = None if closing else begin(_search_part_headers(stream))
                    line_start = True
                elif part and body_len < MailSearchIndex.BODY_LIMIT:
                    part.feed(raw)
        body_norm = re.sub(r"\s+", " ", "".join(body_chunks)).strip()
        return headers, has_attachments, body_norm

    def start_background_sync(self):
        if self._bg_started:
            return
        self._bg_started = True
        def _loop():
            while not CAMPAIGN_STOP.is_set():
                try:
                    self._sync_now(force=False)
                except Exception:
                    logging.exception("Background MAIL_INDEX sync error")
                self._sync_event.wait(8.0)
                self._sync_event.clear()
        threading.Thread(target=_loop, daemon=True, name="mail-index-bg-sync").start()

    def trigger_sync(self, reset_dir_cache=False):
        if reset_dir_cache:
            self._dir_mtimes.clear()
        self._last_sync = 0.0
        self._sync_event.set()
        if not self._bg_started:
            self.start_background_sync()

    def sync(self, force=False):
        """Non-blocking by default so HTTP queries never stall on filesystem scans or write locks."""
        if force:
            self._dir_mtimes.clear()
            self._sync_now(force=True)
            return
        if not self._schema_ready:
            with self._lock:
                if not self._schema_ready:
                    db = self._connect()
                    db.close()
        now = time.monotonic()
        if self._last_sync == 0.0 and not self._syncing:
            # Cold start: trigger background sync immediately; only block if DB has zero rows
            db = self._connect()
            try:
                has_any = db.execute("SELECT 1 FROM messages LIMIT 1").fetchone() is not None
            finally:
                db.close()
            if not has_any:
                self._sync_now(force=True)
                return
            self.trigger_sync()
            return
        if (now - self._last_sync) >= self._throttle:
            self._sync_event.set()
            if not self._bg_started:
                self.start_background_sync()

    def _sync_now(self, force=False):
        now = time.monotonic()
        if not force and self._schema_ready and (now - self._last_sync) < self._throttle:
            return
        if not self._lock.acquire(blocking=force):
            return
        self._syncing = True
        try:
            now = time.monotonic()
            if not force and self._schema_ready and (now - self._last_sync) < self._throttle:
                return
            db = self._connect()
            try:
                existing = {}
                by_inode = {}
                by_dir = {}
                for row in db.execute(
                    "SELECT id, mailbox, relpath, dev, ino, mtime_ns, ctime_ns, size FROM messages"
                ):
                    row_id, box, relpath, dev, ino, mtime_ns, ctime_ns, size = row
                    existing[(box, relpath)] = (row_id, dev, ino, mtime_ns, ctime_ns, size)
                    by_inode[(box, dev, ino, size)] = row_id
                    parent_rel = relpath.rsplit("/", 1)[0] if "/" in relpath else ""
                    by_dir.setdefault((box, parent_rel), []).append(row_id)

                seen_ids = set()
                updates = []
                upserts = []
                new_dir_mtimes = {}
                allowed = global_mailboxes()
                for box in allowed:
                    root = CONFIG.mail_root / box
                    if root.is_symlink() or not root.is_dir():
                        continue
                    domain = box.rsplit("@", 1)[-1].lower()
                    try:
                        resolved_root = root.resolve()
                    except OSError:
                        continue
                    folders = []
                    for directory, children, _ in os.walk(resolved_root, followlinks=False):
                        parent = Path(directory)
                        for name in ("new", "cur"):
                            candidate = parent / name
                            if name not in children or candidate.is_symlink():
                                continue
                            rel_dir = parent.relative_to(resolved_root).as_posix()
                            folder_name = "INBOX" if rel_dir == "." else rel_dir
                            sub_rel = name if rel_dir == "." else f"{rel_dir}/{name}"
                            folders.append((candidate, folder_name, sub_rel))
                        children[:] = [n for n in children if n not in {"new", "cur", "tmp", "virtual"}]
                    for folder_path, folder_name, sub_rel in folders:
                        dir_key = (box, sub_rel)
                        try:
                            dst = folder_path.stat()
                            dir_sig = (dst.st_mtime_ns, dst.st_ctime_ns)
                        except OSError:
                            continue
                        new_dir_mtimes[dir_key] = dir_sig
                        # Fast path: Maildir new/cur directory mtime unchanged since last scan
                        if not force and self._dir_mtimes.get(dir_key) == dir_sig:
                            for rid in by_dir.get(dir_key, ()):
                                seen_ids.add(rid)
                            continue
                        try:
                            with os.scandir(folder_path) as entries:
                                for item in entries:
                                    try:
                                        if item.name.startswith(".") or not item.is_file(follow_symlinks=False):
                                            continue
                                        st = item.stat(follow_symlinks=False)
                                        relpath = f"{sub_rel}/{item.name}"
                                        msg_id = item.name.split(":2,", 1)[0]
                                        unread = 0 if "S" in item.name.partition(":2,")[2] else 1
                                        sig = (st.st_dev, st.st_ino, st.st_mtime_ns, st.st_ctime_ns, st.st_size)
                                        prev = existing.get((box, relpath))
                                        if prev and prev[1:] == sig:
                                            seen_ids.add(prev[0])
                                            continue
                                        inode_hit = by_inode.get((box, st.st_dev, st.st_ino, st.st_size))
                                        if inode_hit and inode_hit not in seen_ids:
                                            updates.append((relpath, msg_id, folder_name, unread, st.st_mtime, st.st_mtime_ns, st.st_ctime_ns, inode_hit))
                                            seen_ids.add(inode_hit)
                                            continue
                                        headers, has_att, body_norm = self._extract_message(Path(item.path))
                                        subj_norm = _normalize_search_text(headers["subject"]).strip()
                                        from_norm = _normalize_search_text(headers["from"]).strip()
                                        to_norm = _normalize_search_text(headers["to"] + " " + headers["cc"]).strip()
                                        all_norm = " ".join(p for p in (box.lower(), subj_norm, from_norm, to_norm, body_norm) if p)
                                        dkey = self._make_dedup_key(headers["message_id"], subj_norm, from_norm, headers["date"], st.st_size, relpath)
                                        upserts.append((
                                            box, domain, relpath, msg_id, folder_name, unread,
                                            st.st_mtime, st.st_size, st.st_dev, st.st_ino, st.st_mtime_ns, st.st_ctime_ns,
                                            headers["subject"], headers["from"], headers["to"], headers["cc"], headers["date"],
                                            headers["message_id"], dkey,
                                            has_att, subj_norm, from_norm, to_norm, body_norm, all_norm,
                                        ))
                                        if prev:
                                            seen_ids.add(prev[0])
                                    except (OSError, ValueError, email.errors.MessageParseError):
                                        continue
                        except OSError:
                            continue

                deletes = [(val[0],) for val in existing.values() if val[0] not in seen_ids]
                if deletes or updates or upserts:
                    with db:
                        if deletes:
                            for i in range(0, len(deletes), 1000):
                                db.executemany("DELETE FROM messages WHERE id = ?", deletes[i:i + 1000])
                        if updates:
                            for i in range(0, len(updates), 500):
                                db.executemany(
                                    "UPDATE messages SET relpath=?, msg_id=?, folder=?, unread=?, mtime=?, mtime_ns=?, ctime_ns=? WHERE id=?",
                                    updates[i:i + 500],
                                )
                        if upserts:
                            for i in range(0, len(upserts), 500):
                                db.executemany(
                                    """
                                    INSERT INTO messages(
                                        mailbox, domain, relpath, msg_id, folder, unread,
                                        mtime, size, dev, ino, mtime_ns, ctime_ns,
                                        subject, from_addr, to_addr, cc_addr, date_str,
                                        message_id, dedup_key,
                                        has_attachments, subject_norm, from_norm, to_norm, body_norm, all_norm
                                    ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                                    ON CONFLICT(mailbox, relpath) DO UPDATE SET
                                        msg_id=excluded.msg_id, folder=excluded.folder, unread=excluded.unread,
                                        mtime=excluded.mtime, size=excluded.size, dev=excluded.dev, ino=excluded.ino,
                                        mtime_ns=excluded.mtime_ns, ctime_ns=excluded.ctime_ns,
                                        subject=excluded.subject, from_addr=excluded.from_addr, to_addr=excluded.to_addr,
                                        cc_addr=excluded.cc_addr, date_str=excluded.date_str,
                                        message_id=excluded.message_id, dedup_key=excluded.dedup_key,
                                        has_attachments=excluded.has_attachments,
                                        subject_norm=excluded.subject_norm, from_norm=excluded.from_norm,
                                        to_norm=excluded.to_norm, body_norm=excluded.body_norm, all_norm=excluded.all_norm
                                    """,
                                    upserts[i:i + 500],
                                )
                self._dir_mtimes = new_dir_mtimes
                self._last_sync = time.monotonic()
            finally:
                db.close()
        finally:
            self._syncing = False
            self._lock.release()

    def delete_ids(self, row_ids, vacuum_if_large=False):
        if not row_ids:
            return 0
        ids_list = [(int(i),) for i in row_ids]
        with self._lock:
            db = self._connect()
            try:
                with db:
                    for i in range(0, len(ids_list), 1000):
                        db.executemany("DELETE FROM messages WHERE id = ?", ids_list[i:i + 1000])
                try:
                    db.execute("PRAGMA wal_checkpoint(TRUNCATE)")
                except sqlite3.Error:
                    pass
                self._dir_mtimes.clear()
                self._last_sync = time.monotonic()
            finally:
                db.close()
        if vacuum_if_large and len(ids_list) >= 500:
            def _bg_vac():
                with self._lock:
                    vdb = self._connect()
                    try:
                        vdb.execute("VACUUM")
                        vdb.execute("PRAGMA wal_checkpoint(TRUNCATE)")
                    except sqlite3.Error:
                        logging.exception("MAIL_INDEX background VACUUM failed")
                    finally:
                        vdb.close()
            threading.Thread(target=_bg_vac, daemon=True, name="mail-index-vacuum").start()
        return len(ids_list)

    def delete_messages(self, keys):
        if not keys:
            return
        with self._lock:
            db = self._connect()
            try:
                with db:
                    for mailbox, msg_id, folder in keys:
                        db.execute("DELETE FROM messages WHERE mailbox=? AND msg_id=? AND folder=?", (mailbox, msg_id, folder))
                self._dir_mtimes.clear()
                self._last_sync = 0.0
            finally:
                db.close()

    def delete_mailboxes(self, mailboxes_list):
        if not mailboxes_list:
            return
        with self._lock:
            db = self._connect()
            try:
                with db:
                    placeholders = ",".join("?" for _ in mailboxes_list)
                    db.execute(f"DELETE FROM messages WHERE mailbox IN ({placeholders})", list(mailboxes_list))
                self._dir_mtimes.clear()
                self._last_sync = 0.0
            finally:
                db.close()

    def search(self, mailboxes_list, scope="all", folder="", query="", offset=0, limit=50,
               search_field="all", date_from="", date_to="", has_attachments="", new_only=False, dedup=True):
        self.sync()
        if not mailboxes_list:
            return {"rows": [], "total": 0, "folders": [], "copies_map": {}}
        clauses = []
        params = []
        placeholders = ",".join("?" for _ in mailboxes_list)
        clauses.append(f"mailbox IN ({placeholders})")
        params.extend(mailboxes_list)
        if new_only:
            clauses.append("(relpath LIKE 'new/%' OR relpath LIKE '%/new/%')")
        if scope == "unread":
            clauses.append("unread = 1")
        if folder and folder != "ALL":
            clauses.append("folder = ?")
            params.append(folder)
        if has_attachments in {"0", "1"}:
            clauses.append("has_attachments = ?")
            params.append(int(has_attachments))
        if date_from:
            try:
                ts_from = datetime.datetime.strptime(date_from, "%Y-%m-%d").timestamp()
                clauses.append("mtime >= ?")
                params.append(ts_from)
            except ValueError as exc:
                raise ValueError("开始日期格式无效，请使用 YYYY-MM-DD") from exc
        if date_to:
            try:
                ts_to = (datetime.datetime.strptime(date_to, "%Y-%m-%d") + datetime.timedelta(days=1)).timestamp()
                clauses.append("mtime < ?")
                params.append(ts_to)
            except ValueError as exc:
                raise ValueError("结束日期格式无效，请使用 YYYY-MM-DD") from exc
        if query:
            col_map = {
                "all": "all_norm",
                "subject": "subject_norm",
                "body": "body_norm",
                "from": "from_norm",
                "to": "to_norm",
            }
            col = col_map.get(search_field, "all_norm")
            if self._has_trigram and len(query) >= 3:
                fts_q = '"' + query.replace('"', '""') + '"'
                fts_col = {
                    "subject": "subject_norm",
                    "body": "body_norm",
                    "from": "from_norm",
                    "to": "to_norm",
                }.get(search_field)
                match_expr = f"{fts_col} : {fts_q}" if fts_col else fts_q
                clauses.append("id IN (SELECT rowid FROM messages_fts WHERE messages_fts MATCH ?)")
                params.append(match_expr)
            else:
                clauses.append(f"INSTR({col}, ?) > 0")
                params.append(query)

        where_sql = " WHERE " + " AND ".join(clauses)
        box_where = f"mailbox IN ({placeholders})"
        db = self._connect()
        try:
            folders = [r[0] for r in db.execute(
                f"SELECT DISTINCT folder FROM messages WHERE {box_where} ORDER BY folder",
                list(mailboxes_list),
            ).fetchall()]
            copies_map = {}
            if dedup:
                total = db.execute(
                    f"SELECT COUNT(DISTINCT dedup_key) FROM messages{where_sql}",
                    params,
                ).fetchone()[0]
                if total == 0:
                    rows = []
                else:
                    # Single-pass GROUP BY selects only the page's winning row IDs without carrying text columns into sort buffers
                    grouped = db.execute(
                        f"SELECT "
                        f"CAST(SUBSTR(MIN(printf('%d:%d:%016.3f:%012d', "
                        f"CASE WHEN folder = 'INBOX' THEN 0 "
                        f"WHEN folder IN ('.Sent', 'Sent', '已发送') THEN 2 "
                        f"WHEN folder IN ('.Drafts', 'Drafts', '草稿箱') THEN 3 "
                        f"WHEN folder IN ('.Junk', '.Spam', '.Quarantine', 'Junk', 'Spam', 'Quarantine') THEN 4 "
                        f"WHEN folder IN ('.Trash', 'Trash', '已删除') THEN 5 "
                        f"ELSE 1 END, "
                        f"1 - unread, 9999999999.0 - mtime, id)), -12) AS INTEGER) AS best_id, "
                        f"COUNT(*) AS dup_count, MAX(mtime) AS max_mtime "
                        f"FROM messages{where_sql} "
                        f"GROUP BY dedup_key "
                        f"ORDER BY max_mtime DESC, best_id DESC LIMIT ? OFFSET ?",
                        params + [limit, offset],
                    ).fetchall()
                    if not grouped:
                        rows = []
                    else:
                        best_ids = [r[0] for r in grouped]
                        dup_by_id = {r[0]: r[1] for r in grouped}
                        order_idx = {rid: idx for idx, rid in enumerate(best_ids)}
                        id_ph = ",".join("?" for _ in best_ids)
                        fetched = db.execute(
                            f"SELECT id, mailbox, msg_id, relpath, folder, unread, mtime, size, "
                            f"subject, from_addr, to_addr, cc_addr, date_str, has_attachments, dedup_key "
                            f"FROM messages WHERE id IN ({id_ph})",
                            best_ids,
                        ).fetchall()
                        fetched.sort(key=lambda r: order_idx.get(r[0], 999999))
                        rows = [(*r[1:], dup_by_id.get(r[0], 1)) for r in fetched]
                        dup_keys = [r[13] for r in rows if r[14] > 1]
                        if dup_keys:
                            d_ph = ",".join("?" for _ in dup_keys)
                            copy_rows = db.execute(
                                f"SELECT dedup_key, mailbox, msg_id, folder, relpath, unread "
                                f"FROM messages{where_sql} AND dedup_key IN ({d_ph}) "
                                f"ORDER BY mtime DESC, mailbox ASC, relpath ASC",
                                params + dup_keys,
                            ).fetchall()
                            for dk, box, mid, fld, rel, unr in copy_rows:
                                copies_map.setdefault(dk, []).append({
                                    "mailbox": box, "id": mid, "folder": fld, "path": rel, "unread": bool(unr),
                                })
            else:
                total = db.execute(f"SELECT COUNT(*) FROM messages{where_sql}", params).fetchone()[0]
                raw_rows = db.execute(
                    f"SELECT mailbox, msg_id, relpath, folder, unread, mtime, size, "
                    f"subject, from_addr, to_addr, cc_addr, date_str, has_attachments, dedup_key "
                    f"FROM messages{where_sql} ORDER BY mtime DESC, mailbox DESC, relpath DESC LIMIT ? OFFSET ?",
                    params + [limit, offset],
                ).fetchall()
                rows = [(*r, 1) for r in raw_rows]
        finally:
            db.close()
        return {"rows": rows, "total": total, "folders": folders, "copies_map": copies_map}


MAIL_INDEX = MailSearchIndex()


def list_messages(mailbox, scope="new", folder="", query="", offset=0, limit=50, search_field="all", dedup=True):
    safe_mailbox(mailbox)
    new_only = scope != "all"
    query = _normalize_search_text(query).strip()
    if search_field not in {"all", "subject", "body", "from", "to"}:
        search_field = "all"
    res = MAIL_INDEX.search(
        [mailbox],
        scope="all",
        folder=folder,
        query=query,
        offset=offset,
        limit=limit,
        search_field=search_field,
        new_only=new_only,
        dedup=bool(dedup),
    )
    copies_map = res.get("copies_map", {})
    result = [
        {
            "id": r[1],
            "path": r[2],
            "folder": r[3],
            "subject": r[7],
            "from": r[8],
            "to": r[9],
            "date": r[11],
            "size": r[6],
            "has_attachments": bool(r[12]),
            "dup_count": r[14],
            "copies": copies_map.get(r[13], [{"mailbox": mailbox, "id": r[1], "folder": r[3], "path": r[2], "unread": bool(r[4])}]),
        }
        for r in res["rows"]
    ]
    return {"messages": result, "total": res["total"], "folders": res["folders"], "dedup": bool(dedup)}


def global_mailboxes():
    """Include retained mail for disabled accounts as well as active accounts."""
    values = set()
    if CONFIG.db_path.exists():
        with sqlite3.connect(CONFIG.db_path) as db:
            values.update(row[0] for row in db.execute('SELECT email FROM user') if row[0])
    if CONFIG.mail_root.exists():
        values.update(p.name for p in CONFIG.mail_root.iterdir()
                      if p.is_dir() and not p.is_symlink() and EMAIL_RE.fullmatch(p.name))
    return sorted(values)


def global_mailbox_root(mailbox, allowed=None):
    allowed = global_mailboxes() if allowed is None else allowed
    if mailbox not in allowed or '/' in mailbox or '\\' in mailbox:
        raise ValueError('邮箱不存在')
    base = CONFIG.mail_root.resolve()
    root = CONFIG.mail_root / mailbox
    if root.is_symlink() or base not in root.resolve().parents:
        raise ValueError('邮箱路径无效')
    return root.resolve()


def global_filters(mailbox='', domain='', prefix=''):
    mailbox = str(mailbox or '').strip().lower()
    domain = normalize_domain(domain) if domain else ''
    prefix = str(prefix or '').strip().lower()
    if prefix and not domain:
        raise ValueError('指定邮箱前缀时，请同时选择域名')
    if prefix:
        if any(c in prefix for c in '@/\\') or any(ord(c) < 33 for c in prefix):
            raise ValueError('邮箱前缀无效')
        exact = prefix + '@' + domain
        if mailbox and mailbox != exact:
            raise ValueError('完整邮箱与前缀、域名不一致')
        mailbox = exact
    if mailbox and (not EMAIL_RE.fullmatch(mailbox) or '/' in mailbox or '\\' in mailbox):
        raise ValueError('邮箱地址无效')
    if mailbox and domain and mailbox.rsplit('@', 1)[1] != domain:
        raise ValueError('邮箱不属于指定域名')
    allowed = global_mailboxes()
    selected = [box for box in allowed if (not mailbox or box.lower() == mailbox)
                and (not domain or box.rsplit('@', 1)[-1].lower() == domain)]
    return allowed, selected


class _SearchHTMLText(HTMLParser):
    """Emit visible text without executing HTML or indexing scripts/attachments."""

    DROP_TAGS = {'script', 'style', 'head', 'template', 'noscript', 'iframe', 'object'}
    VOID_TAGS = EmailHTMLSanitizer.VOID_TAGS
    BREAK_TAGS = PlainTextExtractor.BREAK_TAGS | {'hr', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6'}

    def __init__(self, emit):
        super().__init__(convert_charrefs=True)
        self.emit = emit
        self.hidden = []

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        values = dict(attrs)
        hidden = tag in self.DROP_TAGS or 'hidden' in values
        if self.hidden or hidden:
            if tag not in self.VOID_TAGS:
                self.hidden.append(tag)
        elif tag in self.BREAK_TAGS:
            self.emit(' ')

    def handle_startendtag(self, tag, attrs):
        if not self.hidden and tag.lower() in self.BREAK_TAGS:
            self.emit(' ')

    def handle_endtag(self, tag):
        tag = tag.lower()
        if self.hidden:
            if tag in self.hidden:
                index = len(self.hidden) - 1 - self.hidden[::-1].index(tag)
                del self.hidden[index:]
        elif tag in self.BREAK_TAGS:
            self.emit(' ')

    def handle_data(self, data):
        if not self.hidden:
            self.emit(data)


def _normalize_search_text(value):
    return re.sub(r'\s+', ' ', str(value or '').casefold())


class _StreamingBodySearch:
    """Decode one MIME text leaf in bounded chunks, retaining only query overlap."""

    def __init__(self, headers, query):
        self.query = query
        self.tail = ''
        self.was_space = False
        self.found = False
        self.pending = b''
        self.transfer = str(headers.get('Content-Transfer-Encoding', '')).strip().lower()
        try:
            charset = headers.get_content_charset() or 'utf-8'
            b'a'.decode(charset, errors='replace')  # Reject binary transform codecs in untrusted MIME headers.
            decoder = codecs.getincrementaldecoder(charset)
        except (LookupError, TypeError):
            decoder = codecs.getincrementaldecoder('utf-8')
        self.decoder = decoder(errors='replace')
        self.html = _SearchHTMLText(self.emit) if headers.get_content_type() == 'text/html' else None

    def emit(self, text):
        normalized = _normalize_search_text(text)
        if self.was_space and normalized.startswith(' '):
            normalized = normalized[1:]
        if not normalized:
            return
        self.was_space = normalized.endswith(' ')
        joined = self.tail + normalized
        self.found = self.found or self.query in joined
        overlap = len(self.query) - 1
        self.tail = joined[-overlap:] if overlap else ''

    def feed(self, raw=b'', final=False):
        if self.transfer == 'base64':
            data = self.pending + re.sub(rb'[^A-Za-z0-9+/=]', b'', raw)
            length = len(data) if final else len(data) // 4 * 4
            encoded, self.pending = data[:length], data[length:]
            if final:
                encoded += b'=' * (-len(encoded) % 4)
            try:
                decoded = base64.b64decode(encoded) if encoded else b''
            except (ValueError, base64.binascii.Error):
                decoded = b''
        elif self.transfer == 'quoted-printable':
            data = self.pending + raw
            incomplete = None if final else re.search(rb'=(?:[0-9A-Fa-f]|\r)?$', data)
            if incomplete:
                self.pending = data[incomplete.start():]
                data = data[:incomplete.start()]
            else:
                self.pending = b''
            decoded = quopri.decodestring(data)
        else:
            decoded = raw
        text = self.decoder.decode(decoded, final=final)
        if self.html:
            self.html.feed(text)
            if final:
                self.html.close()
        else:
            self.emit(text)


def _search_part_headers(stream):
    headers = bytearray()
    while True:
        raw = stream.readline(64 * 1024)
        headers.extend(raw)
        if not raw or raw in {b'\n', b'\r\n'}:
            break
        if len(headers) > MAX_BODY:
            raise ValueError('邮件 MIME 头过大')
    return email.parser.BytesHeaderParser(policy=email.policy.default).parsebytes(headers)


@lru_cache(maxsize=512)
def _message_body_matches(path, file_id, query):
    # Cache booleans, not email bodies. A new stat signature invalidates a result.
    # Only one cold body scan runs at a time on the shared production host.
    with BODY_SEARCH_SLOTS, path.open('rb') as stream:
        boundaries = []

        def begin(headers):
            # A multipart or forwarded-message attachment must not expose children.
            if headers.get_content_disposition() == 'attachment' or headers.get_filename():
                return None
            if headers.get_content_maintype() == 'multipart':
                boundary = headers.get_boundary()
                if boundary:
                    boundaries.append(boundary.encode('utf-8', 'replace'))
                return None
            if headers.get_content_type() in {'text/plain', 'text/html'}:
                return _StreamingBodySearch(headers, query)
            return None

        part = begin(_search_part_headers(stream))
        line_start = True
        while True:
            raw = stream.readline(64 * 1024)
            if not raw:
                if part:
                    part.feed(final=True)
                return bool(part and part.found)
            boundary_match = None
            if line_start and raw.startswith(b'--'):
                marker = raw.rstrip(b'\r\n').rstrip(b' \t')
                for index in range(len(boundaries) - 1, -1, -1):
                    boundary = b'--' + boundaries[index]
                    if marker in {boundary, boundary + b'--'}:
                        boundary_match = (index, marker == boundary + b'--')
                        break
            line_start = raw.endswith(b'\n')
            if boundary_match:
                if part:
                    part.feed(final=True)
                    if part.found:
                        return True
                index, closing = boundary_match
                del boundaries[index if closing else index + 1:]
                part = None if closing else begin(_search_part_headers(stream))
                line_start = True
            elif part:
                part.feed(raw)
                if part.found:
                    return True


def list_global_messages(mailbox='', domain='', prefix='', scope='all', folder='', query='', offset=0, limit=50, search_field='all', date_from='', date_to='', has_attachments='', dedup=True):
    t0 = time.monotonic()
    if scope not in {'all', 'unread'}:
        raise ValueError('邮件范围无效')
    search_field = str(search_field or 'all').strip().lower()
    if search_field not in {'all', 'subject', 'body', 'from', 'to'}:
        raise ValueError('关键词查询范围无效')
    has_attachments = str(has_attachments or '').strip()
    if has_attachments not in {'', '0', '1'}:
        raise ValueError('附件筛选参数无效')
    _, selected = global_filters(mailbox, domain, prefix)
    query = _normalize_search_text(query).strip()
    if len(query) > 1000:
        raise ValueError('查询关键词不能超过 1000 个字符')
    res = MAIL_INDEX.search(
        selected, scope=scope, folder=folder, query=query,
        offset=offset, limit=limit, search_field=search_field,
        date_from=str(date_from or '').strip(), date_to=str(date_to or '').strip(),
        has_attachments=has_attachments, dedup=bool(dedup),
    )
    copies_map = res.get('copies_map', {})
    results = [
        {
            'mailbox': r[0],
            'id': r[1],
            'path': r[2],
            'folder': r[3],
            'unread': bool(r[4]),
            'received_at': r[5],
            'size': r[6],
            'subject': r[7],
            'from': r[8],
            'to': r[9],
            'cc': r[10],
            'date': r[11],
            'has_attachments': bool(r[12]),
            'dup_count': r[14],
            'copies': copies_map.get(r[13], [{'mailbox': r[0], 'id': r[1], 'folder': r[3], 'path': r[2], 'unread': bool(r[4])}]),
        }
        for r in res['rows']
    ]
    elapsed_ms = round((time.monotonic() - t0) * 1000, 1)
    return {'messages': results, 'total': res['total'], 'folders': res['folders'],
            'mailboxes': len(selected), 'offset': offset, 'limit': limit,
            'search_field': search_field, 'dedup': bool(dedup), 'elapsed_ms': elapsed_ms}


def global_message_path(mailbox, message_id, folder):
    root = global_mailbox_root(mailbox)
    message_id = str(message_id or '')
    folder = str(folder or '')
    if not message_id or message_id in {'.', '..'} or any(c in message_id for c in '/\\:') or any(ord(c) < 32 for c in message_id):
        raise ValueError('邮件标识无效')
    if not folder or folder == 'ALL' or '\\' in folder or any(ord(c) < 32 for c in folder):
        raise ValueError('邮件文件夹无效')
    parent = root if folder == 'INBOX' else (root / folder)
    resolved = parent.resolve()
    if (resolved != root and root not in resolved.parents) or parent.is_symlink():
        raise ValueError('邮件文件夹无效')
    for name in ('new', 'cur'):
        directory = parent / name
        if directory.is_symlink() or not directory.is_dir():
            continue
        with os.scandir(directory) as entries:
            for entry in entries:
                if entry.name.split(':2,', 1)[0] == message_id and entry.is_file(follow_symlinks=False):
                    return Path(entry.path)
    raise ValueError('邮件已删除或已移到其他文件夹，请刷新列表')


def _doveadm(*arguments, timeout=60):
    try:
        result = subprocess.run(['docker', 'exec', 'mailu-imap-1', 'doveadm', *arguments],
                                capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        raise ValueError('邮件服务操作超时，请刷新确认结果后重试')
    if result.returncode:
        logging.error('Dovecot operation failed: %s', result.stderr[:1000])
        raise ValueError('邮件服务操作失败，请稍后重试')
    return result.stdout


def _compress_uid_ranges(uids):
    """Compress integer UIDs into compact IMAP/doveadm sequence ranges (e.g. '1:50,53,55:200')."""
    nums = sorted({int(u) for u in uids if str(u).isdigit()})
    if not nums:
        return ""
    ranges = []
    start = prev = nums[0]
    for n in nums[1:]:
        if n == prev + 1:
            prev = n
        else:
            ranges.append(f"{start}:{prev}" if prev > start else str(start))
            start = prev = n
    ranges.append(f"{start}:{prev}" if prev > start else str(start))
    return ",".join(ranges)


def delete_global_messages(payload):
    items = payload.get('messages')
    if not isinstance(items, list) or not 1 <= len(items) <= 500:
        raise ValueError('每次请选择 1 到 500 封邮件')
    groups = {}
    seen = set()
    # Validate the entire selection before mutating any mailbox.
    for item in items:
        if not isinstance(item, dict):
            raise ValueError('邮件参数无效')
        key = (str(item.get('mailbox', '')), str(item.get('id', '')), str(item.get('folder', '')))
        if key in seen:
            continue
        global_message_path(*key)
        seen.add(key)
        groups.setdefault((key[0], key[2]), []).append(key)
    # Group verified (guid, uid) plans by (mailbox, guid) for fast batched doveadm expunge
    batched_plans = {}
    for (mailbox, folder), keys in groups.items():
        dove_folder = folder[1:] if folder.startswith('.') else folder
        output = _doveadm('fetch', '-u', mailbox, 'uid mailbox-guid storageid mailbox', 'mailbox', dove_folder)
        by_storage = {}
        for block in output.split('\f'):
            record = dict(line.split(': ', 1) for line in block.strip().splitlines() if ': ' in line)
            if record and record.get('mailbox') == dove_folder and record.get('storageid'):
                by_storage.setdefault(record['storageid'], []).append(record)
        for key in keys:
            matches = by_storage.get(key[1], [])
            if len(matches) != 1:
                raise ValueError('邮件位置已变化，请刷新列表后重新选择')
            match = matches[0]
            uid, guid = match.get('uid', ''), match.get('mailbox-guid', '')
            if not uid.isdigit() or not re.fullmatch('[a-fA-F0-9]{32}', guid):
                raise ValueError('邮件索引无效')
            batched_plans.setdefault((mailbox, guid), []).append((key, int(uid)))
    deleted, errors = [], []
    with WRITE_LOCK:
        for (mailbox, guid), entries in batched_plans.items():
            uid_spec = _compress_uid_ranges([u for _, u in entries])
            try:
                _doveadm('expunge', '-u', mailbox, 'mailbox-guid', guid, 'uid', uid_spec)
                for key, uid in entries:
                    deleted.append({'mailbox': key[0], 'id': key[1], 'folder': key[2]})
                logging.warning('Global admin batch-expunged %d messages: mailbox=%r guid=%s', len(entries), mailbox, guid)
            except (ValueError, OSError):
                # Fallback per-message only if batch call fails
                for key, uid in entries:
                    try:
                        _doveadm('expunge', '-u', mailbox, 'mailbox-guid', guid, 'uid', str(uid))
                        deleted.append({'mailbox': key[0], 'id': key[1], 'folder': key[2]})
                    except (ValueError, OSError) as exc:
                        errors.append({'mailbox': key[0], 'id': key[1], 'error': str(exc)})
    _message_headers.cache_clear()
    if deleted:
        MAIL_INDEX.delete_messages([(d['mailbox'], d['id'], d['folder']) for d in deleted])
        with _SM_LOCK:
            _SM_STATE['updated_at'] = None
    return {'deleted': deleted, 'errors': errors}


# --- System Bounce / Delayed Mail One-Click Precision Cleanup ---
_BOUNCE_CLEANUP_LOCK = threading.Lock()
_BOUNCE_HUMAN_REPLY_RE = re.compile(r"^\s*(?:re|fw|fwd|回复|回覆|转发|轉發)\s*[:：]", re.I)
_BOUNCE_DAEMON_FROM_RE = re.compile(r"(?:mailer-daemon|mail\s+delivery\s+(?:system|subsystem)|maildelivery)", re.I)
_BOUNCE_POSTMASTER_FROM_RE = re.compile(r"(?:^|[\s<\"'])postmaster@", re.I)
_BOUNCE_DELAYED_SUBJ_RE = re.compile(
    r"(?:delayed\s+mail|still\s+being\s+retried|postmaster\s+warning\s*:\s*delayed|"
    r"delivery\s+status\s+notification\s*\(\s*delay|warning\s*:\s*could\s+not\s+send\s+message|"
    r"mail\s+delivery\s+delay|邮件延迟|延迟发送)",
    re.I,
)
_BOUNCE_HARD_SUBJ_RE = re.compile(
    r"(?:undelivered\s+mail\s+returned\s+to\s+sender|delivery\s+status\s+notification\s*\(\s*fail|"
    r"undeliverable\s*[:：\s]|returned\s+mail\s*[:：\s]|failure\s+notice|"
    r"mail\s+delivery\s+fail|delivery\s+failure|message\s+not\s+delivered|"
    r"non-?delivery\s+report|来自.+的退信|系统退信|退信通知|邮件退回|投递失败|无法投递|未送达)",
    re.I,
)


def classify_system_bounce(from_addr, subject, include_delayed=True):
    """Classify system bounce/delay DSN emails with strict false-positive guards.
    Never matches human Re:/Fwd: replies or regular postmaster announcements."""
    frm = str(from_addr or "").strip()
    subj = str(subject or "").strip()
    if _BOUNCE_HUMAN_REPLY_RE.match(subj):
        return ""
    is_delayed = bool(_BOUNCE_DELAYED_SUBJ_RE.search(subj))
    is_hard_subj = bool(_BOUNCE_HARD_SUBJ_RE.search(subj))
    is_daemon = bool(_BOUNCE_DAEMON_FROM_RE.search(frm))
    is_pm = bool(_BOUNCE_POSTMASTER_FROM_RE.search(frm))

    kind = ""
    if is_daemon:
        kind = "delayed" if is_delayed else "bounce"
    elif is_pm:
        if is_delayed:
            kind = "delayed"
        elif is_hard_subj:
            kind = "bounce"
    elif not frm or any(k in frm.lower() for k in ("<>", "bounce", "noreply", "no-reply", "auto-submitted", "daemon")):
        if is_delayed:
            kind = "delayed"
        elif is_hard_subj:
            kind = "bounce"

    if kind == "delayed" and not include_delayed:
        return ""
    return kind


def _query_system_bounce_rows(domain="", mailbox="", folder="", include_delayed=True):
    _, selected = global_filters(mailbox, domain, "")
    if not selected:
        return []
    MAIL_INDEX.sync()
    placeholders = ",".join("?" for _ in selected)
    clauses = [f"mailbox IN ({placeholders})"]
    params = list(selected)
    if folder and folder != "ALL":
        clauses.append("folder = ?")
        params.append(folder)
    # Coarse SQL pre-filter keeps candidate scan very fast while Python performs strict verification
    clauses.append(
        "("
        "from_norm LIKE '%mailer-daemon%' OR from_norm LIKE '%mail delivery%' OR "
        "from_norm LIKE '%postmaster@%' OR from_norm LIKE '%maildelivery%' OR "
        "from_norm = '' OR subject_norm LIKE '%undelivered%' OR "
        "subject_norm LIKE '%delivery status notification%' OR subject_norm LIKE '%退信%' OR "
        "subject_norm LIKE '%delayed mail%' OR subject_norm LIKE '%failure notice%' OR "
        "subject_norm LIKE '%returned mail%'"
        ")"
    )
    where_sql = " WHERE " + " AND ".join(clauses)
    db = MAIL_INDEX._connect()
    try:
        candidates = db.execute(
            f"SELECT id, mailbox, relpath, msg_id, folder, size, from_addr, subject "
            f"FROM messages{where_sql}",
            params,
        ).fetchall()
    finally:
        db.close()

    matched = []
    for row in candidates:
        kind = classify_system_bounce(row[6], row[7], include_delayed=include_delayed)
        if kind:
            matched.append((*row, kind))
    return matched


def preview_system_bounces(domain="", mailbox="", folder="", include_delayed=True):
    t0 = time.monotonic()
    domain = normalize_domain(domain) if domain else ""
    mailbox = str(mailbox or "").strip().lower()
    folder = str(folder or "").strip()
    if folder == "ALL":
        folder = ""
    rows = _query_system_bounce_rows(domain=domain, mailbox=mailbox, folder=folder, include_delayed=bool(include_delayed))

    hard_count = 0
    delayed_count = 0
    total_bytes = 0
    by_box = {}
    by_sample = {}
    for row_id, box, relpath, msg_id, fld, sz, frm, subj, kind in rows:
        sz_i = int(sz or 0)
        total_bytes += sz_i
        if kind == "delayed":
            delayed_count += 1
        else:
            hard_count += 1
        binfo = by_box.setdefault(box, {"mailbox": box, "count": 0, "bytes": 0, "folders": {}})
        binfo["count"] += 1
        binfo["bytes"] += sz_i
        binfo["folders"][fld] = binfo["folders"].get(fld, 0) + 1
        skey = (kind, str(frm or "")[:80], str(subj or "(无主题)")[:120])
        by_sample[skey] = by_sample.get(skey, 0) + 1

    mailboxes_out = sorted(by_box.values(), key=lambda x: (-x["count"], x["mailbox"]))
    samples_out = [
        {"kind": k[0], "from": k[1], "subject": k[2], "count": cnt}
        for k, cnt in sorted(by_sample.items(), key=lambda x: -x[1])[:12]
    ]
    return {
        "ok": True,
        "scope": {
            "domain": domain,
            "mailbox": mailbox,
            "folder": folder,
            "include_delayed": bool(include_delayed),
        },
        "total_count": len(rows),
        "hard_bounce_count": hard_count,
        "delayed_count": delayed_count,
        "total_bytes": total_bytes,
        "mailboxes_count": len(mailboxes_out),
        "mailboxes": mailboxes_out[:50],
        "samples": samples_out,
        "elapsed_ms": round((time.monotonic() - t0) * 1000, 1),
    }


def cleanup_system_bounces(payload):
    if not isinstance(payload, dict) or payload.get("confirm") is not True:
        raise ValueError("请明确确认后再执行系统退信一键清理")
    domain = normalize_domain(payload.get("domain")) if payload.get("domain") else ""
    mailbox = str(payload.get("mailbox") or "").strip().lower()
    folder = str(payload.get("folder") or "").strip()
    if folder == "ALL":
        folder = ""
    include_delayed = bool(payload.get("include_delayed", True))
    reclaim_db = bool(payload.get("reclaim_db", True))

    if not _BOUNCE_CLEANUP_LOCK.acquire(blocking=False):
        raise ValueError("当前已有系统退信清理任务正在执行，请稍候")

    t0 = time.monotonic()
    try:
        rows = _query_system_bounce_rows(
            domain=domain, mailbox=mailbox, folder=folder, include_delayed=include_delayed
        )
        if not rows:
            return {
                "ok": True,
                "deleted_count": 0,
                "freed_bytes": 0,
                "mailboxes_cleaned": 0,
                "errors": [],
                "vacuum_scheduled": False,
                "elapsed_ms": round((time.monotonic() - t0) * 1000, 1),
            }

        groups = {}
        for row in rows:
            groups.setdefault((row[1], row[4]), []).append(row)

        deleted_ids = []
        deleted_count = 0
        freed_bytes = 0
        cleaned_boxes = set()
        errors = []
        mail_root_resolved = CONFIG.mail_root.resolve()

        with WRITE_LOCK:
            for (box, fld), items in groups.items():
                dove_folder = fld[1:] if fld.startswith(".") else fld
                by_storage = {}
                try:
                    output = _doveadm(
                        "fetch", "-u", box, "uid mailbox-guid storageid", "mailbox", dove_folder,
                        timeout=120,
                    )
                    for block in output.split("\f"):
                        rec = dict(line.split(": ", 1) for line in block.strip().splitlines() if ": " in line)
                        sid = rec.get("storageid", "")
                        if sid and rec.get("uid", "").isdigit() and re.fullmatch("[a-fA-F0-9]{32}", rec.get("mailbox-guid", "")):
                            by_storage[sid] = (int(rec["uid"]), rec["mailbox-guid"])
                except (ValueError, OSError) as exc:
                    errors.append(f"{box}[{fld}] 读取索引失败：{exc}")

                # Partition into Dovecot-matched UIDs (grouped by guid) vs fallback Maildir files
                by_guid = {}
                unmatched = []
                for row in items:
                    hit = by_storage.get(row[3])
                    if hit:
                        by_guid.setdefault(hit[1], []).append((row, hit[0]))
                    else:
                        unmatched.append(row)

                # Batch-expunge via Dovecot in chunks of 2000 UIDs using compact ranges
                for guid, entries in by_guid.items():
                    for i in range(0, len(entries), 2000):
                        chunk = entries[i:i + 2000]
                        uid_spec = _compress_uid_ranges([u for _, u in chunk])
                        if not uid_spec:
                            continue
                        try:
                            _doveadm("expunge", "-u", box, "mailbox-guid", guid, "uid", uid_spec, timeout=120)
                            for row, _ in chunk:
                                deleted_ids.append(row[0])
                                deleted_count += 1
                                freed_bytes += int(row[5] or 0)
                            cleaned_boxes.add(box)
                        except (ValueError, OSError) as exc:
                            errors.append(f"{box}[{fld}] Dovecot 清理批次失败：{exc}")

                # Safe Maildir fallback for any rows whose storageid wasn't in doveadm output
                if unmatched:
                    box_root = (CONFIG.mail_root / box).resolve()
                    touched_fs = False
                    if mail_root_resolved in box_root.parents and box_root.is_dir():
                        for row in unmatched:
                            fpath = (box_root / row[2]).resolve()
                            if box_root not in fpath.parents or fpath.parent.name not in {"new", "cur"}:
                                continue
                            try:
                                if fpath.is_file() and not fpath.is_symlink():
                                    fpath.unlink()
                                    touched_fs = True
                                deleted_ids.append(row[0])
                                deleted_count += 1
                                freed_bytes += int(row[5] or 0)
                                cleaned_boxes.add(box)
                            except OSError as exc:
                                errors.append(f"{box}/{row[2]}：{exc}")
                    if touched_fs:
                        try:
                            _doveadm("force-resync", "-u", box, dove_folder, timeout=90)
                        except (ValueError, OSError):
                            pass

        _message_headers.cache_clear()
        vacuum_scheduled = False
        if deleted_ids:
            MAIL_INDEX.delete_ids(deleted_ids, vacuum_if_large=reclaim_db)
            vacuum_scheduled = bool(reclaim_db and len(deleted_ids) >= 500)
            with _SM_LOCK:
                _SM_STATE["updated_at"] = None
            logging.warning(
                "Global admin cleaned %d system bounce/delayed emails (%.2f MB) across %d mailboxes",
                deleted_count, freed_bytes / 1048576.0, len(cleaned_boxes),
            )

        return {
            "ok": True,
            "deleted_count": deleted_count,
            "freed_bytes": freed_bytes,
            "mailboxes_cleaned": len(cleaned_boxes),
            "errors": errors[:20],
            "vacuum_scheduled": vacuum_scheduled,
            "elapsed_ms": round((time.monotonic() - t0) * 1000, 1),
        }
    finally:
        _BOUNCE_CLEANUP_LOCK.release()





class SentMailIndex:
    """Unified index for archived outgoing .eml files, .Sent Maildir, and Postfix delivery logs."""

    LOG_TS_RE = re.compile(r"^(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z?)\s+")
    CLEANUP_MID_RE = re.compile(r"postfix(?:-(?:reinject|fallback))?/(?:cleanup|outclean)\[\d+\]: ([A-F0-9]+): message-id=<([^>]*)>")
    QMGR_FROM_RE = re.compile(r"postfix/qmgr\[\d+\]: ([A-F0-9]+): from=<([^>]*)>, size=(\d+)")
    SMTP_DELIVERY_RE = re.compile(
        r"postfix(?:-(?:polite|turtle|extrelay|guard|archive|fallback))?/(?:smtp|lmtp|polite|turtle|extrelay|guard|archiver|discard|error)\[\d+\]: ([A-F0-9]+): to=<([^>]*)>,(?: orig_to=<[^>]*>,)? relay=([^,]+),.*?dsn=([^,]+), status=(sent|deferred|bounced) \((.*)\)$"
    )

    def __init__(self):
        self._lock = threading.Lock()
        self._log_lock = threading.Lock()
        self._schema_ready = False
        self._has_trigram = None
        self._last_sync = 0.0
        self._last_log_sync = 0.0
        self._last_maildir_sent_mtime = 0.0
        self._log_sync_running = False
        self._sync_event = threading.Event()
        self._bg_started = False

    def _ensure_ready(self):
        if not self._schema_ready:
            with self._lock:
                if not self._schema_ready:
                    db = self._connect()
                    db.close()

    def _connect(self):
        path = CONFIG.sent_index_db_path
        path.parent.mkdir(parents=True, exist_ok=True)
        db = sqlite3.connect(path, timeout=15, check_same_thread=False)
        db.execute("PRAGMA busy_timeout=10000")
        db.execute("PRAGMA journal_mode=WAL")
        db.execute("PRAGMA synchronous=NORMAL")
        db.execute("PRAGMA temp_store=MEMORY")
        db.execute("PRAGMA cache_size=-16384")
        if not self._schema_ready:
            self._init_schema(db)
        return db

    def _init_schema(self, db):
        db.executescript(
            """
            CREATE TABLE IF NOT EXISTS sent_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                dedup_key TEXT NOT NULL UNIQUE,
                message_id TEXT NOT NULL DEFAULT '',
                queue_id TEXT NOT NULL DEFAULT '',
                sender TEXT NOT NULL DEFAULT '',
                sender_domain TEXT NOT NULL DEFAULT '',
                recipients TEXT NOT NULL DEFAULT '',
                cc_addr TEXT NOT NULL DEFAULT '',
                subject TEXT NOT NULL DEFAULT '',
                date_str TEXT NOT NULL DEFAULT '',
                sent_at REAL NOT NULL DEFAULT 0,
                size INTEGER NOT NULL DEFAULT 0,
                has_attachments INTEGER NOT NULL DEFAULT 0,
                source TEXT NOT NULL DEFAULT 'archive',
                eml_path TEXT NOT NULL DEFAULT '',
                maildir_mailbox TEXT NOT NULL DEFAULT '',
                maildir_relpath TEXT NOT NULL DEFAULT '',
                delivery_status TEXT NOT NULL DEFAULT 'archived',
                relay TEXT NOT NULL DEFAULT '',
                dsn TEXT NOT NULL DEFAULT '',
                status_detail TEXT NOT NULL DEFAULT '',
                subject_norm TEXT NOT NULL DEFAULT '',
                sender_norm TEXT NOT NULL DEFAULT '',
                recipients_norm TEXT NOT NULL DEFAULT '',
                body_norm TEXT NOT NULL DEFAULT '',
                all_norm TEXT NOT NULL DEFAULT ''
            );
            CREATE INDEX IF NOT EXISTS idx_sent_at ON sent_messages(sent_at DESC, id DESC);
            CREATE INDEX IF NOT EXISTS idx_sent_domain ON sent_messages(sender_domain, sent_at DESC);
            CREATE INDEX IF NOT EXISTS idx_sent_sender ON sent_messages(sender, sent_at DESC);
            CREATE INDEX IF NOT EXISTS idx_sent_status ON sent_messages(delivery_status, sent_at DESC);
            CREATE INDEX IF NOT EXISTS idx_sent_qid ON sent_messages(queue_id);
            CREATE INDEX IF NOT EXISTS idx_sent_mid ON sent_messages(message_id);
            CREATE TABLE IF NOT EXISTS suppressed_recipients (
                email TEXT PRIMARY KEY,
                reason TEXT NOT NULL DEFAULT '',
                source TEXT NOT NULL DEFAULT 'auto_bounce',
                bounce_count INTEGER NOT NULL DEFAULT 1,
                created_at REAL NOT NULL,
                updated_at REAL NOT NULL
            );
            CREATE INDEX IF NOT EXISTS idx_suppressed_updated ON suppressed_recipients(updated_at DESC);
            """
        )
        # Seed hard bounces from historical sent_messages on startup
        for brow in db.execute(
            "SELECT recipients, dsn, status_detail, sent_at FROM sent_messages WHERE delivery_status = 'bounced'"
        ).fetchall():
            if is_hard_bounce(brow[1], brow[2]):
                for baddr in re.findall(r"[A-Z0-9._%+\-]+@[A-Z0-9.\-]+\.[A-Z]{2,}", str(brow[0] or ""), re.I):
                    baddr_l = baddr.lower()
                    ts_b = float(brow[3] or time.time())
                    db.execute(
                        "INSERT OR IGNORE INTO suppressed_recipients(email, reason, source, bounce_count, created_at, updated_at) "
                        "VALUES (?, ?, 'auto_bounce', 1, ?, ?)",
                        (baddr_l, str(brow[2] or brow[1] or "Hard bounce")[:300], ts_b, ts_b),
                    )
        if self._has_trigram is None:
            try:
                db.execute(
                    "CREATE VIRTUAL TABLE IF NOT EXISTS sent_messages_fts USING fts5("
                    "subject_norm, sender_norm, recipients_norm, body_norm, "
                    "content='sent_messages', content_rowid='id', tokenize='trigram')"
                )
                db.executescript(
                    """
                    CREATE TRIGGER IF NOT EXISTS sent_ai AFTER INSERT ON sent_messages BEGIN
                        INSERT INTO sent_messages_fts(rowid, subject_norm, sender_norm, recipients_norm, body_norm)
                        VALUES (new.id, new.subject_norm, new.sender_norm, new.recipients_norm, new.body_norm);
                    END;
                    CREATE TRIGGER IF NOT EXISTS sent_ad AFTER DELETE ON sent_messages BEGIN
                        INSERT INTO sent_messages_fts(sent_messages_fts, rowid, subject_norm, sender_norm, recipients_norm, body_norm)
                        VALUES ('delete', old.id, old.subject_norm, old.sender_norm, old.recipients_norm, old.body_norm);
                    END;
                    CREATE TRIGGER IF NOT EXISTS sent_au AFTER UPDATE OF subject_norm, sender_norm, recipients_norm, body_norm ON sent_messages BEGIN
                        INSERT INTO sent_messages_fts(sent_messages_fts, rowid, subject_norm, sender_norm, recipients_norm, body_norm)
                        VALUES ('delete', old.id, old.subject_norm, old.sender_norm, old.recipients_norm, old.body_norm);
                        INSERT INTO sent_messages_fts(rowid, subject_norm, sender_norm, recipients_norm, body_norm)
                        VALUES (new.id, new.subject_norm, new.sender_norm, new.recipients_norm, new.body_norm);
                    END;
                    """
                )
                self._has_trigram = True
            except sqlite3.OperationalError:
                self._has_trigram = False
        db.commit()
        try:
            CONFIG.sent_index_db_path.chmod(0o600)
        except OSError:
            pass
        self._schema_ready = True

    @staticmethod
    def _extract_email_addr(value):
        m = re.search(r"[A-Z0-9._%+\-]+@[A-Z0-9.\-]+\.[A-Z]{2,}", str(value or ""), re.I)
        return m.group(0).lower() if m else ""

    @staticmethod
    def _parse_sent_timestamp(date_str, fallback_ts):
        if date_str:
            try:
                dt = email.utils.parsedate_to_datetime(date_str)
                if dt is not None:
                    if dt.tzinfo is None:
                        dt = dt.replace(tzinfo=datetime.timezone.utc)
                    return dt.timestamp()
            except (TypeError, ValueError, OverflowError):
                pass
        return float(fallback_ts or time.time())

    def ingest_eml(self, eml_path, mail_from="", rcpt_hint=""):
        eml_path = Path(eml_path)
        if not eml_path.is_file():
            return
        st = eml_path.stat()
        headers, has_att, body_norm = MailSearchIndex._extract_message(eml_path)
        raw_mid = str(headers.get("message_id") or "").strip()
        norm_mid = raw_mid.strip("<>").strip().lower()
        sender_addr = self._extract_email_addr(mail_from) or self._extract_email_addr(headers.get("from"))
        sender_domain = sender_addr.rsplit("@", 1)[-1] if "@" in sender_addr else ""
        to_val = headers.get("to") or rcpt_hint or ""
        cc_val = headers.get("cc") or ""
        from_disp = headers.get("from") or sender_addr
        subj = headers.get("subject") or ""
        date_str = headers.get("date") or ""
        sent_at = self._parse_sent_timestamp(date_str, st.st_mtime)
        dkey = ("mid:" + norm_mid[:500]) if norm_mid else ("eml:" + eml_path.name)
        subj_norm = _normalize_search_text(subj).strip()
        sender_norm = _normalize_search_text(f"{from_disp} {sender_addr}").strip()
        rcpt_norm = _normalize_search_text(f"{to_val} {cc_val} {rcpt_hint}").strip()
        all_norm = " ".join(p for p in (subj_norm, sender_norm, rcpt_norm, body_norm) if p)

        with self._lock:
            db = self._connect()
            try:
                with db:
                    db.execute(
                        """
                        INSERT INTO sent_messages(
                            dedup_key, message_id, sender, sender_domain, recipients, cc_addr,
                            subject, date_str, sent_at, size, has_attachments,
                            source, eml_path, delivery_status,
                            subject_norm, sender_norm, recipients_norm, body_norm, all_norm
                        ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                        ON CONFLICT(dedup_key) DO UPDATE SET
                            sender = CASE WHEN excluded.sender != '' THEN excluded.sender ELSE sent_messages.sender END,
                            sender_domain = CASE WHEN excluded.sender_domain != '' THEN excluded.sender_domain ELSE sent_messages.sender_domain END,
                            recipients = CASE WHEN excluded.recipients != '' THEN excluded.recipients ELSE sent_messages.recipients END,
                            cc_addr = CASE WHEN excluded.cc_addr != '' THEN excluded.cc_addr ELSE sent_messages.cc_addr END,
                            subject = CASE WHEN excluded.subject != '' THEN excluded.subject ELSE sent_messages.subject END,
                            date_str = CASE WHEN excluded.date_str != '' THEN excluded.date_str ELSE sent_messages.date_str END,
                            sent_at = CASE WHEN sent_messages.sent_at > 0 THEN sent_messages.sent_at ELSE excluded.sent_at END,
                            size = excluded.size,
                            has_attachments = excluded.has_attachments,
                            source = 'archive',
                            eml_path = excluded.eml_path,
                            subject_norm = excluded.subject_norm,
                            sender_norm = excluded.sender_norm,
                            recipients_norm = excluded.recipients_norm,
                            body_norm = excluded.body_norm,
                            all_norm = excluded.all_norm
                        """,
                        (
                            dkey, norm_mid, sender_addr, sender_domain, to_val, cc_val,
                            subj, date_str, sent_at, st.st_size, has_att,
                            "archive", str(eml_path), "archived",
                            subj_norm, sender_norm, rcpt_norm, body_norm, all_norm,
                        ),
                    )
            finally:
                db.close()

    def sync_maildir_sent(self, full=False):
        if not CONFIG.index_db_path.exists():
            return
        since_mtime = 0.0 if full else max(0.0, self._last_maildir_sent_mtime - 60.0)
        try:
            idx_db = sqlite3.connect(CONFIG.index_db_path, timeout=5)
            rows = idx_db.execute(
                "SELECT mailbox, relpath, folder, mtime, size, subject, from_addr, to_addr, cc_addr, date_str, "
                "message_id, has_attachments, subject_norm, from_norm, to_norm, body_norm "
                "FROM messages WHERE folder IN ('.Sent', 'Sent', '已发送', '.Sent Messages', 'Sent Messages') "
                "AND mtime >= ?",
                (since_mtime,),
            ).fetchall()
            idx_db.close()
        except sqlite3.Error:
            return
        if not rows:
            return
        max_mt = self._last_maildir_sent_mtime
        with self._lock:
            db = self._connect()
            try:
                with db:
                    for (box, relpath, folder, mtime, size, subj, frm, to_a, cc_a, dstr,
                         mid, has_att, snorm, fnorm, tnorm, bnorm) in rows:
                        mt_val = float(mtime or 0)
                        if mt_val > max_mt:
                            max_mt = mt_val
                        norm_mid = str(mid or "").strip("<>").strip().lower()
                        dkey = ("mid:" + norm_mid[:500]) if norm_mid else f"sent:{box}:{relpath}"
                        sender_addr = self._extract_email_addr(frm) or box.lower()
                        sdom = sender_addr.rsplit("@", 1)[-1] if "@" in sender_addr else ""
                        sn = _normalize_search_text(f"{fnorm} {sender_addr}").strip()
                        all_n = " ".join(p for p in (snorm, sn, tnorm, bnorm) if p)
                        db.execute(
                            """
                            INSERT INTO sent_messages(
                                dedup_key, message_id, sender, sender_domain, recipients, cc_addr,
                                subject, date_str, sent_at, size, has_attachments,
                                source, maildir_mailbox, maildir_relpath, delivery_status,
                                subject_norm, sender_norm, recipients_norm, body_norm, all_norm
                            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                            ON CONFLICT(dedup_key) DO UPDATE SET
                                maildir_mailbox = excluded.maildir_mailbox,
                                maildir_relpath = excluded.maildir_relpath,
                                body_norm = CASE WHEN sent_messages.body_norm = '' THEN excluded.body_norm ELSE sent_messages.body_norm END,
                                all_norm = CASE WHEN sent_messages.body_norm = '' THEN excluded.all_norm ELSE sent_messages.all_norm END,
                                has_attachments = MAX(sent_messages.has_attachments, excluded.has_attachments)
                            """,
                            (
                                dkey, norm_mid, sender_addr, sdom, to_a, cc_a,
                                subj, dstr, mt_val, int(size or 0), int(has_att or 0),
                                "maildir_sent", box, relpath, "sent",
                                snorm, sn, tnorm, bnorm, all_n,
                            ),
                        )
            finally:
                db.close()
        self._last_maildir_sent_mtime = max_mt

    def sync_postfix_logs(self, tail=6000):
        try:
            proc = subprocess.run(
                ["docker", "logs", "--tail", str(tail), "--timestamps", "mailu-smtp-1"],
                capture_output=True, text=True, timeout=15, errors="replace",
            )
        except (OSError, subprocess.SubprocessError):
            return
        raw_log = (proc.stdout or "") + "\n" + (proc.stderr or "")
        if not raw_log.strip():
            return
        local_domains = {d["name"].lower() for d in list_domains()}
        queues = {}
        for line in raw_log.splitlines():
            ts_m = self.LOG_TS_RE.match(line)
            ts_val = 0.0
            if ts_m:
                try:
                    ts_val = datetime.datetime.fromisoformat(ts_m.group(1).replace("Z", "+00:00")).timestamp()
                except ValueError:
                    ts_val = 0.0
            m1 = self.CLEANUP_MID_RE.search(line)
            if m1:
                qid, mid = m1.group(1), m1.group(2).strip().lower()
                q = queues.setdefault(qid, {"ts": ts_val, "deliveries": []})
                q["mid"] = mid
                if ts_val:
                    q["ts"] = ts_val
                continue
            m2 = self.QMGR_FROM_RE.search(line)
            if m2:
                qid, frm, sz = m2.group(1), m2.group(2).strip().lower(), int(m2.group(3))
                q = queues.setdefault(qid, {"ts": ts_val, "deliveries": []})
                q["from"] = frm
                q["size"] = sz
                if ts_val:
                    q["ts"] = ts_val
                continue
            m3 = self.SMTP_DELIVERY_RE.search(line)
            if m3:
                qid, to_a, relay, dsn, st, detail = m3.groups()
                to_a = to_a.strip().lower()
                if to_a == "archive@sent-archive.local" or any(p in relay for p in (":18082", ":18083", ":10026", ":10027")):
                    continue
                st_norm = st.strip()
                if st_norm == "sent" and "Suppressed recipient" in detail:
                    st_norm = "suppressed"
                q = queues.setdefault(qid, {"ts": ts_val, "deliveries": []})
                q["deliveries"].append({
                    "to": to_a, "relay": relay.strip(), "dsn": dsn.strip(),
                    "status": st_norm, "detail": detail.strip()[:500],
                    "ts": ts_val or q.get("ts", 0.0),
                })

        # Only look up Maildir metadata for message_ids actually present in this log batch (avoids loading entire 105MB mail_index.db!)
        maildir_by_mid = {}
        needed_mids = list({q.get("mid", "") for q in queues.values() if q.get("mid")})
        if needed_mids and CONFIG.index_db_path.exists():
            try:
                idx_db = sqlite3.connect(CONFIG.index_db_path, timeout=5)
                try:
                    for i in range(0, len(needed_mids), 150):
                        chunk = needed_mids[i:i + 150]
                        candidates_mid = []
                        for cm in chunk:
                            candidates_mid.append(cm)
                            candidates_mid.append("<" + cm + ">")
                        ph = ",".join("?" for _ in candidates_mid)
                        for mrow in idx_db.execute(
                            f"SELECT LOWER(TRIM(message_id, '<> ')), mailbox, relpath, subject, cc_addr, date_str, has_attachments, subject_norm, body_norm "
                            f"FROM messages WHERE message_id IN ({ph})",
                            candidates_mid,
                        ):
                            if mrow[0] and mrow[0] not in maildir_by_mid:
                                maildir_by_mid[mrow[0]] = mrow[1:]
                finally:
                    idx_db.close()
            except sqlite3.Error:
                pass

        new_suppressions = False
        with self._lock:
            db = self._connect()
            try:
                with db:
                    for qid, q in queues.items():
                        frm = q.get("from", "")
                        if not frm or "@" not in frm or frm.startswith(("srs0=", "srs1=")):
                            continue
                        sdom = frm.rsplit("@", 1)[-1].lower()
                        if sdom not in local_domains:
                            continue
                        deliveries = q.get("deliveries") or []
                        if not deliveries:
                            continue
                        mid = q.get("mid", "")
                        rcpts = list(dict.fromkeys(d["to"] for d in deliveries if d["to"]))
                        last_d = deliveries[-1]
                        statuses = {d["status"] for d in deliveries}
                        for d_item in deliveries:
                            if d_item["status"] == "bounced" and is_hard_bounce(d_item["dsn"], d_item["detail"]):
                                rdom = d_item["to"].rsplit("@", 1)[-1] if "@" in d_item["to"] else ""
                                if rdom and rdom not in local_domains:
                                    b_ts = float(d_item["ts"] or time.time())
                                    cur_sup = db.execute(
                                        "INSERT OR IGNORE INTO suppressed_recipients(email, reason, source, bounce_count, created_at, updated_at) "
                                        "VALUES (?, ?, 'auto_bounce', 1, ?, ?)",
                                        (d_item["to"], d_item["detail"][:300], b_ts, b_ts),
                                    )
                                    if cur_sup.rowcount:
                                        new_suppressions = True
                        overall = (
                            "bounced" if "bounced" in statuses else
                            ("suppressed" if "suppressed" in statuses and "sent" not in statuses else
                             ("deferred" if "deferred" in statuses and "sent" not in statuses else "sent"))
                        )
                        dkey = ("mid:" + mid[:500]) if mid else f"qid:{qid}"
                        rcpt_str = ", ".join(rcpts)
                        sn = _normalize_search_text(frm).strip()
                        rn = _normalize_search_text(rcpt_str).strip()
                        md = maildir_by_mid.get(mid)
                        mbox = md[0] if md else ""
                        mrel = md[1] if md else ""
                        subj = md[2] if md else ""
                        cc_a = md[3] if md else ""
                        dstr = md[4] if md else ""
                        has_att = int(md[5]) if md else 0
                        subj_n = md[6] if md else ""
                        body_n = md[7] if md else ""
                        all_n = " ".join(p for p in (subj_n, sn, rn, body_n) if p)
                        sent_ts = float(last_d["ts"] or q.get("ts") or time.time())
                        db.execute(
                            """
                            INSERT INTO sent_messages(
                                dedup_key, message_id, queue_id, sender, sender_domain, recipients, cc_addr,
                                subject, date_str, sent_at, size, has_attachments,
                                source, maildir_mailbox, maildir_relpath,
                                delivery_status, relay, dsn, status_detail,
                                subject_norm, sender_norm, recipients_norm, body_norm, all_norm
                            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                            ON CONFLICT(dedup_key) DO UPDATE SET
                                queue_id = excluded.queue_id,
                                delivery_status = excluded.delivery_status,
                                relay = excluded.relay,
                                dsn = excluded.dsn,
                                status_detail = excluded.status_detail,
                                recipients = CASE WHEN sent_messages.recipients = '' THEN excluded.recipients ELSE sent_messages.recipients END,
                                recipients_norm = CASE WHEN sent_messages.recipients_norm = '' THEN excluded.recipients_norm ELSE sent_messages.recipients_norm END,
                                maildir_mailbox = CASE WHEN sent_messages.maildir_mailbox = '' THEN excluded.maildir_mailbox ELSE sent_messages.maildir_mailbox END,
                                maildir_relpath = CASE WHEN sent_messages.maildir_relpath = '' THEN excluded.maildir_relpath ELSE sent_messages.maildir_relpath END
                            """,
                            (
                                dkey, mid, qid, frm, sdom, rcpt_str, cc_a,
                                subj, dstr, sent_ts, int(q.get("size") or 0), has_att,
                                "postfix_log", mbox, mrel,
                                overall, last_d["relay"], last_d["dsn"], last_d["detail"],
                                subj_n, sn, rn, body_n, all_n,
                            ),
                        )
            finally:
                db.close()
        if new_suppressions:
            try:
                sync_suppressed_pcre(reload_smtp=True)
            except Exception:
                pass

    def start_background_sync(self):
        if self._bg_started:
            return
        self._bg_started = True
        def _loop():
            while not CAMPAIGN_STOP.is_set():
                try:
                    now = time.monotonic()
                    if not self._schema_ready or (now - self._last_sync) >= 10.0:
                        self.sync_maildir_sent(full=(self._last_sync == 0.0))
                        self._last_sync = time.monotonic()
                    if (now - self._last_log_sync) >= 12.0:
                        if self._log_lock.acquire(blocking=False):
                            try:
                                self.sync_postfix_logs(tail=4000)
                                self._last_log_sync = time.monotonic()
                            finally:
                                self._log_lock.release()
                except Exception:
                    logging.exception("Background SENT_INDEX sync error")
                self._sync_event.wait(10.0)
                self._sync_event.clear()
        threading.Thread(target=_loop, daemon=True, name="mail-sent-bg-sync").start()

    def trigger_log_sync(self, tail=4000):
        if not self._bg_started:
            self.start_background_sync()
        if self._log_sync_running:
            return
        self._log_sync_running = True
        def _bg():
            try:
                if self._log_lock.acquire(blocking=False):
                    try:
                        self.sync_postfix_logs(tail=tail)
                        self._last_log_sync = time.monotonic()
                    finally:
                        self._log_lock.release()
            finally:
                self._log_sync_running = False
        threading.Thread(target=_bg, daemon=True, name="mail-sent-log-sync").start()

    def sync(self, force=False):
        self._ensure_ready()
        if force:
            self.sync_maildir_sent(full=True)
            self._last_sync = time.monotonic()
            with self._log_lock:
                self.sync_postfix_logs(tail=15000)
                self._last_log_sync = time.monotonic()
            return
        now = time.monotonic()
        if not self._bg_started:
            self.start_background_sync()
        if (now - self._last_sync) >= 10.0 or (now - self._last_log_sync) >= 12.0:
            self._sync_event.set()

    def search(self, domain="", prefix="", sender="", recipient="", status="all",
               query="", search_field="all", date_from="", date_to="", has_attachments="",
               offset=0, limit=50):
        self.sync()
        clauses = []
        params = []
        if domain:
            clauses.append("sender_domain = ?")
            params.append(domain)
        if sender:
            clauses.append("sender = ?")
            params.append(sender)
        elif prefix and domain:
            clauses.append("sender = ?")
            params.append(f"{prefix}@{domain}")
        if recipient:
            rcpt_q = _normalize_search_text(recipient).strip()
            if rcpt_q:
                if self._has_trigram and len(rcpt_q) >= 3:
                    fts_rq = '"' + rcpt_q.replace('"', '""') + '"'
                    clauses.append("id IN (SELECT rowid FROM sent_messages_fts WHERE sent_messages_fts MATCH ?)")
                    params.append(f"recipients_norm : {fts_rq}")
                else:
                    clauses.append("INSTR(recipients_norm, ?) > 0")
                    params.append(rcpt_q)
        if status and status != "all":
            clauses.append("delivery_status = ?")
            params.append(status)
        if has_attachments in {"0", "1"}:
            clauses.append("has_attachments = ?")
            params.append(int(has_attachments))
        if date_from:
            try:
                ts_from = datetime.datetime.strptime(date_from, "%Y-%m-%d").timestamp()
                clauses.append("sent_at >= ?")
                params.append(ts_from)
            except ValueError as exc:
                raise ValueError("开始日期格式无效，请使用 YYYY-MM-DD") from exc
        if date_to:
            try:
                ts_to = (datetime.datetime.strptime(date_to, "%Y-%m-%d") + datetime.timedelta(days=1)).timestamp()
                clauses.append("sent_at < ?")
                params.append(ts_to)
            except ValueError as exc:
                raise ValueError("结束日期格式无效，请使用 YYYY-MM-DD") from exc
        if query:
            col_map = {
                "all": "all_norm",
                "subject": "subject_norm",
                "body": "body_norm",
                "sender": "sender_norm",
                "recipient": "recipients_norm",
            }
            col = col_map.get(search_field, "all_norm")
            if self._has_trigram and len(query) >= 3:
                fts_q = '"' + query.replace('"', '""') + '"'
                fts_col = {
                    "subject": "subject_norm",
                    "body": "body_norm",
                    "sender": "sender_norm",
                    "recipient": "recipients_norm",
                }.get(search_field)
                match_expr = f"{fts_col} : {fts_q}" if fts_col else fts_q
                clauses.append("id IN (SELECT rowid FROM sent_messages_fts WHERE sent_messages_fts MATCH ?)")
                params.append(match_expr)
            else:
                clauses.append(f"INSTR({col}, ?) > 0")
                params.append(query)

        where_sql = (" WHERE " + " AND ".join(clauses)) if clauses else ""
        db = self._connect()
        try:
            total = db.execute(f"SELECT COUNT(*) FROM sent_messages{where_sql}", params).fetchone()[0]
            rows = db.execute(
                f"SELECT id, message_id, queue_id, sender, recipients, cc_addr, subject, date_str, "
                f"sent_at, size, has_attachments, source, delivery_status, relay, dsn, status_detail, "
                f"eml_path, maildir_mailbox, maildir_relpath "
                f"FROM sent_messages{where_sql} ORDER BY sent_at DESC, id DESC LIMIT ? OFFSET ?",
                params + [limit, offset],
            ).fetchall()
        finally:
            db.close()
        return {"rows": rows, "total": total}

    def get_row(self, row_id):
        db = self._connect()
        try:
            row = db.execute(
                "SELECT id, message_id, queue_id, sender, recipients, cc_addr, subject, date_str, "
                "sent_at, size, has_attachments, source, delivery_status, relay, dsn, status_detail, "
                "eml_path, maildir_mailbox, maildir_relpath FROM sent_messages WHERE id = ?",
                (int(row_id),),
            ).fetchone()
        finally:
            db.close()
        if not row:
            raise ValueError("发送记录不存在")
        return row

    def resolve_file(self, row):
        eml_path = row[16]
        if eml_path:
            p = Path(eml_path)
            if p.is_file():
                return p
        mbox, mrel = row[17], row[18]
        if mbox and mrel:
            p = CONFIG.mail_root / mbox / mrel
            if p.is_file():
                return p
        mid = row[1]
        if mid and CONFIG.index_db_path.exists():
            try:
                idx_db = sqlite3.connect(CONFIG.index_db_path, timeout=2)
                hit = idx_db.execute(
                    "SELECT mailbox, relpath FROM messages WHERE LOWER(TRIM(message_id, '<> ')) = ? LIMIT 1",
                    (mid.lower(),),
                ).fetchone()
                idx_db.close()
                if hit:
                    p = CONFIG.mail_root / hit[0] / hit[1]
                    if p.is_file():
                        return p
            except sqlite3.Error:
                pass
        return None

    def delete_ids(self, ids):
        archive_root = CONFIG.sent_archive_dir.resolve()
        deleted = []
        with self._lock:
            db = self._connect()
            try:
                with db:
                    for raw_id in ids:
                        row = db.execute("SELECT id, eml_path FROM sent_messages WHERE id = ?", (int(raw_id),)).fetchone()
                        if not row:
                            continue
                        eml = row[1]
                        if eml:
                            try:
                                p = Path(eml).resolve()
                                if archive_root in p.parents and p.is_file():
                                    p.unlink()
                            except OSError:
                                pass
                        db.execute("DELETE FROM sent_messages WHERE id = ?", (row[0],))
                        deleted.append(row[0])
            finally:
                db.close()
        return deleted


SENT_INDEX = SentMailIndex()


# --- Deliverability Guard, Smart OTP Sender Rewrite, DMARC Monitor, OTP Insights & Read API Module ---
from concurrent.futures import ThreadPoolExecutor as _ThreadPoolExecutor
import gzip as _gzip
import zipfile as _zipfile
import xml.etree.ElementTree as _ET
from email.header import Header as _EmailHeader
from email.parser import BytesHeaderParser as _BytesHeaderParser

DELIVERABILITY_LOCK = threading.RLock()
_POSTFIX_RELOAD_LOCK = threading.Lock()
_LAST_POSTFIX_RELOAD = 0.0
_APP_SECRET_CACHE = None
_SMTP_CONTAINER_IP_CACHE = {"ip": "", "ts": 0.0}
_DMARC_SYNC_LOCK = threading.Lock()
_LAST_DMARC_SYNC = 0.0

DELIVERABILITY_DEFAULTS = {
    "ipv4_only": True,
    "strip_internal_headers": True,
    "rewrite_swift_msgid": True,
    "swift_msgid_domain": "qnns.de",
    "otp_rewrite_enabled": True,
    "otp_source_domains": ["qnns.de"],
    "otp_sender_email": "auth@qnns.de",
    "otp_subject_keywords": [
        "验证码", "驗證碼", "注册", "註冊", "忘记密码", "忘記密碼",
        "找回密码", "找回密碼", "重置密码", "重置密碼", "登录验证",
        "安全码", "校验码", "激活码", "动态码", "一次性密码",
        "verification", "verify", "reset password", "forgot password",
        "passcode", "otp", "security code", "login code",
    ],
    "rate_limit_enabled": True,
    "turtle_domains": [
        "qq.com", "foxmail.com", "vip.qq.com",
        "163.com", "126.com", "yeah.net", "sina.com", "sohu.com",
    ],
    "turtle_concurrency": 1,
    "turtle_rate_delay_sec": 12,
    "polite_domains": [
        "gmail.com", "googlemail.com",
        "outlook.com", "hotmail.com", "live.com", "msn.com",
        "yahoo.com", "icloud.com", "me.com",
    ],
    "polite_concurrency": 2,
    "polite_rate_delay_sec": 3,
    "auto_suppress_bounces": True,
    "daily_quota": 500,
    "relay_enabled": False,
    "relay_mode": "domains",
    "relay_domains": ["outlook.com", "hotmail.com", "live.com", "msn.com"],
    "relay_host": "",
    "relay_port": 587,
    "relay_user": "",
    "relay_password": "",
    "relay_from": "",
    "relay_preserve_reply_to": True,
    "relay_as_fallback": True,
    "relay_allowed_sender_domains": ["qnns.de"],
    "dmarc_rua_email": "dmarc@qnns.de",
}

HARD_BOUNCE_DSN_SET = {"5.1.0", "5.1.1", "5.1.2", "5.1.3", "5.1.6", "5.2.1"}
HARD_BOUNCE_DETAIL_RE = re.compile(
    r"(?:mailbox\s+not\s+found|user\s+unknown|does\s+not\s+exist|no\s+such\s+user|"
    r"invalid\s+recipient|recipient\s+address\s+rejected|address\s+rejected|"
    r"unknown\s+user|account\s+(?:disabled|unavailable|inactive)|non-existent|"
    r"bad\s+destination\s+mailbox|\b5\.1\.1\b)",
    re.I,
)
POLICY_BLOCK_EXCLUDE_RE = re.compile(
    r"(?:spam|spf|dkim|dmarc|reputation|blacklist|blocklist|rbl|dnsbl|"
    r"rate\s*limit|frequency|too\s+many|try\s+again|temporarily)",
    re.I,
)


def app_secret():
    global _APP_SECRET_CACHE
    if _APP_SECRET_CACHE is not None:
        return _APP_SECRET_CACHE
    path = CONFIG.secret_path
    try:
        if path.is_file():
            raw = path.read_text(encoding="utf-8").strip()
            if len(raw) >= 32:
                _APP_SECRET_CACHE = raw.encode("utf-8")
                return _APP_SECRET_CACHE
    except OSError:
        pass
    generated = secrets.token_hex(32)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".tmp")
        tmp.write_text(generated + "\n", encoding="utf-8")
        tmp.chmod(0o600)
        os.replace(tmp, path)
    except OSError:
        pass
    _APP_SECRET_CACHE = generated.encode("utf-8")
    return _APP_SECRET_CACHE


def unsubscribe_token(email_addr):
    norm = str(email_addr or "").strip().lower()
    return hmac.new(app_secret(), ("unsub:" + norm).encode("utf-8"), hashlib.sha256).hexdigest()[:32]


def verify_unsubscribe_token(email_addr, token):
    norm = str(email_addr or "").strip().lower()
    supplied = str(token or "").strip().lower()
    if not EMAIL_RE.fullmatch(norm) or not supplied:
        return False
    return hmac.compare_digest(unsubscribe_token(norm), supplied)


def unsubscribe_url(email_addr, public_url=""):
    norm = str(email_addr or "").strip().lower()
    base = str(public_url or CONFIG.public_url or "https://mail.qnns.de/mail-control").rstrip("/")
    tok = unsubscribe_token(norm)
    return f"{base}/unsubscribe?e={urllib.parse.quote(norm, safe='')}&t={tok}"


def is_hard_bounce(dsn, detail):
    dsn_str = str(dsn or "").strip()
    det_str = str(detail or "").strip()
    is_5xx = dsn_str.startswith("5.") or bool(re.search(r"\b55[0-4]\b", det_str))
    if not is_5xx:
        return False
    if POLICY_BLOCK_EXCLUDE_RE.search(det_str):
        return False
    if dsn_str in HARD_BOUNCE_DSN_SET:
        return True
    return bool(HARD_BOUNCE_DETAIL_RE.search(det_str))


def _normalize_domain_list(value):
    if isinstance(value, list):
        items = value
    else:
        items = re.split(r"[\s,;]+", str(value or ""))
    result = []
    seen = set()
    for raw in items:
        d = str(raw or "").strip().lower().lstrip("*@").lstrip("@").rstrip(".")
        if not d:
            continue
        if not DOMAIN_RE.fullmatch(d) or "." not in d:
            raise ValueError(f"域名格式无效：{raw}")
        if d not in seen:
            seen.add(d)
            result.append(d)
    return result


def _normalize_keyword_list(value):
    if isinstance(value, list):
        items = value
    else:
        items = re.split(r"[,，;\n\r]+", str(value or ""))
    result = []
    seen = set()
    for raw in items:
        kw = re.sub(r"\s+", " ", str(raw or "").strip())
        if not kw:
            continue
        low = kw.lower()
        if low not in seen:
            seen.add(low)
            result.append(kw[:64])
    return result


def deliverability_config(mask_secret=False):
    with DELIVERABILITY_LOCK:
        cfg = json.loads(json.dumps(DELIVERABILITY_DEFAULTS))
        path = CONFIG.deliverability_path
        if path.is_file():
            try:
                saved = json.loads(path.read_text(encoding="utf-8"))
                if isinstance(saved, dict):
                    for k in DELIVERABILITY_DEFAULTS:
                        if k in saved:
                            cfg[k] = saved[k]
            except (OSError, ValueError, TypeError):
                pass
        if mask_secret:
            has_pw = bool(cfg.get("relay_password"))
            cfg["has_relay_password"] = has_pw
            cfg["relay_password"] = "********" if has_pw else ""
        return cfg


def _validate_deliverability_payload(payload, current):
    if not isinstance(payload, dict):
        raise ValueError("配置格式必须为 JSON 对象")
    cfg = dict(current)
    for bkey in (
        "ipv4_only", "strip_internal_headers", "rewrite_swift_msgid",
        "otp_rewrite_enabled", "rate_limit_enabled", "auto_suppress_bounces",
        "relay_enabled", "relay_preserve_reply_to", "relay_as_fallback",
    ):
        if bkey in payload:
            cfg[bkey] = bool(payload[bkey])
    if "swift_msgid_domain" in payload:
        sd = str(payload["swift_msgid_domain"] or "").strip().lower().lstrip("@").rstrip(".")
        if sd:
            if not DOMAIN_RE.fullmatch(sd) or "." not in sd:
                raise ValueError(f"Message-ID 替换域名无效：{sd}")
            cfg["swift_msgid_domain"] = sd
    for dkey in ("turtle_domains", "polite_domains", "relay_domains", "otp_source_domains", "relay_allowed_sender_domains"):
        if dkey in payload:
            cfg[dkey] = _normalize_domain_list(payload[dkey])
    if "otp_sender_email" in payload:
        ose = str(payload["otp_sender_email"] or "").strip().lower()
        if ose and not EMAIL_RE.fullmatch(ose):
            raise ValueError(f"验证码专用发件邮箱格式无效：{ose}")
        cfg["otp_sender_email"] = ose
    if "otp_subject_keywords" in payload:
        kws = _normalize_keyword_list(payload["otp_subject_keywords"])
        if not kws and cfg.get("otp_rewrite_enabled"):
            raise ValueError("启用验证码智能发件转换时，至少填写一个识别关键词")
        if kws:
            cfg["otp_subject_keywords"] = kws
    if "dmarc_rua_email" in payload:
        rua = str(payload["dmarc_rua_email"] or "").strip().lower()
        if rua and not EMAIL_RE.fullmatch(rua):
            raise ValueError(f"DMARC 报表接收邮箱格式无效：{rua}")
        if rua:
            cfg["dmarc_rua_email"] = rua
    for ikey, lo, hi, label in (
        ("turtle_concurrency", 1, 20, "慢速队列并发数"),
        ("turtle_rate_delay_sec", 0, 300, "慢速队列间隔秒数"),
        ("polite_concurrency", 1, 50, "礼貌队列并发数"),
        ("polite_rate_delay_sec", 0, 120, "礼貌队列间隔秒数"),
        ("daily_quota", 10, 100000, "每日发信建议配额"),
        ("relay_port", 1, 65535, "外部中继端口"),
    ):
        if ikey in payload:
            try:
                val = int(payload[ikey])
            except (TypeError, ValueError) as exc:
                raise ValueError(f"{label}必须为整数") from exc
            if not lo <= val <= hi:
                raise ValueError(f"{label}必须在 {lo}–{hi} 之间")
            cfg[ikey] = val
    if "relay_mode" in payload:
        mode = str(payload["relay_mode"] or "domains").strip().lower()
        if mode not in {"domains", "all"}:
            raise ValueError("中继分流模式无效")
        cfg["relay_mode"] = mode
    if "relay_host" in payload:
        host = str(payload["relay_host"] or "").strip().lower().strip("[]")
        if host and not (DOMAIN_RE.fullmatch(host) or _is_valid_ip(host)):
            raise ValueError("外部 SMTP 中继主机名无效")
        cfg["relay_host"] = host
    if "relay_user" in payload:
        user = str(payload["relay_user"] or "").strip()
        if any(c in user for c in "\r\n\0"):
            raise ValueError("中继用户名包含非法字符")
        cfg["relay_user"] = user[:255]
    if "relay_password" in payload:
        pw = str(payload["relay_password"] or "")
        if pw != "********":
            if any(c in pw for c in "\r\n\0"):
                raise ValueError("中继密码包含非法字符")
            cfg["relay_password"] = pw[:512]
    if "relay_from" in payload:
        rf = str(payload["relay_from"] or "").strip().lower()
        if rf and not EMAIL_RE.fullmatch(rf):
            raise ValueError(f"中继发件人重写邮箱无效：{rf}")
        cfg["relay_from"] = rf
    if cfg["relay_enabled"] and not cfg["relay_host"]:
        raise ValueError("启用外部 SMTP 中继时，请填写 SMTP 主机地址")
    if cfg["otp_rewrite_enabled"] and not cfg.get("otp_sender_email"):
        raise ValueError("启用验证码智能发件转换时，请填写目标专用发件邮箱（如 auth@qnns.de）")
    return cfg


def _is_valid_ip(value):
    try:
        ipaddress.ip_address(value)
        return True
    except ValueError:
        return False


def _atomic_write_text(path, content, mode=0o644):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=f".{path.name}.", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp_name, mode)
        os.replace(tmp_name, path)
    finally:
        if os.path.exists(tmp_name):
            try:
                os.unlink(tmp_name)
            except OSError:
                pass


def _local_hosted_domains():
    doms = {d["name"].lower() for d in list_domains()}
    if not doms:
        env_file = Path("/opt/mailu/mailu.env")
        if env_file.is_file():
            try:
                for eline in env_file.read_text(encoding="utf-8", errors="replace").splitlines():
                    if eline.startswith("DOMAIN="):
                        ed = eline.split("=", 1)[1].strip().lower()
                        if ed:
                            doms.add(ed)
            except OSError:
                pass
    return doms


def _ensure_mailu_alias(alias_email, destination_email, comment="Managed by Deliverability Guard"):
    alias_norm = str(alias_email or "").strip().lower()
    dest_norm = str(destination_email or "").strip().lower()
    if not EMAIL_RE.fullmatch(alias_norm) or not EMAIL_RE.fullmatch(dest_norm):
        return False
    localpart, dom = alias_norm.rsplit("@", 1)
    if not CONFIG.db_path.is_file():
        return False
    try:
        con = sqlite3.connect(CONFIG.db_path, timeout=5)
        try:
            has_dom = con.execute("SELECT 1 FROM domain WHERE LOWER(name) = ?", (dom,)).fetchone()
            if not has_dom:
                return False
            has_user = con.execute("SELECT 1 FROM user WHERE LOWER(email) = ?", (alias_norm,)).fetchone()
            if has_user:
                return True
            has_alias = con.execute("SELECT 1 FROM alias WHERE LOWER(email) = ?", (alias_norm,)).fetchone()
            if has_alias:
                return True
            today = datetime.date.today().isoformat()
            with con:
                con.execute(
                    "INSERT INTO alias(created_at, updated_at, comment, localpart, destination, domain_name, email, wildcard) "
                    "VALUES (?, NULL, ?, ?, ?, ?, ?, 0)",
                    (today, comment[:250], localpart, dest_norm, dom, alias_norm),
                )
            return True
        finally:
            con.close()
    except sqlite3.Error:
        return False


# --- Smart Transactional / OTP Sender Rewrite & Pre-DKIM Outbound Guard (Port 18083 -> 10026) ---
def is_otp_or_auth_subject(subject, cfg=None):
    cfg = cfg or deliverability_config()
    subj = str(subject or "").strip()
    if not subj:
        return False
    subj_low = subj.lower()
    keywords = cfg.get("otp_subject_keywords") or DELIVERABILITY_DEFAULTS["otp_subject_keywords"]
    for raw_kw in keywords:
        kw = str(raw_kw or "").strip().lower()
        if not kw:
            continue
        if kw.isascii() and len(kw) <= 4 and kw.isalnum():
            if re.search(rf"(?<![a-z0-9]){re.escape(kw)}(?![a-z0-9])", subj_low):
                return True
        elif kw in subj_low:
            return True
    return False


def _format_rfc5322_from_header(display_name, email_addr):
    addr = str(email_addr or "").strip().lower()
    disp = re.sub(r"[\r\n]+", " ", str(display_name or "").strip())
    if disp:
        try:
            disp.encode("ascii")
            escaped = disp.replace("\\", "\\\\").replace('"', '\\"')
            return f'From: "{escaped}" <{addr}>'.encode("ascii")
        except UnicodeEncodeError:
            enc = _EmailHeader(disp, "utf-8").encode(maxlinelen=998)
            return f"From: {enc} <{addr}>".encode("ascii")
    return f"From: <{addr}>".encode("ascii")


def transform_outbound_raw_message(raw_bytes, mail_from="", rcpts=None, cfg=None):
    """Surgically rewrite top-level headers & envelope sender BEFORE Rspamd DKIM signing,
    without modifying a single byte of the MIME body or attachments."""
    cfg = cfg or deliverability_config()
    rcpts = [str(r or "").strip().lower() for r in (rcpts or []) if str(r or "").strip()]
    sep = b"\r\n\r\n"
    line_end = b"\r\n"
    idx = raw_bytes.find(b"\r\n\r\n")
    if idx < 0:
        idx = raw_bytes.find(b"\n\n")
        sep = b"\n\n"
        line_end = b"\n"
    if idx < 0:
        return raw_bytes, mail_from, {"otp_rewritten": False, "reply_to_preserved": False}

    hdr_bytes = raw_bytes[:idx]
    body_bytes = raw_bytes[idx + len(sep):]

    parsed_hdr = _BytesHeaderParser().parsebytes(hdr_bytes)
    subject = decode_value(parsed_hdr.get("Subject", ""))
    raw_from = parsed_hdr.get("From", "")
    disp_raw, hdr_from_addr = email.utils.parseaddr(str(raw_from or ""))
    disp_name = decode_value(disp_raw).strip() if disp_raw else ""
    hdr_from_addr = str(hdr_from_addr or "").strip().lower()
    orig_sender = hdr_from_addr or str(mail_from or "").strip().lower()
    orig_domain = orig_sender.rsplit("@", 1)[-1] if "@" in orig_sender else ""
    local_domains = _local_hosted_domains()

    existing_reply_to_raw = parsed_hdr.get("Reply-To", "")
    _, existing_reply_addr = email.utils.parseaddr(str(existing_reply_to_raw or ""))
    existing_reply_addr = str(existing_reply_addr or "").strip().lower()

    new_mail_from = str(mail_from or orig_sender).strip().lower()
    new_hdr_sender = orig_sender
    otp_rewritten = False
    add_reply_to = ""
    add_orig_reply_to = ""

    # 1. Smart OTP / Registration / Password-Reset Sender Rewrite (*@qnns.de -> auth@qnns.de)
    otp_target = str(cfg.get("otp_sender_email") or "").strip().lower()
    otp_src_doms = {d.lower() for d in (cfg.get("otp_source_domains") or [])}
    if (
        cfg.get("otp_rewrite_enabled", True)
        and otp_target
        and EMAIL_RE.fullmatch(otp_target)
        and orig_domain in otp_src_doms
        and orig_sender != otp_target
        and is_otp_or_auth_subject(subject, cfg)
    ):
        new_mail_from = otp_target
        new_hdr_sender = otp_target
        otp_rewritten = True
        if not existing_reply_addr and EMAIL_RE.fullmatch(orig_sender):
            add_reply_to = f"<{orig_sender}>"

    # 2. External SMTP Relay (e.g. Resend -> Outlook) Reply-To Preservation (external recipients only)
    relay_enabled = bool(cfg.get("relay_enabled") and cfg.get("relay_host"))
    relay_from = str(cfg.get("relay_from") or "").strip().lower()
    has_external_rcpt = any(("@" in r and r.rsplit("@", 1)[-1] not in local_domains) for r in rcpts)
    if has_external_rcpt and relay_enabled and relay_from and cfg.get("relay_preserve_reply_to", True):
        relay_doms = {d.lower() for d in (cfg.get("relay_domains") or [])}
        goes_to_relay = cfg.get("relay_mode") == "all" or any(
            ("@" in r and r.rsplit("@", 1)[-1] in relay_doms) for r in rcpts
        )
        # Also prepare X-Orig-Reply-To if relay_as_fallback is active, in case a 4xx triggers fallback to extrelay!
        fallback_possible = bool(cfg.get("relay_as_fallback", True))
        if (goes_to_relay or fallback_possible) and orig_domain in local_domains and orig_sender != relay_from:
            preferred_reply = existing_reply_addr if EMAIL_RE.fullmatch(existing_reply_addr) else orig_sender
            if EMAIL_RE.fullmatch(preferred_reply) and preferred_reply != relay_from:
                add_orig_reply_to = f"<{preferred_reply}>"

    # 3. Pre-DKIM @swift.generated Message-ID normalization
    rewrite_swift = bool(cfg.get("rewrite_swift_msgid", True))
    swift_dom = (new_hdr_sender.rsplit("@", 1)[-1] if "@" in new_hdr_sender else "") or str(cfg.get("swift_msgid_domain") or "qnns.de")

    raw_lines = hdr_bytes.split(line_end)
    logical_headers = []
    for rl in raw_lines:
        if rl[:1] in (b" ", b"\t") and logical_headers:
            logical_headers[-1] += line_end + rl
        else:
            logical_headers.append(rl)

    out_headers = []
    replaced_from = False
    for hline in logical_headers:
        hname = hline.split(b":", 1)[0].strip().lower() if b":" in hline else b""
        if otp_rewritten and hname == b"from" and not replaced_from:
            out_headers.append(_format_rfc5322_from_header(disp_name, new_hdr_sender))
            replaced_from = True
        elif otp_rewritten and hname == b"sender":
            _, snd_addr = email.utils.parseaddr(hline.split(b":", 1)[1].decode("utf-8", "replace"))
            if str(snd_addr or "").strip().lower() == orig_sender:
                continue
            out_headers.append(hline)
        elif rewrite_swift and hname == b"message-id" and b"@swift.generated>" in hline.lower():
            patched_mid = re.sub(
                rb"<([^@>\s]+)@swift\.generated>",
                lambda m: b"<" + m.group(1) + b"@" + swift_dom.encode("ascii", "ignore") + b">",
                hline,
                flags=re.I,
            )
            out_headers.append(patched_mid)
        else:
            out_headers.append(hline)

    if add_reply_to and not existing_reply_addr:
        out_headers.append(f"Reply-To: {add_reply_to}".encode("ascii"))
    if add_orig_reply_to:
        out_headers.append(f"X-Orig-Reply-To: {add_orig_reply_to}".encode("ascii"))

    rebuilt = line_end.join(out_headers) + sep + body_bytes
    return rebuilt, new_mail_from, {
        "otp_rewritten": otp_rewritten,
        "new_sender": new_hdr_sender,
        "orig_sender": orig_sender,
        "reply_to_preserved": bool(add_reply_to or add_orig_reply_to),
    }


def _smtp_container_ip(force_refresh=False):
    now = time.monotonic()
    if not force_refresh and _SMTP_CONTAINER_IP_CACHE["ip"] and (now - _SMTP_CONTAINER_IP_CACHE["ts"] < 60.0):
        return _SMTP_CONTAINER_IP_CACHE["ip"]
    try:
        proc = subprocess.run(
            ["docker", "inspect", "-f", "{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}", "mailu-smtp-1"],
            capture_output=True, text=True, timeout=4,
        )
        ip = (proc.stdout or "").strip()
        if ip and _is_valid_ip(ip):
            _SMTP_CONTAINER_IP_CACHE["ip"] = ip
            _SMTP_CONTAINER_IP_CACHE["ts"] = now
            return ip
    except (OSError, subprocess.SubprocessError):
        pass
    return _SMTP_CONTAINER_IP_CACHE["ip"] or "127.0.0.1"


def reinject_to_postfix_10026(raw_bytes, mail_from, rcpts):
    last_exc = None
    for force in (False, True):
        smtp_ip = _smtp_container_ip(force_refresh=force)
        try:
            with smtplib.SMTP(smtp_ip, 10026, timeout=25) as client:
                client.ehlo("mail-control-guard.local")
                mail_opts = ["BODY=8BITMIME"] if client.has_extn("8bitmime") else []
                code, resp = client.mail(mail_from or "", mail_opts)
                if code >= 400:
                    raise smtplib.SMTPSenderRefused(code, resp, mail_from)
                accepted = 0
                for rcpt in rcpts:
                    rcode, rresp = client.rcpt(rcpt)
                    if rcode < 400:
                        accepted += 1
                    elif len(rcpts) == 1:
                        raise smtplib.SMTPRecipientsRefused({rcpt: (rcode, rresp)})
                if not accepted:
                    raise smtplib.SMTPDataError(451, b"No recipients accepted on 10026")
                dcode, dresp = client.data(raw_bytes)
                if dcode >= 400:
                    raise smtplib.SMTPDataError(dcode, dresp)
                return dresp.decode("utf-8", "replace") if isinstance(dresp, bytes) else str(dresp)
        except (OSError, smtplib.SMTPException) as exc:
            last_exc = exc
            continue
    raise last_exc or RuntimeError("Unable to connect to mailu-smtp-1:10026")


class _OutboundGuardSMTPHandler(socketserver.StreamRequestHandler):
    """Pre-DKIM Postfix content_filter listener on 172.20.0.1:18083.
    Rewrites *@qnns.de OTP/registration/password-reset senders to auth@qnns.de,
    preserves Reply-To across external relays, and re-injects into mailu-smtp-1:10026 for DKIM signing."""

    ADDR_IN_BRACKETS_RE = re.compile(r"<([^<>]*)>")

    @classmethod
    def _parse_smtp_addr(cls, raw_arg):
        m = cls.ADDR_IN_BRACKETS_RE.search(raw_arg)
        if m:
            return m.group(1).strip().lower()
        tok = raw_arg.strip().split()[0] if raw_arg.strip() else ""
        return tok.strip("<>").lower()

    def handle(self):
        self.connection.settimeout(45)
        self.wfile.write(b"220 mail-control-guard ESMTP\r\n")
        self.wfile.flush()
        mail_from = ""
        rcpts = []
        while True:
            raw = self.rfile.readline(65536)
            if not raw:
                break
            line = raw.decode("utf-8", "replace").rstrip("\r\n")
            upper = line.upper()
            if upper.startswith("EHLO"):
                self.wfile.write(
                    b"250-mail-control-guard\r\n"
                    b"250-SIZE 209715200\r\n"
                    b"250-8BITMIME\r\n"
                    b"250-SMTPUTF8\r\n"
                    b"250 PIPELINING\r\n"
                )
            elif upper.startswith("HELO"):
                self.wfile.write(b"250 mail-control-guard\r\n")
            elif upper.startswith("XFORWARD"):
                self.wfile.write(b"250 2.0.0 Ok\r\n")
            elif upper.startswith("MAIL FROM:"):
                mail_from = self._parse_smtp_addr(line.split(":", 1)[1])
                rcpts = []
                self.wfile.write(b"250 2.1.0 Ok\r\n")
            elif upper.startswith("RCPT TO:"):
                rcpt = self._parse_smtp_addr(line.split(":", 1)[1])
                if rcpt:
                    rcpts.append(rcpt)
                self.wfile.write(b"250 2.1.5 Ok\r\n")
            elif upper == "DATA":
                self.wfile.write(b"354 End data with <CR><LF>.<CR><LF>\r\n")
                self.wfile.flush()
                buf = bytearray()
                while True:
                    dline = self.rfile.readline(1048576)
                    if not dline:
                        break
                    if dline in {b".\r\n", b".\n"}:
                        break
                    if dline.startswith(b".."):
                        dline = dline[1:]
                    if len(buf) < MAX_REQUEST:
                        buf.extend(dline)
                try:
                    patched_bytes, patched_from, meta = transform_outbound_raw_message(
                        bytes(buf), mail_from=mail_from, rcpts=rcpts
                    )
                    reinject_to_postfix_10026(patched_bytes, patched_from, rcpts)
                    if meta.get("otp_rewritten"):
                        logging.info(
                            "Smart OTP sender rewrite: %s -> %s (rcpts=%s)",
                            meta.get("orig_sender"), meta.get("new_sender"), ",".join(rcpts[:3]),
                        )
                    self.wfile.write(b"250 2.0.0 Queued for DKIM signing and delivery\r\n")
                except smtplib.SMTPRecipientsRefused as exc:
                    logging.warning("Reinject 10026 recipient refused: %s", exc)
                    self.wfile.write(b"550 5.1.1 Recipient rejected\r\n")
                except Exception:
                    logging.exception("OutboundGuardSMTPHandler temporary error; deferring in Postfix")
                    self.wfile.write(b"451 4.3.0 Temporary guard error, try again later\r\n")
                mail_from = ""
                rcpts = []
            elif upper == "RSET":
                mail_from = ""
                rcpts = []
                self.wfile.write(b"250 2.0.0 Ok\r\n")
            elif upper == "NOOP":
                self.wfile.write(b"250 2.0.0 Ok\r\n")
            elif upper == "QUIT":
                self.wfile.write(b"221 2.0.0 Bye\r\n")
                self.wfile.flush()
                break
            else:
                self.wfile.write(b"502 5.5.2 Command not recognized\r\n")
            self.wfile.flush()


def start_outbound_guard_smtp_server():
    class _GuardTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
        allow_reuse_address = True
        daemon_threads = True

    srv = _GuardTCPServer((CONFIG.bind, CONFIG.guard_smtp_port), _OutboundGuardSMTPHandler)
    threading.Thread(target=srv.serve_forever, daemon=True, name="mail-outbound-guard-smtp").start()
    return srv


# --- Suppression List Management ---
def list_suppressed_recipients(query="", limit=500):
    SENT_INDEX._ensure_ready()
    q = str(query or "").strip().lower()
    db = SENT_INDEX._connect()
    try:
        if q:
            rows = db.execute(
                "SELECT email, reason, source, bounce_count, created_at, updated_at "
                "FROM suppressed_recipients WHERE INSTR(LOWER(email), ?) > 0 OR INSTR(LOWER(reason), ?) > 0 "
                "ORDER BY updated_at DESC LIMIT ?",
                (q, q, min(2000, max(1, int(limit)))),
            ).fetchall()
        else:
            rows = db.execute(
                "SELECT email, reason, source, bounce_count, created_at, updated_at "
                "FROM suppressed_recipients ORDER BY updated_at DESC LIMIT ?",
                (min(2000, max(1, int(limit))),),
            ).fetchall()
        total = db.execute("SELECT COUNT(*) FROM suppressed_recipients").fetchone()[0]
    finally:
        db.close()
    return {
        "total": total,
        "items": [
            {
                "email": r[0],
                "reason": r[1],
                "source": r[2],
                "bounce_count": r[3],
                "created_at": r[4],
                "updated_at": r[5],
            }
            for r in rows
        ],
    }


def is_recipient_suppressed(email_addr):
    norm = str(email_addr or "").strip().lower()
    if not norm:
        return None
    SENT_INDEX._ensure_ready()
    db = SENT_INDEX._connect()
    try:
        row = db.execute(
            "SELECT reason, source FROM suppressed_recipients WHERE email = ?",
            (norm,),
        ).fetchone()
    finally:
        db.close()
    if not row:
        return None
    return {"email": norm, "reason": row[0], "source": row[1]}


def add_suppressed_recipient(email_addr, reason="", source="manual", sync_postfix=True):
    norm = str(email_addr or "").strip().lower()
    if not EMAIL_RE.fullmatch(norm):
        raise ValueError(f"邮箱地址无效：{email_addr}")
    local_domains = _local_hosted_domains()
    if norm.rsplit("@", 1)[-1] in local_domains and source == "auto_bounce":
        return False
    now = time.time()
    reason_clean = re.sub(r"[\r\n]+", " ", str(reason or "").strip())[:300] or "手动加入退信拦截名单"
    source_clean = str(source or "manual").strip()[:32]
    SENT_INDEX._ensure_ready()
    with SENT_INDEX._lock:
        db = SENT_INDEX._connect()
        try:
            with db:
                db.execute(
                    """
                    INSERT INTO suppressed_recipients(email, reason, source, bounce_count, created_at, updated_at)
                    VALUES (?, ?, ?, 1, ?, ?)
                    ON CONFLICT(email) DO UPDATE SET
                        reason = excluded.reason,
                        source = CASE WHEN suppressed_recipients.source = 'manual' AND excluded.source = 'auto_bounce'
                                      THEN suppressed_recipients.source ELSE excluded.source END,
                        bounce_count = suppressed_recipients.bounce_count + 1,
                        updated_at = excluded.updated_at
                    """,
                    (norm, reason_clean, source_clean, now, now),
                )
        finally:
            db.close()
    if sync_postfix:
        sync_suppressed_pcre(reload_smtp=True)
    return True


def remove_suppressed_recipients(emails):
    if isinstance(emails, str):
        emails = [emails]
    if not isinstance(emails, list) or not emails:
        raise ValueError("请选择要移除的邮箱地址")
    cleaned = [str(e or "").strip().lower() for e in emails if str(e or "").strip()]
    if not cleaned:
        raise ValueError("请选择要移除的邮箱地址")
    SENT_INDEX._ensure_ready()
    with SENT_INDEX._lock:
        db = SENT_INDEX._connect()
        try:
            with db:
                ph = ",".join("?" for _ in cleaned)
                cur = db.execute(f"DELETE FROM suppressed_recipients WHERE email IN ({ph})", cleaned)
                deleted = cur.rowcount
        finally:
            db.close()
    sync_suppressed_pcre(reload_smtp=True)
    return {"deleted": deleted}


def _write_suppressed_pcre_file(cfg=None):
    cfg = cfg or deliverability_config()
    pdir = CONFIG.postfix_overrides_dir
    if not pdir.is_dir():
        return
    lines = ["# Managed by Mail Control Deliverability Guard"]
    if cfg.get("auto_suppress_bounces", True):
        local_domains = _local_hosted_domains()
        SENT_INDEX._ensure_ready()
        db = SENT_INDEX._connect()
        try:
            rows = db.execute("SELECT email, source FROM suppressed_recipients ORDER BY email").fetchall()
        finally:
            db.close()
        for addr, src in rows:
            addr = str(addr or "").strip().lower()
            if not EMAIL_RE.fullmatch(addr):
                continue
            if addr.rsplit("@", 1)[-1] in local_domains:
                continue
            escaped = re.escape(addr).replace("/", r"\/")
            tag = "unsubscribed" if src == "unsubscribe" else "hard-bounce"
            lines.append(f"/^{escaped}$/i discard:Suppressed recipient ({tag})")
    _atomic_write_text(pdir / "suppressed-rcpt.pcre", "\n".join(lines) + "\n", 0o644)


def sync_suppressed_pcre(reload_smtp=False):
    global _LAST_POSTFIX_RELOAD
    with DELIVERABILITY_LOCK:
        _write_suppressed_pcre_file()
    if reload_smtp:
        with _POSTFIX_RELOAD_LOCK:
            now = time.monotonic()
            if now - _LAST_POSTFIX_RELOAD >= 2.0:
                try:
                    subprocess.run(["docker", "exec", "mailu-smtp-1", "postfix", "reload"],
                                   capture_output=True, timeout=12)
                    _LAST_POSTFIX_RELOAD = time.monotonic()
                except (OSError, subprocess.SubprocessError):
                    pass


def apply_deliverability_config(cfg=None, live_apply=True):
    with DELIVERABILITY_LOCK:
        cfg = cfg or deliverability_config()
        pdir = CONFIG.postfix_overrides_dir
        if not pdir.is_dir():
            return cfg
        local_domains = _local_hosted_domains()

        # Provision auth@qnns.de (OTP dedicated sender) & dmarc@qnns.de (DMARC report receiver) aliases automatically
        otp_sender = str(cfg.get("otp_sender_email") or "auth@qnns.de").strip().lower()
        if cfg.get("otp_rewrite_enabled", True) and EMAIL_RE.fullmatch(otp_sender):
            otp_dom = otp_sender.rsplit("@", 1)[-1]
            dest = f"support@{otp_dom}" if f"support@{otp_dom}" in mailboxes() else "admin@qnns.de"
            _ensure_mailu_alias(otp_sender, dest, comment="验证码与账号安全专用发件地址")
        rua_addr = str(cfg.get("dmarc_rua_email") or "dmarc@qnns.de").strip().lower()
        if EMAIL_RE.fullmatch(rua_addr):
            _ensure_mailu_alias(rua_addr, "admin@qnns.de", comment="DMARC 聚合报表接收地址")

        # 1. Header cleanup map (outbound smtp_header_checks: DKIM-safe)
        cleanup_lines = [
            "# Managed by Mail Control Deliverability Guard",
            r"/^\s*X-Orig-Reply-To:/i IGNORE",
            r"/^\s*X-Mail-Guard-Processed:/i IGNORE",
        ]
        if cfg.get("strip_internal_headers", True):
            cleanup_lines.extend([
                r"/^\s*X-Spamd-Bar:/i IGNORE",
                r"/^\s*X-Spam-Level:/i IGNORE",
                r"/^\s*X-Mail-Control:\s*admin-api\s*$/i IGNORE",
            ])
        _atomic_write_text(pdir / "smtp-header-cleanup.pcre", "\n".join(cleanup_lines) + "\n", 0o644)

        # 1b. Pre-DKIM cleanup/outclean @swift.generated Message-ID rewrite
        rewrite_swift = bool(cfg.get("rewrite_swift_msgid", True))
        swift_dom = str(cfg.get("swift_msgid_domain") or "qnns.de").strip().lower() or "qnns.de"
        swift_rule = rf"/^Message-ID:\s*<([^@>\s]+)@swift\.generated>/i REPLACE Message-ID: <$1@{swift_dom}>"
        swift_lines = ["# Managed by Mail Control Deliverability Guard"]
        if rewrite_swift:
            swift_lines.append(swift_rule)
        _atomic_write_text(pdir / "swift-msgid.pcre", "\n".join(swift_lines) + "\n", 0o644)

        outclean_lines = [
            "# Managed by Mail Control Deliverability Guard (Mailu outclean + @swift.generated pre-DKIM fix)",
            r"/^\s*(Received|User-Agent|X-(Enigmail|Mailer|Originating-IP|Pgp-Agent)):/	IGNORE",
            r"/^\s*(Mime-Version:\s*[0-9\.]+)\s.+/  REPLACE $1",
        ]
        if rewrite_swift:
            outclean_lines.append(swift_rule)
        _atomic_write_text(pdir / "outclean-combined.pcre", "\n".join(outclean_lines) + "\n", 0o644)

        # Keep archive transport isolated from SASL and fallback relay
        _atomic_write_text(
            pdir / "sent-transport.pcre",
            "/^archive@sent-archive\\.local$/ archiver:[172.20.0.1]:18082\n",
            0o644,
        )

        # 1c. Dedicated external SMTP relay transport (465 SSL / 587 STARTTLS + Reply-To preservation)
        relay_enabled = bool(cfg.get("relay_enabled") and cfg.get("relay_host"))
        relay_port = int(cfg.get("relay_port") or 587)
        relay_from = str(cfg.get("relay_from") or "").strip().lower()
        relay_target = f"[{cfg['relay_host']}]:{relay_port}" if relay_enabled else ""
        preserve_reply_to = bool(cfg.get("relay_preserve_reply_to", True))
        use_fallback = bool(relay_enabled and cfg.get("relay_as_fallback", True) and cfg.get("relay_mode") != "all")

        ext_sender_lines = ["# Managed by Mail Control Deliverability Guard (extrelay local-sender-only rewrite)"]
        if relay_enabled and relay_from and EMAIL_RE.fullmatch(relay_from):
            rewrite_domains = set(local_domains)
            rf_dom = relay_from.rsplit("@", 1)[-1].lower()
            rewrite_domains.discard(rf_dom)
            if rewrite_domains:
                dom_alt = "|".join(re.escape(d) for d in sorted(rewrite_domains))
                ext_sender_lines.append(f"/@(?:{dom_alt})$/i {relay_from}")
        _atomic_write_text(pdir / "extrelay-sender.pcre", "\n".join(ext_sender_lines) + "\n", 0o644)

        ext_hdr_lines = [
            "# Managed by Mail Control Deliverability Guard (extrelay header cleanup & Reply-To restore)",
            r"/^\s*X-Mail-Guard-Processed:/i IGNORE",
        ]
        if cfg.get("strip_internal_headers", True):
            ext_hdr_lines.extend([
                r"/^\s*X-Spamd-Bar:/i IGNORE",
                r"/^\s*X-Spam-Level:/i IGNORE",
                r"/^\s*X-Mail-Control:\s*admin-api\s*$/i IGNORE",
            ])
        if relay_enabled and relay_from:
            ext_hdr_lines.append(r"/^\s*DKIM-Signature:/i IGNORE")
            if preserve_reply_to and EMAIL_RE.fullmatch(relay_from):
                rf_esc = re.escape(relay_from).replace("/", r"\/")
                ext_hdr_lines.append(rf"/^\s*Reply-To:.*{rf_esc}/i IGNORE")
                ext_hdr_lines.append(r"/^\s*X-Orig-Reply-To:\s*(.+)$/i REPLACE Reply-To: $1")
            else:
                ext_hdr_lines.append(r"/^\s*X-Orig-Reply-To:/i IGNORE")
        else:
            ext_hdr_lines.append(r"/^\s*X-Orig-Reply-To:/i IGNORE")
        _atomic_write_text(pdir / "extrelay-header-cleanup.pcre", "\n".join(ext_hdr_lines) + "\n", 0o644)

        # Build postfix.master custom service definitions
        use_guard = bool(
            cfg.get("otp_rewrite_enabled", True)
            or (relay_enabled and relay_from and preserve_reply_to)
        )
        # Use literal Postfix 3.x brace syntax without $ variables so Mailu /start.py double-quoted
        # os.system('postconf -Me "{}"') never strips $check_ratelimit on container restart!
        client_restr_opt = (
            "-o { smtpd_client_restrictions = "
            "check_sasl_access socketmap:unix:/tmp/podop.socket:senderrate, "
            "reject_unlisted_sender, reject_authenticated_sender_login_mismatch, permit }"
        )
        master_lines = []
        if use_guard:
            master_lines.append(
                "10025/inet = 10025 inet n - n - - smtpd "
                "-o smtpd_sasl_auth_enable=yes "
                "-o smtpd_discard_ehlo_keywords=pipelining,silent-discard "
                f"{client_restr_opt} "
                "-o smtpd_reject_unlisted_recipient=no "
                "-o cleanup_service_name=outclean "
                "-o smtpd_milters= "
                "-o receive_override_options=no_address_mappings "
                f"-o content_filter=mailguard:[172.20.0.1]:{CONFIG.guard_smtp_port}"
            )
        else:
            master_lines.append(
                "10025/inet = 10025 inet n - n - - smtpd "
                "-o smtpd_sasl_auth_enable=yes "
                "-o smtpd_discard_ehlo_keywords=pipelining,silent-discard "
                f"{client_restr_opt} "
                "-o smtpd_reject_unlisted_recipient=no "
                "-o cleanup_service_name=outclean"
            )

        master_lines.extend([
            "outclean/unix = outclean unix n - n - 0 cleanup "
            "-o header_checks=pcre:/overrides/outclean-combined.pcre -o nested_header_checks=",
            "mailguard/unix = mailguard unix - - n - 10 smtp "
            "-o syslog_name=postfix-guard "
            "-o disable_mime_output_conversion=yes "
            "-o smtp_generic_maps= "
            "-o smtp_header_checks= "
            "-o smtp_sasl_auth_enable=no "
            "-o smtp_tls_security_level=none "
            "-o smtp_fallback_relay=",
            "10026/inet = 10026 inet n - n - - smtpd "
            "-o syslog_name=postfix-reinject "
            "-o mynetworks=127.0.0.1/32,172.20.0.0/16 "
            "-o smtpd_client_restrictions=permit_mynetworks,reject "
            "-o smtpd_helo_restrictions= "
            "-o smtpd_sender_restrictions= "
            "-o smtpd_relay_restrictions=permit_mynetworks,reject "
            + (
                "-o { smtpd_recipient_restrictions = check_sender_access pcre:/overrides/relay-allowed-sender.pcre, permit_mynetworks, reject } "
                if (relay_enabled and bool(cfg.get("relay_allowed_sender_domains")))
                else "-o smtpd_recipient_restrictions=permit_mynetworks,reject "
            ) +
            "-o smtpd_sasl_auth_enable=no "
            "-o cleanup_service_name=outclean "
            "-o content_filter= "
            "-o smtpd_milters=inet:antispam:11332",
            "archiver/unix = archiver unix - - n - 4 smtp "
            "-o syslog_name=postfix-archive "
            "-o smtp_tls_security_level=none "
            "-o smtp_sasl_auth_enable=no "
            "-o smtp_generic_maps= "
            "-o smtp_header_checks= "
            "-o smtp_fallback_relay=",
        ])

        extrelay_opts = [
            "-o syslog_name=postfix-extrelay",
            "-o smtp_tls_security_level=encrypt",
            "-o smtp_tls_wrappermode=" + ("yes" if relay_port == 465 else "no"),
            "-o smtp_header_checks=pcre:/overrides/extrelay-header-cleanup.pcre",
            "-o smtp_fallback_relay=",
        ]
        if relay_enabled and relay_from:
            extrelay_opts.append("-o smtp_generic_maps=pcre:/overrides/extrelay-sender.pcre")
        else:
            extrelay_opts.append("-o smtp_generic_maps=")
        master_lines.append("extrelay/unix = extrelay unix - - n - - smtp " + " ".join(extrelay_opts))

        relay_allowed_senders = [str(x).strip().lower() for x in (cfg.get("relay_allowed_sender_domains") or []) if str(x).strip()]
        tx_only_relay = bool(relay_enabled and relay_allowed_senders)
        sender_pcre_lines = ["# Managed by Mail Control Deliverability Guard (tx-only relay sender whitelist)"]
        rcpt_pcre_lines = ["# Managed by Mail Control Deliverability Guard (tx-only relay target domains)"]
        fb_pcre_lines = ["# Managed by Mail Control Deliverability Guard (tx-only 4xx fallback whitelist)"]
        if tx_only_relay:
            s_alt = "|".join(re.escape(d) for d in sorted(set(relay_allowed_senders)))
            sender_pcre_lines.append(f"/@(?:{s_alt})$/i tx_extrelay_check")
            if cfg.get("relay_mode") == "all":
                rcpt_pcre_lines.append(f"/./ FILTER extrelay:{relay_target}")
            else:
                for dom in cfg.get("relay_domains", []):
                    d_esc = re.escape(str(dom).strip().lower()).replace("/", r"\/")
                    if d_esc:
                        rcpt_pcre_lines.append(f"/@{d_esc}$/i FILTER extrelay:{relay_target}")
            fb_pcre_lines.append(f"/@(?:{s_alt})$/i FILTER extrelay:{relay_target}")
            fb_pcre_lines.append("/./ 450 4.7.1 Bulk sender bypasses external relay")
        _atomic_write_text(pdir / "relay-allowed-sender.pcre", "\n".join(sender_pcre_lines) + "\n", 0o644)
        _atomic_write_text(pdir / "relay-allowed-rcpt.pcre", "\n".join(rcpt_pcre_lines) + "\n", 0o644)
        _atomic_write_text(pdir / "relay-fallback-sender.pcre", "\n".join(fb_pcre_lines) + "\n", 0o644)

        if use_fallback:
            if tx_only_relay:
                master_lines.append(
                    "10027/inet = 10027 inet n - n - - smtpd "
                    "-o syslog_name=postfix-fallback "
                    "-o mynetworks=127.0.0.1/32,172.20.0.0/16 "
                    "-o smtpd_client_restrictions=permit_mynetworks,reject "
                    "-o smtpd_helo_restrictions= "
                    "-o smtpd_sender_restrictions= "
                    "-o smtpd_relay_restrictions=permit_mynetworks,reject "
                    "-o { smtpd_recipient_restrictions = check_sender_access pcre:/overrides/relay-fallback-sender.pcre, permit_mynetworks, reject } "
                    "-o smtpd_sasl_auth_enable=no "
                    "-o smtpd_milters= "
                    "-o receive_override_options=no_address_mappings "
                    "-o content_filter="
                )
            else:
                master_lines.append(
                    "10027/inet = 10027 inet n - n - - smtpd "
                    "-o syslog_name=postfix-fallback "
                    "-o mynetworks=127.0.0.1/32,172.20.0.0/16 "
                    "-o smtpd_client_restrictions=permit_mynetworks,reject "
                    "-o smtpd_helo_restrictions= "
                    "-o smtpd_sender_restrictions= "
                    "-o smtpd_relay_restrictions=permit_mynetworks,reject "
                    "-o smtpd_recipient_restrictions=permit_mynetworks,reject "
                    "-o smtpd_sasl_auth_enable=no "
                    "-o smtpd_milters= "
                    "-o receive_override_options=no_address_mappings "
                    f"-o content_filter=extrelay:{relay_target}"
                )

        _atomic_write_text(pdir / "postfix.master", "\n".join(master_lines) + "\n", 0o644)

        # 2. Suppressed recipients map
        _write_suppressed_pcre_file(cfg)

        # 3. Domain transport routing map (extrelay -> turtle -> polite)
        transport_lines = ["# Managed by Mail Control Deliverability Guard"]
        assigned = set(local_domains)

        if relay_enabled and cfg.get("relay_mode") == "domains" and not tx_only_relay:
            for dom in cfg.get("relay_domains", []):
                if dom in assigned:
                    continue
                assigned.add(dom)
                esc = re.escape(dom).replace("/", r"\/")
                transport_lines.append(f"/@{esc}$/i extrelay:{relay_target}")

        if cfg.get("rate_limit_enabled", True) and not (relay_enabled and cfg.get("relay_mode") == "all"):
            for dom in cfg.get("turtle_domains", []):
                if dom in assigned:
                    continue
                assigned.add(dom)
                esc = re.escape(dom).replace("/", r"\/")
                transport_lines.append(f"/@{esc}$/i turtle:")
            for dom in cfg.get("polite_domains", []):
                if dom in assigned:
                    continue
                assigned.add(dom)
                esc = re.escape(dom).replace("/", r"\/")
                transport_lines.append(f"/@{esc}$/i polite:")

        _atomic_write_text(pdir / "deliverability-transport.pcre", "\n".join(transport_lines) + "\n", 0o644)

        # 4. Optional SASL map for external relay
        sasl_map_path = pdir / "relay_sasl.map"
        use_sasl = bool(relay_enabled and cfg.get("relay_user"))
        if use_sasl:
            sasl_line = f"{relay_target} {cfg['relay_user']}:{cfg.get('relay_password', '')}\n"
            _atomic_write_text(sasl_map_path, sasl_line, 0o600)
        else:
            try:
                sasl_map_path.unlink(missing_ok=True)
            except OSError:
                pass

        # 5. Build postfix.cf preserving Mailu / workbench core overrides
        msg_limit = upload_policy().get("message_mb", 200) * 1024 * 1024
        msg_limit = max(msg_limit, 209715200)
        inet_proto = "ipv4" if cfg.get("ipv4_only", True) else "all"
        addr_pref = "ipv4" if cfg.get("ipv4_only", True) else "any"
        header_checks_val = "pcre:/overrides/smtp-header-cleanup.pcre"
        inbound_header_checks = "pcre:/overrides/swift-msgid.pcre" if rewrite_swift else ""
        default_transport_val = f"extrelay:{relay_target}" if (relay_enabled and cfg.get("relay_mode") == "all") else "smtp"
        fallback_val = "[127.0.0.1]:10027" if use_fallback else ""

        cf_pairs = [
            ("virtual_alias_maps", "socketmap:unix:/overrides/mailu-domain-copy.sock:domaincopy, socketmap:unix:/tmp/podop.socket:alias"),
            ("message_size_limit", str(msg_limit)),
            ("sender_bcc_maps", "pcre:/overrides/sent-bcc.pcre"),
            ("transport_maps", "pcre:/overrides/sent-transport.pcre, pcre:/overrides/suppressed-rcpt.pcre, pcre:/overrides/deliverability-transport.pcre, lmdb:/etc/postfix/transport.map, socketmap:unix:/tmp/podop.socket:transport"),
            ("inet_protocols", inet_proto),
            ("smtp_address_preference", addr_pref),
            ("header_checks", inbound_header_checks),
            ("smtp_header_checks", header_checks_val),
            ("smtp_fallback_relay", fallback_val),
            ("turtle_destination_concurrency_limit", str(int(cfg.get("turtle_concurrency", 1)))),
            ("turtle_destination_rate_delay", f"{int(cfg.get('turtle_rate_delay_sec', 12))}s"),
            ("turtle_destination_recipient_limit", "1"),
            ("polite_destination_concurrency_limit", str(int(cfg.get("polite_concurrency", 2)))),
            ("polite_destination_rate_delay", f"{int(cfg.get('polite_rate_delay_sec', 3))}s"),
            ("polite_destination_recipient_limit", "5"),
            ("relayhost", ""),
            ("default_transport", "smtp" if tx_only_relay else default_transport_val),
            ("smtpd_restriction_classes", "tx_extrelay_check" if tx_only_relay else ""),
            ("tx_extrelay_check", "check_recipient_access pcre:/overrides/relay-allowed-rcpt.pcre, permit" if tx_only_relay else ""),
        ]
        if use_sasl:
            cf_pairs.extend([
                ("smtp_sasl_auth_enable", "yes"),
                ("smtp_sasl_password_maps", "lmdb:/etc/postfix/relay_sasl.map"),
                ("smtp_sasl_security_options", "noanonymous"),
                ("smtp_sasl_tls_security_options", "noanonymous"),
            ])
        else:
            cf_pairs.extend([
                ("smtp_sasl_auth_enable", "no"),
                ("smtp_sasl_password_maps", ""),
            ])

        cf_text = "\n".join(f"{k} = {v}" for k, v in cf_pairs) + "\n"
        _atomic_write_text(pdir / "postfix.cf", cf_text, 0o644)

        if live_apply:
            _apply_postfix_live(cf_pairs, use_sasl, inet_proto, master_lines, remove_fallback=not use_fallback)
        return cfg


def _apply_postfix_live(cf_pairs, use_sasl, desired_inet_proto, master_lines=None, remove_fallback=False):
    try:
        cur_proto_proc = subprocess.run(
            ["docker", "exec", "mailu-smtp-1", "postconf", "-h", "inet_protocols"],
            capture_output=True, text=True, timeout=10,
        )
        cur_proto = (cur_proto_proc.stdout or "").strip() if cur_proto_proc.returncode == 0 else desired_inet_proto
    except (OSError, subprocess.SubprocessError):
        return

    if use_sasl:
        subprocess.run(
            [
                "docker", "exec", "mailu-smtp-1", "sh", "-c",
                "cp /overrides/relay_sasl.map /etc/postfix/relay_sasl.map && "
                "chmod 600 /etc/postfix/relay_sasl.map && "
                "postmap /etc/postfix/relay_sasl.map && "
                "rm -f /etc/postfix/relay_sasl.map",
            ],
            capture_output=True, timeout=15,
        )
    else:
        subprocess.run(
            ["docker", "exec", "mailu-smtp-1", "rm", "-f", "/etc/postfix/relay_sasl.map", "/etc/postfix/relay_sasl.map.lmdb"],
            capture_output=True, timeout=10,
        )

    postconf_args = ["docker", "exec", "mailu-smtp-1", "postconf", "-e"] + [f"{k}={v}" for k, v in cf_pairs]
    subprocess.run(postconf_args, capture_output=True, timeout=15)
    for mline in (master_lines or []):
        subprocess.run(
            ["docker", "exec", "mailu-smtp-1", "postconf", "-Me", mline.replace(" = ", "=", 1)],
            capture_output=True, timeout=15,
        )
    if remove_fallback:
        subprocess.run(
            ["docker", "exec", "mailu-smtp-1", "postconf", "-MX", "10027/inet"],
            capture_output=True, timeout=10,
        )

    if cur_proto and cur_proto != desired_inet_proto:
        subprocess.run(["docker", "restart", "mailu-smtp-1"], capture_output=True, timeout=30)
        _SMTP_CONTAINER_IP_CACHE["ts"] = 0.0
    else:
        subprocess.run(["docker", "exec", "mailu-smtp-1", "postfix", "reload"], capture_output=True, timeout=15)


def save_deliverability_config(payload):
    with DELIVERABILITY_LOCK:
        current = deliverability_config(mask_secret=False)
        validated = _validate_deliverability_payload(payload, current)
        _atomic_write_text(
            CONFIG.deliverability_path,
            json.dumps(validated, ensure_ascii=False, indent=2) + "\n",
            0o600,
        )
        apply_deliverability_config(validated, live_apply=True)
        _HEALTH_REPORT_CACHE["ts"] = 0.0
        return deliverability_config(mask_secret=True)


def test_external_relay(payload):
    current = deliverability_config(mask_secret=False)
    merged = dict(current)
    if isinstance(payload, dict):
        for k in ("relay_host", "relay_port", "relay_user", "relay_password", "relay_from"):
            if k in payload and not (k == "relay_password" and payload[k] == "********"):
                merged[k] = payload[k]
    host = str(merged.get("relay_host") or "").strip().strip("[]")
    port = int(merged.get("relay_port") or 587)
    user = str(merged.get("relay_user") or "").strip()
    password = str(merged.get("relay_password") or "")
    relay_from = str(merged.get("relay_from") or "").strip().lower()
    if not host:
        raise ValueError("请先填写外部 SMTP 主机地址")
    t0 = time.monotonic()
    try:
        if port == 465:
            client = smtplib.SMTP_SSL(host, port, timeout=12)
        else:
            client = smtplib.SMTP(host, port, timeout=12)
        with client:
            code, banner = client.ehlo()
            tls_used = port == 465
            if port != 465 and client.has_extn("starttls"):
                client.starttls()
                client.ehlo()
                tls_used = True
            auth_ok = False
            if user:
                client.login(user, password)
                auth_ok = True
            if relay_from and EMAIL_RE.fullmatch(relay_from):
                mcode, mmsg = client.mail(relay_from)
                if mcode >= 400:
                    raise ValueError(f"中继发件人 {relay_from} 被对端拒绝 ({mcode} {mmsg.decode('utf-8','replace') if isinstance(mmsg,bytes) else mmsg})")
                client.rset()
            else:
                client.noop()
    except Exception as exc:
        raise ValueError(f"连接或认证失败：{exc}") from exc
    latency_ms = round((time.monotonic() - t0) * 1000, 1)
    return {
        "ok": True,
        "host": host,
        "port": port,
        "tls": tls_used,
        "authenticated": auth_ok,
        "latency_ms": latency_ms,
        "banner": banner.decode("utf-8", "replace")[:200] if isinstance(banner, bytes) else str(banner)[:200],
    }


# --- DMARC Aggregate Report (RUA) Parser & Analytics ---
def _ensure_dmarc_schema(db):
    db.executescript(
        """
        CREATE TABLE IF NOT EXISTS dmarc_parsed_files (
            file_key TEXT PRIMARY KEY,
            mtime REAL NOT NULL DEFAULT 0,
            parsed_at REAL NOT NULL DEFAULT 0
        );
        CREATE TABLE IF NOT EXISTS dmarc_reports (
            report_uid TEXT PRIMARY KEY,
            org_name TEXT NOT NULL DEFAULT '',
            org_email TEXT NOT NULL DEFAULT '',
            report_id TEXT NOT NULL DEFAULT '',
            domain TEXT NOT NULL DEFAULT '',
            date_begin INTEGER NOT NULL DEFAULT 0,
            date_end INTEGER NOT NULL DEFAULT 0,
            policy_p TEXT NOT NULL DEFAULT '',
            policy_adkim TEXT NOT NULL DEFAULT '',
            policy_aspf TEXT NOT NULL DEFAULT '',
            total_count INTEGER NOT NULL DEFAULT 0,
            pass_count INTEGER NOT NULL DEFAULT 0,
            dkim_pass_count INTEGER NOT NULL DEFAULT 0,
            spf_pass_count INTEGER NOT NULL DEFAULT 0,
            quarantine_count INTEGER NOT NULL DEFAULT 0,
            reject_count INTEGER NOT NULL DEFAULT 0,
            received_at REAL NOT NULL DEFAULT 0
        );
        CREATE TABLE IF NOT EXISTS dmarc_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            report_uid TEXT NOT NULL,
            domain TEXT NOT NULL DEFAULT '',
            org_name TEXT NOT NULL DEFAULT '',
            date_end INTEGER NOT NULL DEFAULT 0,
            source_ip TEXT NOT NULL DEFAULT '',
            msg_count INTEGER NOT NULL DEFAULT 0,
            disposition TEXT NOT NULL DEFAULT 'none',
            dkim_eval TEXT NOT NULL DEFAULT '',
            spf_eval TEXT NOT NULL DEFAULT '',
            header_from TEXT NOT NULL DEFAULT '',
            envelope_from TEXT NOT NULL DEFAULT '',
            dkim_domain TEXT NOT NULL DEFAULT '',
            spf_domain TEXT NOT NULL DEFAULT ''
        );
        CREATE INDEX IF NOT EXISTS idx_dmarc_reports_end ON dmarc_reports(date_end DESC);
        CREATE INDEX IF NOT EXISTS idx_dmarc_records_end ON dmarc_records(date_end DESC);
        CREATE INDEX IF NOT EXISTS idx_dmarc_records_uid ON dmarc_records(report_uid);
        """
    )


def _xml_strip_ns(elem):
    for el in elem.iter():
        if isinstance(el.tag, str) and "}" in el.tag:
            el.tag = el.tag.split("}", 1)[1]
    return elem


def _xml_text(parent, path, default=""):
    if parent is None:
        return default
    node = parent.find(path)
    if node is None or node.text is None:
        return default
    return node.text.strip()


def _parse_dmarc_xml_bytes(xml_bytes, received_at=0.0):
    if not xml_bytes or len(xml_bytes) > 12 * 1024 * 1024:
        return None
    root = _xml_strip_ns(_ET.fromstring(xml_bytes))
    if root.tag.lower() != "feedback":
        return None
    meta = root.find("report_metadata")
    pol = root.find("policy_published")
    org_name = _xml_text(meta, "org_name") or "Unknown"
    org_email = _xml_text(meta, "email")
    report_id = _xml_text(meta, "report_id")
    domain = _xml_text(pol, "domain").lower()
    if not domain or not report_id:
        return None
    try:
        date_begin = int(float(_xml_text(meta, "date_range/begin", "0") or 0))
    except ValueError:
        date_begin = 0
    try:
        date_end = int(float(_xml_text(meta, "date_range/end", "0") or 0))
    except ValueError:
        date_end = int(received_at or time.time())
    if not date_end:
        date_end = int(received_at or time.time())

    policy_p = _xml_text(pol, "p").lower()
    policy_adkim = _xml_text(pol, "adkim").lower()
    policy_aspf = _xml_text(pol, "aspf").lower()
    report_uid = f"{org_name.lower()}|{domain}|{report_id}"

    records = []
    total_cnt = pass_cnt = dkim_pass_cnt = spf_pass_cnt = quar_cnt = rej_cnt = 0

    for rec in root.findall("record"):
        row = rec.find("row")
        pe = row.find("policy_evaluated") if row is not None else None
        ident = rec.find("identifiers")
        auth = rec.find("auth_results")
        source_ip = _xml_text(row, "source_ip")
        try:
            cnt = max(0, int(_xml_text(row, "count", "1") or 1))
        except ValueError:
            cnt = 1
        disp = _xml_text(pe, "disposition", "none").lower()
        dkim_ev = _xml_text(pe, "dkim", "fail").lower()
        spf_ev = _xml_text(pe, "spf", "fail").lower()
        header_from = _xml_text(ident, "header_from", domain).lower()
        env_from = _xml_text(ident, "envelope_from", "").lower()
        dkim_dom = _xml_text(auth, "dkim/domain", "").lower()
        spf_dom = _xml_text(auth, "spf/domain", "").lower()

        total_cnt += cnt
        if dkim_ev == "pass":
            dkim_pass_cnt += cnt
        if spf_ev == "pass":
            spf_pass_cnt += cnt
        if dkim_ev == "pass" or spf_ev == "pass":
            pass_cnt += cnt
        if disp == "quarantine":
            quar_cnt += cnt
        elif disp == "reject":
            rej_cnt += cnt

        records.append({
            "source_ip": source_ip,
            "msg_count": cnt,
            "disposition": disp,
            "dkim_eval": dkim_ev,
            "spf_eval": spf_ev,
            "header_from": header_from,
            "envelope_from": env_from,
            "dkim_domain": dkim_dom,
            "spf_domain": spf_dom,
        })

    return {
        "report_uid": report_uid,
        "org_name": org_name,
        "org_email": org_email,
        "report_id": report_id,
        "domain": domain,
        "date_begin": date_begin,
        "date_end": date_end,
        "policy_p": policy_p,
        "policy_adkim": policy_adkim,
        "policy_aspf": policy_aspf,
        "total_count": total_cnt,
        "pass_count": pass_cnt,
        "dkim_pass_count": dkim_pass_cnt,
        "spf_pass_count": spf_pass_cnt,
        "quarantine_count": quar_cnt,
        "reject_count": rej_cnt,
        "received_at": float(received_at or date_end),
        "records": records,
    }


def _extract_dmarc_xml_blobs_from_eml(fpath):
    blobs = []
    try:
        raw = fpath.read_bytes()
        if len(raw) > 25 * 1024 * 1024:
            return blobs
        msg = email.message_from_bytes(raw)
        for part in msg.walk():
            fn = str(part.get_filename() or "").strip().lower()
            ctype = str(part.get_content_type() or "").lower()
            is_cand = (
                fn.endswith((".xml", ".xml.gz", ".gz", ".zip"))
                or ctype in {"application/gzip", "application/x-gzip", "application/zip", "text/xml", "application/xml"}
            )
            if not is_cand:
                continue
            payload = part.get_payload(decode=True)
            if not payload or len(payload) > 12 * 1024 * 1024:
                continue
            if fn.endswith((".xml.gz", ".gz")) or ctype in {"application/gzip", "application/x-gzip"} or payload[:2] == b"\x1f\x8b":
                try:
                    blobs.append(_gzip.decompress(payload)[:12 * 1024 * 1024])
                except OSError:
                    pass
            elif fn.endswith(".zip") or ctype == "application/zip" or payload[:4] == b"PK\x03\x04":
                try:
                    with _zipfile.ZipFile(io.BytesIO(payload)) as zf:
                        for zinfo in zf.infolist()[:10]:
                            if zinfo.file_size <= 12 * 1024 * 1024 and zinfo.filename.lower().endswith(".xml"):
                                blobs.append(zf.read(zinfo.filename))
                except (_zipfile.BadZipFile, OSError):
                    pass
            elif fn.endswith(".xml") or b"<feedback" in payload[:1024]:
                blobs.append(payload)
    except Exception:
        pass
    return blobs


def sync_dmarc_reports(force=False):
    global _LAST_DMARC_SYNC
    now = time.monotonic()
    if not force and (now - _LAST_DMARC_SYNC < 45.0):
        return 0
    with _DMARC_SYNC_LOCK:
        now = time.monotonic()
        if not force and (now - _LAST_DMARC_SYNC < 45.0):
            return 0
        SENT_INDEX._ensure_ready()
        with SENT_INDEX._lock:
            db = SENT_INDEX._connect()
            try:
                _ensure_dmarc_schema(db)
                known = dict(db.execute("SELECT file_key, mtime FROM dmarc_parsed_files").fetchall())
            finally:
                db.close()

        candidate_files = []
        seen_paths = set()
        cfg = deliverability_config()
        scan_boxes = {"admin@qnns.de", str(cfg.get("dmarc_rua_email") or "dmarc@qnns.de").lower()}
        for d in _local_hosted_domains():
            scan_boxes.add(f"admin@{d}")
            scan_boxes.add(f"dmarc@{d}")
            scan_boxes.add(f"postmaster@{d}")

        if CONFIG.mail_root.is_dir():
            for box in sorted(scan_boxes):
                bdir = CONFIG.mail_root / box
                if not bdir.is_dir():
                    continue
                for p in bdir.rglob("*"):
                    if p.is_file() and p.parent.name in {"cur", "new"}:
                        try:
                            rel = str(p.relative_to(CONFIG.mail_root))
                        except ValueError:
                            continue
                        if rel not in seen_paths:
                            seen_paths.add(rel)
                            candidate_files.append((rel, p))

        # Also check global mail_index.db for any DMARC report landed in other mailboxes
        if CONFIG.index_db_path.is_file():
            try:
                idb = sqlite3.connect(CONFIG.index_db_path, timeout=3)
                try:
                    rows = idb.execute(
                        "SELECT mailbox, relpath FROM messages "
                        "WHERE has_attachments = 1 AND (LOWER(subject) LIKE '%report domain%' OR LOWER(subject) LIKE '%dmarc%' OR LOWER(from_addr) LIKE '%dmarc%')"
                    ).fetchall()
                finally:
                    idb.close()
                for mbox, rpath in rows:
                    rel = f"{mbox}/{rpath}"
                    p = CONFIG.mail_root / mbox / rpath
                    if rel not in seen_paths and p.is_file():
                        seen_paths.add(rel)
                        candidate_files.append((rel, p))
            except sqlite3.Error:
                pass

        parsed_reports = []
        touched_files = []
        ts_now = time.time()
        for fkey, fpath in candidate_files:
            try:
                mtime = fpath.stat().st_mtime
            except OSError:
                continue
            if not force and fkey in known and abs(float(known[fkey]) - mtime) < 0.01:
                continue
            touched_files.append((fkey, mtime, ts_now))
            for xml_blob in _extract_dmarc_xml_blobs_from_eml(fpath):
                try:
                    rep = _parse_dmarc_xml_bytes(xml_blob, received_at=mtime)
                    if rep:
                        parsed_reports.append(rep)
                except Exception:
                    continue

        inserted_count = 0
        if touched_files or parsed_reports:
            with SENT_INDEX._lock:
                db = SENT_INDEX._connect()
                try:
                    _ensure_dmarc_schema(db)
                    with db:
                        for fkey, mtime, p_at in touched_files:
                            db.execute(
                                "INSERT OR REPLACE INTO dmarc_parsed_files(file_key, mtime, parsed_at) VALUES (?, ?, ?)",
                                (fkey, mtime, p_at),
                            )
                        for rep in parsed_reports:
                            cur = db.execute(
                                """
                                INSERT OR IGNORE INTO dmarc_reports(
                                    report_uid, org_name, org_email, report_id, domain,
                                    date_begin, date_end, policy_p, policy_adkim, policy_aspf,
                                    total_count, pass_count, dkim_pass_count, spf_pass_count,
                                    quarantine_count, reject_count, received_at
                                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                                """,
                                (
                                    rep["report_uid"], rep["org_name"], rep["org_email"], rep["report_id"], rep["domain"],
                                    rep["date_begin"], rep["date_end"], rep["policy_p"], rep["policy_adkim"], rep["policy_aspf"],
                                    rep["total_count"], rep["pass_count"], rep["dkim_pass_count"], rep["spf_pass_count"],
                                    rep["quarantine_count"], rep["reject_count"], rep["received_at"],
                                ),
                            )
                            if cur.rowcount:
                                inserted_count += 1
                                for ritem in rep["records"]:
                                    db.execute(
                                        """
                                        INSERT INTO dmarc_records(
                                            report_uid, domain, org_name, date_end, source_ip, msg_count,
                                            disposition, dkim_eval, spf_eval, header_from, envelope_from,
                                            dkim_domain, spf_domain
                                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                                        """,
                                        (
                                            rep["report_uid"], rep["domain"], rep["org_name"], rep["date_end"],
                                            ritem["source_ip"], ritem["msg_count"], ritem["disposition"],
                                            ritem["dkim_eval"], ritem["spf_eval"], ritem["header_from"],
                                            ritem["envelope_from"], ritem["dkim_domain"], ritem["spf_domain"],
                                        ),
                                    )
                finally:
                    db.close()

        _LAST_DMARC_SYNC = time.monotonic()
        return inserted_count


def get_dmarc_analytics(days=30, domain_filter="", force_sync=False):
    sync_dmarc_reports(force=force_sync)
    cfg = deliverability_config(mask_secret=True)
    days_clamped = min(365, max(1, int(days or 30)))
    cutoff = int(time.time() - days_clamped * 86400)
    dom_q = str(domain_filter or "").strip().lower()
    outbound_ip = _detect_outbound_ipv4()

    SENT_INDEX._ensure_ready()
    db = SENT_INDEX._connect()
    try:
        _ensure_dmarc_schema(db)
        where = "WHERE date_end >= ?"
        params = [cutoff]
        if dom_q:
            where += " AND domain = ?"
            params.append(dom_q)

        sum_row = db.execute(
            f"""
            SELECT
                COUNT(*),
                COALESCE(SUM(total_count), 0),
                COALESCE(SUM(pass_count), 0),
                COALESCE(SUM(dkim_pass_count), 0),
                COALESCE(SUM(spf_pass_count), 0),
                COALESCE(SUM(quarantine_count), 0),
                COALESCE(SUM(reject_count), 0)
            FROM dmarc_reports {where}
            """,
            params,
        ).fetchone()

        org_rows = db.execute(
            f"""
            SELECT org_name, COUNT(*), SUM(total_count), SUM(pass_count), SUM(quarantine_count + reject_count)
            FROM dmarc_reports {where}
            GROUP BY org_name ORDER BY SUM(total_count) DESC LIMIT 12
            """,
            params,
        ).fetchall()

        dom_rows = db.execute(
            f"""
            SELECT domain, COUNT(*), SUM(total_count), SUM(pass_count), SUM(dkim_pass_count), SUM(spf_pass_count), SUM(quarantine_count + reject_count)
            FROM dmarc_reports {where}
            GROUP BY domain ORDER BY SUM(total_count) DESC
            """,
            params,
        ).fetchall()

        rec_rows = db.execute(
            f"""
            SELECT date_end, org_name, domain, source_ip, msg_count, disposition, dkim_eval, spf_eval, header_from, dkim_domain, spf_domain
            FROM dmarc_records {where}
            ORDER BY date_end DESC, id DESC LIMIT 120
            """,
            params,
        ).fetchall()

        all_domains = [r[0] for r in db.execute("SELECT DISTINCT domain FROM dmarc_reports ORDER BY domain").fetchall()]
    finally:
        db.close()

    reports_cnt = int(sum_row[0] or 0)
    total_msgs = int(sum_row[1] or 0)
    pass_msgs = int(sum_row[2] or 0)
    dkim_msgs = int(sum_row[3] or 0)
    spf_msgs = int(sum_row[4] or 0)
    quar_msgs = int(sum_row[5] or 0)
    rej_msgs = int(sum_row[6] or 0)

    def _pct(num, den):
        return round(num * 100.0 / den, 1) if den > 0 else 100.0

    # Separate authorized vs spoofed counts so third-party spoofing attempts blocked by p=reject are transparent
    own_total = own_pass = spoof_blocked = 0
    records_out = []
    for (dend, org, dom, sip, cnt, disp, dkim_e, spf_e, hfrom, dkim_d, spf_d) in rec_rows:
        is_self_ip = bool(outbound_ip and sip == outbound_ip)
        is_auth = is_self_ip or dkim_e == "pass" or spf_e == "pass"
        if is_auth:
            source_tag = "本机直发 IP" if is_self_ip else "授权中继 / 转发"
            own_total += cnt
            if dkim_e == "pass" or spf_e == "pass":
                own_pass += cnt
        else:
            source_tag = "外部伪造源 (已拦截)" if disp in {"reject", "quarantine"} else "未对齐发信源"
            if disp in {"reject", "quarantine"}:
                spoof_blocked += cnt
        records_out.append({
            "date_end": dend,
            "org_name": org,
            "domain": dom,
            "source_ip": sip,
            "source_tag": source_tag,
            "is_authorized": is_auth,
            "count": cnt,
            "disposition": disp,
            "dkim": dkim_e,
            "spf": spf_e,
            "header_from": hfrom,
            "dkim_domain": dkim_d,
            "spf_domain": spf_d,
        })

    rua_email = str(cfg.get("dmarc_rua_email") or "dmarc@qnns.de")
    effective_pass_rate = _pct(own_pass, own_total) if own_total > 0 else _pct(pass_msgs, total_msgs)
    return {
        "days": days_clamped,
        "outbound_ipv4": outbound_ip,
        "rua_email": rua_email,
        "recommended_txt": f"v=DMARC1; p=reject; rua=mailto:{rua_email}; adkim=r; aspf=r",
        "available_domains": sorted(set(all_domains) | _local_hosted_domains()),
        "summary": {
            "reports": reports_cnt,
            "total_messages": total_msgs,
            "pass_messages": pass_msgs,
            "own_total": own_total,
            "own_pass": own_pass,
            "own_pass_rate": effective_pass_rate,
            "pass_rate": _pct(pass_msgs, total_msgs),
            "dkim_pass_rate": _pct(dkim_msgs, own_total if own_total >= dkim_msgs and own_total > 0 else total_msgs),
            "spf_pass_rate": _pct(spf_msgs, own_total if own_total >= spf_msgs and own_total > 0 else total_msgs),
            "quarantined": quar_msgs,
            "rejected": rej_msgs,
            "spoof_blocked": spoof_blocked,
        },
        "by_org": [
            {
                "org_name": r[0],
                "reports": int(r[1] or 0),
                "total": int(r[2] or 0),
                "passed": int(r[3] or 0),
                "blocked": int(r[4] or 0),
                "pass_rate": _pct(int(r[3] or 0), int(r[2] or 0)),
            }
            for r in org_rows
        ],
        "by_domain": [
            {
                "domain": r[0],
                "reports": int(r[1] or 0),
                "total": int(r[2] or 0),
                "passed": int(r[3] or 0),
                "dkim_passed": int(r[4] or 0),
                "spf_passed": int(r[5] or 0),
                "blocked": int(r[6] or 0),
                "pass_rate": _pct(int(r[3] or 0), int(r[2] or 0)),
            }
            for r in dom_rows
        ],
        "records": records_out,
    }


# --- DNS & Health Checks ---
def _dig_short(*args):
    for resolver in ("@1.1.1.1", "@8.8.8.8", ""):
        cmd = ["dig", "+time=2", "+tries=1", "+short"]
        if resolver:
            cmd.append(resolver)
        cmd.extend(args)
        try:
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=4)
            if proc.returncode == 0 and proc.stdout.strip():
                return [line.strip() for line in proc.stdout.splitlines() if line.strip()]
            if proc.returncode == 0:
                return []
        except (OSError, subprocess.SubprocessError):
            continue
    return []


def _join_txt_records(lines):
    out = []
    for line in lines:
        parts = re.findall(r'"([^"]*)"', line)
        out.append("".join(parts) if parts else line.strip('"'))
    return out


def _local_dkim_pubkey(domain):
    key_file = CONFIG.dkim_dir / f"{domain}.dkim.key"
    if not key_file.is_file():
        return ""
    try:
        proc = subprocess.run(
            ["openssl", "rsa", "-in", str(key_file), "-pubout", "-outform", "PEM"],
            capture_output=True, text=True, timeout=5,
        )
        if proc.returncode != 0:
            return ""
        b64 = "".join(
            line.strip() for line in proc.stdout.splitlines()
            if line.strip() and not line.startswith("-----")
        )
        return b64
    except (OSError, subprocess.SubprocessError):
        return ""


def _detect_outbound_ipv4():
    try:
        proc = subprocess.run(["ip", "-4", "-o", "route", "get", "1.1.1.1"],
                              capture_output=True, text=True, timeout=3)
        m = re.search(r"\bsrc\s+(\d+\.\d+\.\d+\.\d+)\b", proc.stdout or "")
        if m:
            return m.group(1)
    except (OSError, subprocess.SubprocessError):
        pass
    return ""


def _mailu_hostname():
    env_file = Path("/opt/mailu/mailu.env")
    if env_file.is_file():
        try:
            for line in env_file.read_text(encoding="utf-8", errors="replace").splitlines():
                if line.startswith("HOSTNAME="):
                    return line.split("=", 1)[1].strip()
                if line.startswith("HOSTNAMES="):
                    first = line.split("=", 1)[1].split(",", 1)[0].strip()
                    if first:
                        return first
        except OSError:
            pass
    return "postal.qnns.de"


def _check_single_domain_dns(domain, mail_host, ipv4, rua_email="dmarc@qnns.de"):
    mx_lines = _dig_short("MX", domain)
    txt_lines = _join_txt_records(_dig_short("TXT", domain))
    dkim_lines = _join_txt_records(_dig_short("TXT", f"dkim._domainkey.{domain}"))
    dmarc_lines = _join_txt_records(_dig_short("TXT", f"_dmarc.{domain}"))
    local_pub = _local_dkim_pubkey(domain)

    # MX check
    mx_hosts = [line.split()[-1].rstrip(".").lower() for line in mx_lines if line.strip()]
    mx_ok = mail_host.lower() in mx_hosts or bool(mx_hosts)
    mx_exact = mail_host.lower() in mx_hosts

    # SPF check (detect RFC 7208 duplicate v=spf1 permerror)
    spf_records = [t for t in txt_lines if t.lower().startswith("v=spf1")]
    spf_dup = len(spf_records) > 1
    spf_val = (" | [冲突多条] ".join(spf_records)) if spf_dup else (spf_records[0] if spf_records else "")
    spf_ok = (not spf_dup) and bool(spf_val) and (
        mail_host.lower() in spf_val.lower() or "mx" in spf_val.lower() or (ipv4 and ipv4 in spf_val)
    )
    spf_status = "error" if spf_dup else ("ok" if spf_ok else ("warn" if spf_val else "error"))

    # DKIM check
    dkim_records = [t for t in dkim_lines if "p=" in t]
    dkim_val = dkim_records[0] if dkim_records else ""
    dns_pub = ""
    if dkim_val:
        m = re.search(r"p=([A-Za-z0-9+/=\s]+)", dkim_val)
        if m:
            dns_pub = re.sub(r"\s+", "", m.group(1))
    dkim_match = bool(local_pub and dns_pub and local_pub == dns_pub)
    dkim_status = "ok" if dkim_match else ("warn" if dns_pub and not local_pub else "error")

    # DMARC check (detect RFC 7489 §6.6.3 duplicate _dmarc invalidation + check rua= presence)
    dmarc_records = [t for t in dmarc_lines if t.upper().startswith("V=DMARC1")]
    dmarc_dup = len(dmarc_records) > 1
    dmarc_val = (" | [冲突多条，请删旧留一] ".join(dmarc_records)) if dmarc_dup else (dmarc_records[0] if dmarc_records else "")
    dmarc_policy = ""
    has_rua = False
    if dmarc_records:
        pm = re.search(r"\bp=([a-zA-Z]+)", dmarc_records[0])
        dmarc_policy = pm.group(1).lower() if pm else ""
        has_rua = "rua=mailto:" in dmarc_records[0].lower()
    if dmarc_dup:
        dmarc_status = "warn"
        dmarc_policy = f"重复记录({len(dmarc_records)}条)"
    elif dmarc_policy in {"quarantine", "reject"}:
        dmarc_status = "ok" if has_rua else "warn"
    else:
        dmarc_status = "warn" if dmarc_val else "error"

    # Cross-domain DMARC RUA authorization check (RFC 7489 §7.1: <domain>._report._dmarc.<rua_domain>)
    rua_target_dom = ""
    if dmarc_records:
        rm = re.search(r"rua=mailto:[^@,\s;]+@([a-z0-9.-]+)", dmarc_records[0], re.I)
        if rm:
            rua_target_dom = rm.group(1).strip().lower().rstrip(".")
    if not rua_target_dom and "@" in str(rua_email or ""):
        rua_target_dom = str(rua_email).rsplit("@", 1)[-1].strip().lower()
    needs_ext_rua = bool(rua_target_dom and rua_target_dom != domain.lower())
    ext_rua_host = f"{domain}._report._dmarc.{rua_target_dom}" if needs_ext_rua else ""
    ext_rua_records = _join_txt_records(_dig_short("TXT", ext_rua_host)) if needs_ext_rua else []
    ext_rua_ok = (not needs_ext_rua) or any(r.upper().startswith("V=DMARC1") for r in ext_rua_records)

    # Autoconfig / Autodiscover CNAME check
    ac_recs = [x.rstrip(".").lower() for x in _dig_short("CNAME", f"autoconfig.{domain}")]
    ad_recs = [x.rstrip(".").lower() for x in _dig_short("CNAME", f"autodiscover.{domain}")]
    ac_ok = mail_host.lower() in ac_recs
    ad_ok = mail_host.lower() in ad_recs

    return {
        "domain": domain,
        "mx": {
            "status": "ok" if mx_exact else ("warn" if mx_ok else "error"),
            "value": ", ".join(mx_lines) or "未配置",
            "recommended": f"10 {mail_host}.",
        },
        "spf": {
            "status": spf_status,
            "value": spf_val or "未配置",
            "recommended": f"v=spf1 mx a:{mail_host} ~all",
        },
        "dkim": {
            "status": dkim_status,
            "has_local_key": bool(local_pub),
            "matches_local_key": dkim_match,
            "value": (dkim_val[:90] + "…") if len(dkim_val) > 90 else (dkim_val or "未配置"),
            "recommended_host": f"dkim._domainkey.{domain}",
            "recommended": f"v=DKIM1; k=rsa; p={local_pub}" if local_pub else "请先在 Mailu 邮件域生成 DKIM 密钥",
        },
        "dmarc": {
            "status": dmarc_status,
            "policy": dmarc_policy or "未设置",
            "has_rua": has_rua,
            "duplicate": dmarc_dup,
            "value": dmarc_val or "未配置",
            "recommended_host": f"_dmarc.{domain}",
            "recommended": f"v=DMARC1; p=reject; rua=mailto:{rua_email}; adkim=r; aspf=r",
            "ext_rua_required": needs_ext_rua,
            "ext_rua_host": ext_rua_host,
            "ext_rua_status": "ok" if ext_rua_ok else "warn",
            "ext_rua_value": ", ".join(ext_rua_records) if ext_rua_records else ("同主域免授权" if not needs_ext_rua else "未配置"),
        },
        "autoconfig": {
            "status": "ok" if (ac_ok and ad_ok) else ("warn" if (ac_ok or ad_ok) else "missing"),
            "autoconfig": ac_recs[0] if ac_recs else "",
            "autodiscover": ad_recs[0] if ad_recs else "",
        },
    }


def deliverability_single_domain_dns(domain_name):
    dom = normalize_domain(domain_name)
    cfg = deliverability_config(mask_secret=True)
    mail_host = _mailu_hostname()
    ipv4 = _detect_outbound_ipv4()
    rua_email = str(cfg.get("dmarc_rua_email") or "dmarc@qnns.de")
    return {
        "hostname": mail_host,
        "ipv4": ipv4,
        "rua_email": rua_email,
        "domain_check": _check_single_domain_dns(dom, mail_host, ipv4, rua_email),
        "checked_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    }


def _probe_tcp_port(targets, port, timeout=2.5):
    import socket
    last_err = ""
    for host in targets:
        t0 = time.monotonic()
        try:
            with socket.create_connection((host, int(port)), timeout=timeout):
                return {"port": int(port), "ok": True, "target": host, "latency_ms": round((time.monotonic() - t0) * 1000, 1), "error": ""}
        except OSError as exc:
            last_err = str(exc)
    return {"port": int(port), "ok": False, "target": targets[0] if targets else "", "latency_ms": 0, "error": last_err[:120]}


_HEALTH_REPORT_CACHE = {"ts": 0.0, "data": None}
_HEALTH_REPORT_LOCK = threading.Lock()


def deliverability_health_report(force_refresh=False):
    now_mono = time.monotonic()
    cached = _HEALTH_REPORT_CACHE.get("data")
    if not force_refresh and cached is not None and (now_mono - _HEALTH_REPORT_CACHE["ts"]) < 30.0:
        return cached
    with _HEALTH_REPORT_LOCK:
        now_mono = time.monotonic()
        cached = _HEALTH_REPORT_CACHE.get("data")
        if not force_refresh and cached is not None and (now_mono - _HEALTH_REPORT_CACHE["ts"]) < 30.0:
            return cached
        SENT_INDEX.sync()
        cfg = deliverability_config(mask_secret=True)
        mail_host = _mailu_hostname()
        ipv4 = _detect_outbound_ipv4()
        ptr_records = [p.rstrip(".") for p in _dig_short("-x", ipv4)] if ipv4 else []
        ptr_ok = any(p.lower() == mail_host.lower() for p in ptr_records)
        rua_email = str(cfg.get("dmarc_rua_email") or "dmarc@qnns.de")

        domains = [d["name"] for d in list_domains()]
        domain_results = []
        ports_status = {}
        with _ThreadPoolExecutor(max_workers=min(10, max(2, len(domains) + 2))) as pool:
            f_p25 = pool.submit(_probe_tcp_port, ["gmail-smtp-in.l.google.com", "mx3.qq.com"], 25)
            f_p587 = pool.submit(_probe_tcp_port, ["smtp.gmail.com", "smtp.resend.com"], 587)
            futures = [pool.submit(_check_single_domain_dns, d, mail_host, ipv4, rua_email) for d in domains]
            domain_results = [f.result() for f in futures]
            ports_status = {"25": f_p25.result(), "587": f_p587.result()}

        # Live Postfix runtime check
        postfix_proto = "unknown"
        swift_rewrite_active = False
        fallback_active = False
        try:
            proc = subprocess.run(
                ["docker", "exec", "mailu-smtp-1", "postconf", "-h", "inet_protocols", "header_checks", "smtp_fallback_relay"],
                capture_output=True, text=True, timeout=5,
            )
            if proc.returncode == 0:
                lines = proc.stdout.splitlines()
                if lines:
                    postfix_proto = lines[0].strip()
                if len(lines) > 1 and "swift-msgid.pcre" in lines[1]:
                    swift_rewrite_active = True
                if len(lines) > 2 and "10027" in lines[2]:
                    fallback_active = True
        except (OSError, subprocess.SubprocessError):
            pass

        now_ts = time.time()
        day_ago = now_ts - 86400
        today_start = datetime.datetime.now(datetime.timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0).timestamp()
        SENT_INDEX._ensure_ready()
        db = SENT_INDEX._connect()
        try:
            stats_row = db.execute(
                """
                SELECT
                    COALESCE(SUM(CASE WHEN delivery_status = 'sent' THEN 1 ELSE 0 END), 0),
                    COALESCE(SUM(CASE WHEN delivery_status = 'deferred' THEN 1 ELSE 0 END), 0),
                    COALESCE(SUM(CASE WHEN delivery_status = 'bounced' THEN 1 ELSE 0 END), 0),
                    COALESCE(SUM(CASE WHEN delivery_status = 'suppressed' THEN 1 ELSE 0 END), 0),
                    COUNT(*)
                FROM sent_messages WHERE sent_at >= ?
                """,
                (day_ago,),
            ).fetchone()
            today_rows = db.execute(
                "SELECT recipients FROM sent_messages WHERE sent_at >= ?",
                (today_start,),
            ).fetchall()
            swift_count = db.execute(
                "SELECT COUNT(*) FROM sent_messages WHERE LOWER(message_id) LIKE '%@swift.generated' AND sent_at >= ?",
                (now_ts - 7 * 86400,),
            ).fetchone()[0]
            suppressed_total = db.execute("SELECT COUNT(*) FROM suppressed_recipients").fetchone()[0]
        finally:
            db.close()

        providers = {"qq": 0, "netease": 0, "gmail": 0, "microsoft": 0, "other": 0}
        for (rcpts,) in today_rows:
            r_low = str(rcpts or "").lower()
            if any(d in r_low for d in ("@qq.com", "@foxmail.com", "@vip.qq.com")):
                providers["qq"] += 1
            elif any(d in r_low for d in ("@163.com", "@126.com", "@yeah.net")):
                providers["netease"] += 1
            elif any(d in r_low for d in ("@gmail.com", "@googlemail.com")):
                providers["gmail"] += 1
            elif any(d in r_low for d in ("@outlook.com", "@hotmail.com", "@live.com", "@msn.com")):
                providers["microsoft"] += 1
            else:
                providers["other"] += 1

        report = {
            "hostname": mail_host,
            "ipv4": ipv4,
            "ptr": {
                "status": "ok" if ptr_ok else ("warn" if ptr_records else "error"),
                "records": ptr_records,
                "expected": mail_host,
            },
            "ports": ports_status,
            "postfix": {
                "inet_protocols": postfix_proto,
                "ipv4_locked": postfix_proto == "ipv4",
                "swift_rewrite_active": swift_rewrite_active,
                "otp_rewrite_active": bool(cfg.get("otp_rewrite_enabled", True)),
                "otp_sender_email": cfg.get("otp_sender_email", "auth@qnns.de"),
                "fallback_active": fallback_active,
            },
            "stats_24h": {
                "sent": int(stats_row[0] or 0),
                "deferred": int(stats_row[1] or 0),
                "bounced": int(stats_row[2] or 0),
                "suppressed": int(stats_row[3] or 0),
                "total": int(stats_row[4] or 0),
            },
            "today": {
                "count": len(today_rows),
                "quota": int(cfg.get("daily_quota", 500)),
                "providers": providers,
            },
            "suppressed_total": int(suppressed_total or 0),
            "swift_generated_7d": int(swift_count or 0),
            "domains": domain_results,
            "checked_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        }
        _HEALTH_REPORT_CACHE["data"] = report
        _HEALTH_REPORT_CACHE["ts"] = time.monotonic()
        return report


# --- OTP & Verification Link Extraction ---
_OTP_KW_PART = (
    r"(?:验证码|校验码|确认码|安全码|动态码|激活码|登录码|认证码|授权码|一次性密码|口令|"
    r"驗證碼|校驗碼|確認碼|安全碼|動態碼|激活碼|登入碼|認證碼|授權碼|一次性密碼|"
    r"verification\s*code|security\s*code|confirmation\s*code|auth(?:entication)?\s*code|"
    r"login\s*code|access\s*code|passcode|one[-\s]*time\s*(?:password|code)|\botp\b|\bpin(?:\s*code)?\b)"
)
_OTP_CODE_GROUP = r"(?<![A-Za-z0-9#_-])([0-9]{4,8}|(?=[A-Z0-9]{5,8}\b)(?=.*[0-9])(?=.*[A-Z])[A-Z0-9]{5,8})(?![A-Za-z0-9_%-])"
_OTP_CONTEXT_BEFORE_RE = re.compile(
    _OTP_KW_PART + r"(?:[^\n\r0-9A-Za-z]{0,18}?|[\s:：是为為\-–—•·|]{1,30})(?:is|为|為|是|:|：|\s)*" + _OTP_CODE_GROUP,
    re.I,
)
_OTP_CONTEXT_AFTER_RE = re.compile(
    _OTP_CODE_GROUP + r"[\s:：是为為\-–—]{0,18}?(?:是您的|为您的|為您的|is\s+your\s+|as\s+your\s+)?" + _OTP_KW_PART,
    re.I,
)
_ANCHOR_LINK_RE = re.compile(r'<a\b[^>]*?\bhref\s*=\s*["\'](https?://[^"\'\s<>]+)["\'][^>]*>(.*?)</a>', re.I | re.S)
_PLAIN_URL_RE = re.compile(r'https?://[^\s<>"\')\]}>]+', re.I)
_ACTION_KEYWORDS_RE = re.compile(
    r"(?:verify|confirm|activate|activation|reset|token|magic|callback|"
    r"login|sign-?in|invitation|invite|accept|validate|auth/|"
    r"验证|驗證|确认|確認|激活|重置|登录|登入|绑定|綁定|授权|授權)",
    re.I,
)
_IGNORE_URL_RE = re.compile(
    r"(?:\.(?:png|jpe?g|gif|webp|svg|ico|css|js|woff2?|ttf)(?:\?|$)|"
    r"/track/open\b|/unsubscribe\b|unsubscribe|list-unsubscribe|"
    r"privacy|terms|policy|help\.|support\.google\.com|myaccount\.google\.com/notifications|"
    r"^https?://(?:www\.)?(?:w3\.org|schemas\.microsoft\.com|mailu\.io|twitter\.com|x\.com|t\.me|facebook\.com|instagram\.com|linkedin\.com|youtube\.com|discord\.gg)(?:/|$))",
    re.I,
)


def _unwrap_tracked_url(url):
    try:
        parsed = urllib.parse.urlsplit(url)
        if parsed.path.endswith("/track/click"):
            qs = urllib.parse.parse_qs(parsed.query)
            if qs.get("u"):
                return qs["u"][0]
    except ValueError:
        pass
    return url


def extract_mail_insights(subject="", text="", html_body=""):
    plain = str(text or "").strip()
    if not plain and html_body:
        stripped = re.sub(r"(?is)<(style|script|head|noscript)[^>]*>.*?</\1>", " ", str(html_body))
        plain = html_to_text(stripped)
    plain_clean = "\n".join(line.strip() for line in plain.splitlines() if line.strip())
    combined = f"{subject or ''}\n{plain_clean}"

    codes = []
    seen_codes = set()

    def _add_code(candidate, strict_context=True):
        c = str(candidate or "").strip()
        if not c or c in seen_codes:
            return
        if len(c) == 4 and c.isdigit() and 1990 <= int(c) <= 2039 and not strict_context:
            return
        seen_codes.add(c)
        codes.append(c)

    for m in _OTP_CONTEXT_BEFORE_RE.finditer(combined):
        cand = m.group(1)
        end_pos = m.end(1)
        tail_ch = combined[end_pos:end_pos + 1]
        if tail_ch in {"-", "/", ":"} and len(cand) == 4:
            continue
        if len(cand) == 4 and cand.isdigit() and 2020 <= int(cand) <= 2035:
            prefix_slice = combined[max(0, m.start()):m.start(1)]
            if not re.search(r"(?:验证码|驗證碼|校验码|校驗碼|确认码|確認碼|code|otp|pin)\s*[:：是为為]?\s*$", prefix_slice, re.I):
                continue
        _add_code(cand, strict_context=True)

    for m in _OTP_CONTEXT_AFTER_RE.finditer(combined):
        cand = m.group(1)
        if len(cand) == 4 and cand.isdigit() and 2020 <= int(cand) <= 2035:
            continue
        _add_code(cand, strict_context=False)

    scored_links = []
    seen_urls = set()

    for m in _ANCHOR_LINK_RE.finditer(str(html_body or "")):
        raw_url = html.unescape(m.group(1).strip())
        url = _unwrap_tracked_url(raw_url)
        if not url.lower().startswith(("http://", "https://")) or _IGNORE_URL_RE.search(url):
            continue
        label = re.sub(r"\s+", " ", html_to_text(m.group(2))).strip()[:60]
        if not (_ACTION_KEYWORDS_RE.search(url) or _ACTION_KEYWORDS_RE.search(label)):
            continue
        norm_u = url.rstrip("/")
        if norm_u in seen_urls:
            continue
        seen_urls.add(norm_u)
        scored_links.append((2, url, label or "验证链接"))

    for m in _PLAIN_URL_RE.finditer(plain_clean):
        raw_url = m.group(0).rstrip(".,;!)>\"'")
        url = _unwrap_tracked_url(raw_url)
        if not url.lower().startswith(("http://", "https://")) or _IGNORE_URL_RE.search(url):
            continue
        if not _ACTION_KEYWORDS_RE.search(url):
            continue
        norm_u = url.rstrip("/")
        if norm_u in seen_urls:
            continue
        seen_urls.add(norm_u)
        scored_links.append((2, url, "验证链接"))

    links = [{"url": u, "label": lbl, "is_action": True} for _, u, lbl in scored_links[:3]]

    return {
        "code": codes[0] if codes else "",
        "codes": codes[:4],
        "links": links,
    }


def _api_read_scopes(value):
    if isinstance(value, list):
        parts = [str(x or "").strip().lower() for x in value]
    else:
        parts = [p.strip().lower() for p in re.split(r"[\s,;]+", str(value or "")) if p.strip()]
    normalized = []
    seen = set()
    for p in parts:
        if p == "*":
            item = "*"
        elif p.startswith("*@"):
            dom = p[2:]
            if not DOMAIN_RE.fullmatch(dom):
                raise ValueError(f"可读邮箱域名范围无效：{p}")
            item = "*@" + dom
        elif p.startswith("@"):
            dom = p[1:]
            if not DOMAIN_RE.fullmatch(dom):
                raise ValueError(f"可读邮箱域名范围无效：{p}")
            item = "*@" + dom
        elif EMAIL_RE.fullmatch(p):
            item = p
        else:
            raise ValueError(f"可读邮箱范围格式无效：{p}（支持 *、*@域名 或完整邮箱地址）")
        if item not in seen:
            seen.add(item)
            normalized.append(item)
    return ", ".join(normalized)


def api_key_allowed_mailboxes(api_key, mailbox="", domain="", prefix=""):
    if not int(api_key["can_read"] if "can_read" in api_key.keys() else 0):
        raise PermissionError("该 API 密钥未开启查信权限，请在「发件 API → 编辑」中勾选允许查信")
    raw_scopes = str(api_key["read_mailboxes"] if "read_mailboxes" in api_key.keys() else "").strip()
    if not raw_scopes:
        patterns = [str(api_key["sender"] or "").strip().lower()] if api_key["sender"] else []
    else:
        patterns = [p.strip().lower() for p in raw_scopes.split(",") if p.strip()]

    all_boxes = global_mailboxes()

    def _matches_any(box):
        b = box.lower()
        bdom = b.rsplit("@", 1)[-1]
        for pat in patterns:
            if pat == "*":
                return True
            if pat.startswith("*@") and bdom == pat[2:]:
                return True
            if b == pat:
                return True
        return False

    permitted = [b for b in all_boxes if _matches_any(b)]
    req_box = str(mailbox or "").strip().lower()
    req_dom = normalize_domain(domain) if domain else ""
    req_pfx = str(prefix or "").strip().lower()
    if req_pfx and req_dom and not req_box:
        req_box = f"{req_pfx}@{req_dom}"

    if req_box:
        if not EMAIL_RE.fullmatch(req_box):
            raise ValueError("查询邮箱地址格式无效")
        if not _matches_any(req_box):
            raise PermissionError(f"该 API 密钥无权读取邮箱：{req_box}")
        return [b for b in permitted if b.lower() == req_box]
    if req_dom:
        filtered = [b for b in permitted if b.rsplit("@", 1)[-1].lower() == req_dom]
        if not filtered and not any(p in {"*", f"*@{req_dom}"} or p.endswith(f"@{req_dom}") for p in patterns):
            raise PermissionError(f"该 API 密钥无权读取域名：{req_dom}")
        return filtered
    return permitted


def api_v1_list_mails(api_key, query_params):
    mailbox = query_params.get("mailbox", query_params.get("to", [""]))[0]
    domain = query_params.get("domain", [""])[0]
    prefix = query_params.get("prefix", [""])[0]
    scope = query_params.get("scope", ["all"])[0]
    if scope not in {"all", "unread"}:
        scope = "all"
    folder = query_params.get("folder", [""])[0]
    q = _normalize_search_text(query_params.get("q", query_params.get("query", [""]))[0]).strip()
    limit = min(50, max(1, int(query_params.get("limit", ["20"])[0] or 20)))
    offset = max(0, int(query_params.get("offset", ["0"])[0] or 0))
    include_body = query_params.get("include_body", ["1"])[0] != "0"
    max_age = int(query_params.get("max_age", ["0"])[0] or 0)

    selected = api_key_allowed_mailboxes(api_key, mailbox=mailbox, domain=domain, prefix=prefix)
    res = MAIL_INDEX.search(
        selected, scope=scope, folder=folder, query=q,
        offset=offset, limit=limit, search_field="all", dedup=True,
    )
    cutoff = (time.time() - max_age) if max_age > 0 else 0
    messages = []
    for r in res["rows"]:
        if cutoff and float(r[5] or 0) < cutoff:
            continue
        item = {
            "id": r[1],
            "mailbox": r[0],
            "folder": r[3],
            "unread": bool(r[4]),
            "received_at": r[5],
            "size": r[6],
            "subject": r[7],
            "from": r[8],
            "to": r[9],
            "date": r[11],
            "has_attachments": bool(r[12]),
            "code": "",
            "codes": [],
            "links": [],
        }
        try:
            fpath = CONFIG.mail_root / r[0] / r[2]
            if fpath.is_file():
                parsed = parse_message(fpath)
                ins = parsed.get("insights") or {}
                item["code"] = ins.get("code", "")
                item["codes"] = ins.get("codes", [])
                item["links"] = ins.get("links", [])
                if include_body:
                    item["text"] = parsed.get("text", "")
                    item["html"] = parsed.get("html", "")
        except (OSError, ValueError):
            pass
        messages.append(item)
    return {
        "ok": True,
        "total": res["total"],
        "count": len(messages),
        "offset": offset,
        "limit": limit,
        "messages": messages,
    }


def api_v1_extract_code(api_key, query_params):
    mailbox = query_params.get("mailbox", query_params.get("to", [""]))[0]
    domain = query_params.get("domain", [""])[0]
    prefix = query_params.get("prefix", [""])[0]
    sender_filter = str(query_params.get("from", query_params.get("sender", [""]))[0] or "").strip().lower()
    subject_filter = _normalize_search_text(query_params.get("subject", query_params.get("q", [""]))[0]).strip()
    max_age = int(query_params.get("max_age", ["0"])[0] or 0)
    unread_only = query_params.get("unread", ["0"])[0] == "1"

    selected = api_key_allowed_mailboxes(api_key, mailbox=mailbox, domain=domain, prefix=prefix)
    res = MAIL_INDEX.search(
        selected,
        scope="unread" if unread_only else "all",
        folder=query_params.get("folder", [""])[0],
        query=subject_filter,
        offset=0,
        limit=15,
        search_field="all",
        dedup=True,
    )
    cutoff = (time.time() - max_age) if max_age > 0 else 0
    for r in res["rows"]:
        if cutoff and float(r[5] or 0) < cutoff:
            continue
        if sender_filter and sender_filter not in str(r[8] or "").lower():
            continue
        try:
            fpath = CONFIG.mail_root / r[0] / r[2]
            if not fpath.is_file():
                continue
            parsed = parse_message(fpath)
            ins = parsed.get("insights") or {}
            if ins.get("code") or ins.get("links"):
                return {
                    "ok": True,
                    "found": True,
                    "mailbox": r[0],
                    "id": r[1],
                    "folder": r[3],
                    "subject": parsed.get("subject", r[7]),
                    "from": parsed.get("from", r[8]),
                    "date": parsed.get("date", r[11]),
                    "received_at": r[5],
                    "code": ins.get("code", ""),
                    "codes": ins.get("codes", []),
                    "links": ins.get("links", []),
                }
        except (OSError, ValueError):
            continue
    return {
        "ok": True,
        "found": False,
        "mailbox": mailbox,
        "code": "",
        "codes": [],
        "links": [],
    }


def process_unsubscribe(email_addr, token):
    norm = str(email_addr or "").strip().lower()
    if not verify_unsubscribe_token(norm, token):
        raise ValueError("退订链接无效或签名校验失败")
    add_suppressed_recipient(norm, reason="用户点击邮件退订链接", source="unsubscribe", sync_postfix=True)
    try:
        init_marketing_db()
        with marketing_db() as db:
            db.execute("UPDATE mc_contacts SET active = 0, updated_at = ? WHERE email = ?", (marketing_now(), norm))
            db.commit()
    except sqlite3.Error:
        pass
    return {"ok": True, "email": norm, "unsubscribed": True}


def render_unsubscribe_html(email_addr, token, completed=False, error=""):
    esc_email = html.escape(str(email_addr or ""), quote=True)
    esc_token = html.escape(str(token or ""), quote=True)
    esc_err = html.escape(str(error or ""), quote=True)
    if error:
        body_inner = f'<div class="badge err">链接无效</div><h1>无法完成退订</h1><p>{esc_err}</p>'
    elif completed:
        body_inner = (
            f'<div class="badge ok">退订成功</div><h1>已停止向您发送通知邮件</h1>'
            f'<p>邮箱 <strong>{esc_email}</strong> 已加入退订保护名单，后续将不再收到此类邮件。</p>'
        )
    else:
        body_inner = (
            f'<div class="badge">邮件退订确认</div><h1>确认退订邮件通知？</h1>'
            f'<p>点击下方按钮后，系统将不再向 <strong>{esc_email}</strong> 发送此类邮件。</p>'
            f'<form method="post" action=""><input type="hidden" name="e" value="{esc_email}">'
            f'<input type="hidden" name="t" value="{esc_token}">'
            f'<button type="submit">确认退订</button></form>'
        )
    doc = (
        '<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1"><title>邮件退订</title>'
        '<style>:root{color-scheme:light dark}*{box-sizing:border-box}body{margin:0;min-height:100dvh;display:grid;place-items:center;'
        'padding:20px;font:14px/1.65 system-ui,-apple-system,"Microsoft YaHei",sans-serif;background:#f4f6fb;color:#1e293b}'
        '.card{width:min(440px,100%);background:#fff;border:1px solid #e2e8f0;border-radius:12px;padding:30px 28px;'
        'box-shadow:0 12px 36px rgba(15,23,42,.07);text-align:center}h1{font-size:20px;margin:12px 0 8px}'
        'p{margin:0 0 20px;color:#64748b;overflow-wrap:anywhere}.badge{display:inline-block;padding:4px 10px;border-radius:999px;'
        'font-size:12px;font-weight:600;background:#edf2fc;color:#3c68cb}.badge.ok{background:#ecfdf5;color:#059669}'
        '.badge.err{background:#fef2f2;color:#dc2626}button{width:100%;height:42px;border:0;border-radius:8px;'
        'background:#3c68cb;color:#fff;font:600 14px inherit;cursor:pointer}button:hover{background:#315bb7}'
        '@media(prefers-color-scheme:dark){body{background:#0b0f17;color:#e5edf8}.card{background:#111827;border-color:#1f2a3d}'
        'p{color:#8b9bb4}}</style></head><body><main class="card">' + body_inner + '</main></body></html>'
    )
    return doc.encode("utf-8")




class _ArchiveSMTPHandler(socketserver.StreamRequestHandler):
    def handle(self):
        self.connection.settimeout(30)
        self.wfile.write(b"220 mail-control-archive ESMTP\r\n")
        self.wfile.flush()
        mail_from = ""
        rcpts = []
        while True:
            raw = self.rfile.readline(65536)
            if not raw:
                break
            line = raw.decode("utf-8", "replace").rstrip("\r\n")
            upper = line.upper()
            if upper.startswith(("EHLO", "HELO")):
                if upper.startswith("EHLO"):
                    self.wfile.write(b"250-mail-control-archive\r\n250 SIZE 209715200\r\n")
                else:
                    self.wfile.write(b"250 mail-control-archive\r\n")
            elif upper.startswith("MAIL FROM:"):
                mail_from = line.split(":", 1)[1].strip().strip("<>").split()[0] if "<" in line or ":" in line else ""
                mail_from = mail_from.strip("<>").lower()
                self.wfile.write(b"250 2.1.0 Ok\r\n")
            elif upper.startswith("RCPT TO:"):
                rcpt = line.split(":", 1)[1].strip().strip("<>").split()[0].strip("<>").lower()
                rcpts.append(rcpt)
                self.wfile.write(b"250 2.1.5 Ok\r\n")
            elif upper == "DATA":
                self.wfile.write(b"354 End data with <CR><LF>.<CR><LF>\r\n")
                self.wfile.flush()
                buf = bytearray()
                while True:
                    dline = self.rfile.readline(1048576)
                    if not dline:
                        break
                    if dline in {b".\r\n", b".\n"}:
                        break
                    if dline.startswith(b".."):
                        dline = dline[1:]
                    if len(buf) < MAX_REQUEST:
                        buf.extend(dline)
                try:
                    self._store_archive(bytes(buf), mail_from, rcpts)
                except Exception:
                    logging.exception("Failed to archive outgoing email")
                mail_from = ""
                rcpts = []
                self.wfile.write(b"250 2.0.0 Archived\r\n")
            elif upper == "RSET":
                mail_from = ""
                rcpts = []
                self.wfile.write(b"250 2.0.0 Ok\r\n")
            elif upper == "NOOP":
                self.wfile.write(b"250 2.0.0 Ok\r\n")
            elif upper == "QUIT":
                self.wfile.write(b"221 2.0.0 Bye\r\n")
                self.wfile.flush()
                break
            else:
                self.wfile.write(b"502 5.5.2 Error: command not recognized\r\n")
            self.wfile.flush()

    @staticmethod
    def _store_archive(raw_bytes, mail_from, rcpts):
        if not raw_bytes:
            return
        if "archive@sent-archive.local" not in rcpts:
            return
        if not mail_from or "@" not in mail_from or mail_from.startswith(("srs0=", "srs1=")):
            return
        domain = mail_from.rsplit("@", 1)[-1].lower()
        local_domains = {d["name"].lower() for d in list_domains()}
        if domain not in local_domains:
            return
        now_dt = datetime.datetime.now(datetime.timezone.utc)
        target_dir = CONFIG.sent_archive_dir / now_dt.strftime("%Y") / now_dt.strftime("%m")
        target_dir.mkdir(parents=True, exist_ok=True)
        fname = f"{int(time.time() * 1000)}_{secrets.token_hex(4)}.eml"
        target = target_dir / fname
        target.write_bytes(raw_bytes)
        try:
            target.chmod(0o600)
        except OSError:
            pass
        SENT_INDEX.ingest_eml(target, mail_from=mail_from)


class _ArchiveSMTPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True
    daemon_threads = True


def start_archive_smtp_server():
    server = _ArchiveSMTPServer((CONFIG.bind, CONFIG.archive_smtp_port), _ArchiveSMTPHandler)
    threading.Thread(target=server.serve_forever, daemon=True, name="mail-sent-archive-smtp").start()
    return server


def list_sent_messages(domain="", prefix="", sender="", recipient="", status="all",
                       query="", search_field="all", date_from="", date_to="",
                       has_attachments="", offset=0, limit=50):
    t0 = time.monotonic()
    domain = normalize_domain(domain) if domain else ""
    prefix = str(prefix or "").strip().lower()
    sender = str(sender or "").strip().lower()
    if prefix and not domain:
        raise ValueError("指定发件前缀时，请同时选择域名")
    if sender and not EMAIL_RE.fullmatch(sender):
        raise ValueError("发件邮箱地址无效")
    status = str(status or "all").strip().lower()
    if status not in {"all", "sent", "deferred", "bounced", "archived", "suppressed"}:
        raise ValueError("投递状态无效")
    search_field = str(search_field or "all").strip().lower()
    if search_field not in {"all", "subject", "body", "sender", "recipient"}:
        raise ValueError("关键词查询范围无效")
    has_attachments = str(has_attachments or "").strip()
    if has_attachments not in {"", "0", "1"}:
        raise ValueError("附件筛选参数无效")
    query = _normalize_search_text(query).strip()
    if len(query) > 1000:
        raise ValueError("查询关键词不能超过 1000 个字符")

    res = SENT_INDEX.search(
        domain=domain, prefix=prefix, sender=sender, recipient=recipient,
        status=status, query=query, search_field=search_field,
        date_from=str(date_from or "").strip(), date_to=str(date_to or "").strip(),
        has_attachments=has_attachments, offset=offset, limit=limit,
    )
    items = [
        {
            "id": r[0],
            "message_id": r[1],
            "queue_id": r[2],
            "sender": r[3],
            "recipients": r[4],
            "cc": r[5],
            "subject": r[6] or ("(历史日志: 无归档主题)" if r[11] == "postfix_log" else "(无主题)"),
            "date": r[7],
            "sent_at": r[8],
            "size": r[9],
            "has_attachments": bool(r[10]),
            "source": r[11],
            "delivery_status": r[12],
            "relay": r[13],
            "dsn": r[14],
            "status_detail": r[15],
            "has_body": bool(r[16] or r[17]),
        }
        for r in res["rows"]
    ]
    elapsed_ms = round((time.monotonic() - t0) * 1000, 1)
    return {
        "messages": items,
        "total": res["total"],
        "offset": offset,
        "limit": limit,
        "elapsed_ms": elapsed_ms,
    }


def get_sent_message_detail(row_id):
    row = SENT_INDEX.get_row(row_id)
    file_path = SENT_INDEX.resolve_file(row)
    if file_path is not None:
        parsed = parse_message(file_path)
    else:
        parsed = {
            "subject": row[6] or "(历史投递日志，未归档正文)",
            "from": row[3],
            "to": row[4],
            "cc": row[5],
            "date": row[7] or datetime.datetime.fromtimestamp(row[8]).strftime("%Y-%m-%d %H:%M:%S"),
            "message_id": row[1],
            "text": "该邮件发送于归档功能启用之前，仅保留 Postfix 投递状态回执，未保存邮件正文与附件。\n\n"
                    f"队列号：{row[2] or '-'}\n状态：{row[12]}\n中继：{row[13] or '-'}\nDSN：{row[14] or '-'}\n回执：{row[15] or '-'}",
            "html": "",
            "attachments": [],
            "size": row[9],
        }
    return {
        "id": row[0],
        "queue_id": row[2],
        "sender": row[3],
        "recipients": row[4],
        "source": row[11],
        "delivery_status": row[12],
        "relay": row[13],
        "dsn": row[14],
        "status_detail": row[15],
        "has_body": file_path is not None,
        "message": parsed,
    }


def delete_sent_messages_api(payload):
    ids = payload.get("ids")
    if not isinstance(ids, list) or not 1 <= len(ids) <= 500:
        raise ValueError("每次请选择 1 到 500 条发件记录")
    deleted = SENT_INDEX.delete_ids(ids)
    return {"deleted": deleted}


def address_list(value, label):
    if isinstance(value, str):
        values = [item.strip().lower() for item in value.replace(";", ",").split(",") if item.strip()]
    elif isinstance(value, list):
        values = [str(item).strip().lower() for item in value if str(item).strip()]
    else:
        values = []
    if any(not EMAIL_RE.fullmatch(item) for item in values):
        raise ValueError(f"{label}必须是有效邮箱地址")
    return values


CUSTOM_LOCAL_RE = re.compile(r"^[a-z0-9!#$%&'*+\/=?^_`{|}~-]+(?:\.[a-z0-9!#$%&'*+\/=?^_`{|}~-]+)*$", re.I)


def custom_send_message(payload):
    domain = normalize_domain(payload.get("domain"))
    prefix = str(payload.get("prefix") or "").strip().lower()
    if len(prefix) > 64 or not CUSTOM_LOCAL_RE.fullmatch(prefix):
        raise ValueError("发件前缀无效；只能使用合法邮箱字符")
    if not any(item["name"] == domain for item in list_domains()):
        raise ValueError("发件域名必须是本站已存在的域名")
    forwarded = dict(payload)
    forwarded["from"] = prefix + "@" + domain
    return send_message(forwarded, allow_unlisted_sender=True)


def send_message(payload, allow_unlisted_sender=False):
    sender = str(payload.get("from") or "").strip().lower()
    recipients = address_list(payload.get("to"), "收件人")
    cc = address_list(payload.get("cc"), "抄送人")
    bcc = address_list(payload.get("bcc"), "密送人")
    if not sender:
        raise ValueError("发件人无效")
    if not allow_unlisted_sender and sender not in mailboxes():
        raise ValueError("发件人必须是当前 Mailu 中已启用的邮箱")
    if not recipients and not cc and not bcc:
        raise ValueError("至少填写一个收件人、抄送人或密送人")
    if not payload.get("force_send") and deliverability_config().get("auto_suppress_bounces", True):
        blocked_info = []
        filtered_to = []
        for addr in recipients:
            sup = is_recipient_suppressed(addr)
            if sup:
                blocked_info.append(f"{addr}（{sup['reason'] or sup['source']}）")
            else:
                filtered_to.append(addr)
        cc = [a for a in cc if not is_recipient_suppressed(a)]
        bcc = [a for a in bcc if not is_recipient_suppressed(a)]
        recipients = filtered_to
        if not recipients and not cc and not bcc:
            detail_msg = "；".join(blocked_info[:3])
            raise ValueError(f"收件人位于退信/退订熔断保护名单中，已拦截发送：{detail_msg}")
    subject = str(payload.get("subject") or "")[:500]
    text = str(payload.get("text") or "")[:MAX_BODY]
    html_body = str(payload.get("html") or "")[:MAX_BODY]
    attachments = parse_attachments(payload.get("attachments"))
    if not subject and not text and not html_body and not attachments:
        raise ValueError("主题、正文和附件不能同时为空")

    for attachment in attachments:
        if attachment["inline"] and attachment["data_url"] and attachment["cid"]:
            html_body = html_body.replace(attachment["data_url"], f"cid:{attachment['cid']}")

    if html_body and not text:
        text = html_to_text(html_body)[:MAX_BODY]
    message = EmailMessage(policy=email.policy.default.clone(max_line_length=998))
    sender_name = str(payload.get("from_name") or payload.get("sender_name") or "").strip()[:160]
    message["From"] = formataddr((sender_name, sender)) if sender_name else sender
    if recipients:
        message["To"] = ", ".join(recipients)
    if cc:
        message["Cc"] = ", ".join(cc)
    reply_to = str(payload.get("reply_to") or "").strip()
    if reply_to:
        if not EMAIL_RE.fullmatch(reply_to):
            raise ValueError("回复地址必须是有效邮箱地址")
        message["Reply-To"] = reply_to
    message["Subject"] = subject
    message["Date"] = formatdate(localtime=False)
    sender_domain_part = sender.rsplit("@", 1)[-1] if "@" in sender else None
    message["Message-ID"] = make_msgid(domain=sender_domain_part)
    message["X-Mail-Control"] = "admin-api"
    if payload.get("unsubscribe") and len(recipients) == 1:
        unsub_link = unsubscribe_url(recipients[0], str(payload.get("public_url") or ""))
        message["List-Unsubscribe"] = f"<{unsub_link}>"
        message["List-Unsubscribe-Post"] = "List-Unsubscribe=One-Click"
    message.set_content(text or " ")
    if html_body:
        message.add_alternative(html_body, subtype="html")
        alternative = message.get_payload()[-1]
        for attachment in attachments:
            if attachment["inline"]:
                maintype, subtype = attachment["content_type"].split("/", 1)
                alternative.add_related(
                    attachment["data"],
                    maintype=maintype,
                    subtype=subtype,
                    cid=f"<{attachment['cid']}>",
                    filename=attachment["filename"],
                )
    for attachment in attachments:
        if html_body and attachment["inline"]:
            continue
        maintype, subtype = attachment["content_type"].split("/", 1)
        message.add_attachment(
            attachment["data"],
            maintype=maintype,
            subtype=subtype,
            filename=attachment["filename"],
        )
    if len(message.as_bytes()) > upload_policy()["message_mb"] * 1024 * 1024:
        raise ValueError("编码后的邮件超过服务器邮件大小上限")
    all_recipients = recipients + cc + bcc
    if payload.get("dry_run", False):
        return {
            "dry_run": True,
            "from": sender,
            "to": recipients,
            "cc": cc,
            "bcc": bcc,
            "subject": subject,
            "html": bool(html_body),
            "attachments": [{"filename": item["filename"], "size": len(item["data"]), "inline": item["inline"]} for item in attachments],
            "size": len(message.as_bytes()),
        }
    raw_msg_bytes, effective_sender, guard_meta = transform_outbound_raw_message(
        message.as_bytes(), mail_from=sender, rcpts=all_recipients
    )
    try:
        reinject_to_postfix_10026(raw_msg_bytes, effective_sender, all_recipients)
    except Exception:
        with smtplib.SMTP("127.0.0.1", 25, timeout=20) as smtp:
            smtp.sendmail(effective_sender, all_recipients, raw_msg_bytes)
    return {"sent": True, "from": effective_sender, "original_from": sender, "otp_rewritten": bool(guard_meta.get("otp_rewritten")), "to": recipients, "cc": cc, "bcc": bcc, "subject": subject, "attachments": len(attachments), "message_id": message["Message-ID"]}


def json_bytes(value):
    return json.dumps(value, ensure_ascii=False).encode("utf-8")



MESSAGE_VIEWER_JS = "window.MailViewer=(()=>{\n const esc=s=>String(s??'').replace(/[&<>\"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;',\"'\":'&#39;'}[c]));\n const states=new WeakMap();\n function extractFallback(value){\n  if(value&&value.insights&&(Array.isArray(value.insights.codes)||Array.isArray(value.insights.links)))return value.insights;\n  const text=[value?.subject||'',value?.text||''].join('\\n');\n  const codes=[],seen=new Set();\n  const re=/(?:验证码|校验码|确认码|安全码|动态码|激活码|verification\\s*code|security\\s*code|confirmation\\s*code|\\botp\\b|\\bpin\\b)[^\\n\\r0-9A-Za-z]{0,20}?(?:is|为|是|:|：|\\s)*\\b([0-9]{4,8}|(?=[A-Z0-9]{5,8}\\b)(?=.*[0-9])(?=.*[A-Z])[A-Z0-9]{5,8})\\b/gi;\n  let m;while((m=re.exec(text))&&codes.length<3){if(!seen.has(m[1])){seen.add(m[1]);codes.push(m[1])}}\n  return {code:codes[0]||'',codes,links:[]};\n }\n function ensureInsightBar(frame){\n  let bar=frame.previousElementSibling;\n  if(bar&&bar.classList.contains('flow-insight-bar'))return bar;\n  bar=document.createElement('div');\n  bar.className='flow-insight-bar hidden';\n  frame.parentNode.insertBefore(bar,frame);\n  bar.addEventListener('click',async e=>{\n   const btn=e.target.closest('[data-copy-val]');\n   if(!btn)return;\n   try{\n    await navigator.clipboard.writeText(btn.dataset.copyVal);\n    const orig=btn.dataset.origLabel||btn.innerHTML;\n    btn.dataset.origLabel=orig;\n    btn.textContent='已复制 ✓';\n    setTimeout(()=>{btn.innerHTML=orig},1600);\n   }catch(_){}\n  });\n  return bar;\n }\n function renderInsights(frame,value){\n  if(!frame||!frame.parentNode)return;\n  const bar=ensureInsightBar(frame);\n  const ins=extractFallback(value||{});\n  const codes=ins.codes||[];\n  const links=(ins.links||[]).slice(0,2);\n  if(!codes.length&&!links.length){bar.classList.add('hidden');bar.innerHTML='';return}\n  const parts=[];\n  codes.forEach(c=>{\n   parts.push('<span class=\"flow-insight-group\"><span class=\"flow-insight-tag\">验证码</span><button type=\"button\" class=\"flow-otp-btn\" data-copy-val=\"'+esc(c)+'\" title=\"点击一键复制验证码\"><code>'+esc(c)+'</code><span>复制</span></button></span>');\n  });\n  links.forEach(l=>{\n   const u=typeof l==='string'?l:l.url;\n   const lbl=(typeof l==='object'&&l.label)?l.label:'验证链接';\n   if(!u)return;\n   parts.push('<span class=\"flow-insight-group\"><a class=\"flow-link-btn\" href=\"'+esc(u)+'\" target=\"_blank\" rel=\"noreferrer noopener\">'+esc(lbl)+' ↗</a><button type=\"button\" class=\"flow-copy-mini\" data-copy-val=\"'+esc(u)+'\" title=\"复制链接地址\">复制链接</button></span>');\n  });\n  bar.innerHTML=parts.join('');\n  bar.classList.remove('hidden');\n }\n function clear(frame){\n  if(!frame)return;\n  const bar=frame.previousElementSibling;\n  if(bar&&bar.classList.contains('flow-insight-bar')){bar.classList.add('hidden');bar.innerHTML=''}\n  const state=states.get(frame);\n  if(state){state.observer?.disconnect();clearInterval(state.timer);if(state.blob)URL.revokeObjectURL(state.blob)}\n  frame.onload=null;frame.removeAttribute('srcdoc');frame.src='about:blank';states.delete(frame);\n }\n function resize(frame){try{const doc=frame.contentDocument;if(!doc?.body)return;const body=doc.body;const max=Math.max(120,Math.floor(innerHeight*.60));frame.style.height=Math.min(max,Math.max(100,Math.ceil(body.getBoundingClientRect().height)+4))+'px';frame.style.minHeight='0';}catch(e){}}\n function setup(frame,blob){frame.removeAttribute('srcdoc');frame.setAttribute('sandbox','allow-same-origin allow-popups allow-popups-to-escape-sandbox');const state={blob,attempts:0};states.set(frame,state);function watch(){try{const doc=frame.contentDocument;if(!doc?.body||doc.URL!==frame.src)return false;resize(frame);if(state.document!==doc){state.document=doc;state.observer?.disconnect();state.observer=new ResizeObserver(()=>resize(frame));state.observer.observe(doc.body);doc.querySelectorAll('img').forEach(img=>img.addEventListener('load',()=>resize(frame),{once:true}));}return true;}catch(e){return false}}frame.onload=()=>{if(watch())clearInterval(state.timer)};state.timer=setInterval(()=>{if(watch()||++state.attempts>=300)clearInterval(state.timer)},100);frame.style.height='120px';}\n function show(frame,value,url){clear(frame);renderInsights(frame,value);setup(frame);frame.src=url;}\n function preview(frame,value){clear(frame);const doc=new DOMParser().parseFromString(value||'<p>暂无正文</p>','text/html');doc.querySelectorAll('script,iframe,object,embed,base,meta,link,form,input').forEach(n=>n.remove());doc.querySelectorAll('*').forEach(n=>[...n.attributes].forEach(a=>{if(/^on/i.test(a.name)||a.name==='srcdoc'||(/^(href|src)$/i.test(a.name)&&/^\\s*(javascript|vbscript):/i.test(a.value)))n.removeAttribute(a.name)}));const markup='<!doctype html><meta charset=\"utf-8\"><meta http-equiv=\"Content-Security-Policy\" content=\"default-src \\'none\\'; style-src \\'unsafe-inline\\'; img-src data: https:; script-src \\'none\\'; base-uri \\'none\\'; form-action \\'none\\'\"><style>body{font:14px/1.65 system-ui;margin:0;padding:16px;overflow-wrap:anywhere}img{max-width:100%;height:auto}pre{white-space:pre-wrap}</style>'+doc.body.innerHTML;const blob=URL.createObjectURL(new Blob([markup],{type:'text/html;charset=utf-8'}));setup(frame,blob);frame.src=blob;}\n function attachments(element,value,base,identity){element.innerHTML=value.attachments?.length?'<b>附件：</b>'+value.attachments.map(a=>'<a download href=\"'+esc(base+new URLSearchParams({...identity,part:a.part}))+'\">'+esc(a.filename)+' ('+Math.ceil(a.size/1024)+' KB)</a>').join(' · '):'无附件';}\n addEventListener('resize',()=>document.querySelectorAll('.message-frame,iframe[src^=\"blob:\"]').forEach(resize));\n return {show,clear,preview,attachments,extract:extractFallback};\n})();\n"
MESSAGE_VIEWER_CSS = 'dialog{position:fixed;inset:auto;top:50%;left:50%;transform:translate(-50%,-50%);margin:0;width:min(880px,calc(100vw - 32px));max-height:calc(100dvh - 32px);height:auto;overflow:auto;padding:20px;border-radius:8px}dialog .message-frame{display:block;height:120px;min-height:0;max-height:60vh;background:#fff}dialog pre{min-height:0;max-height:60vh}dialog .modal-head{align-items:flex-start}dialog .modal-head button{flex-shrink:0}.modal{position:fixed;inset:0;align-items:center;justify-content:center;padding:16px;z-index:1100}.modal-dialog,.modal-box,.modal-card{height:auto!important;width:min(880px,100%)!important;max-height:calc(100dvh - 32px)!important;overflow:auto!important;margin:auto}.modal-content{flex:0 1 auto;overflow:auto}.message-frame{display:block;min-height:0!important;max-height:60vh!important;height:120px;width:100%;background:#fff}.message-text{min-height:0;max-height:60vh!important}.message-attachments a,#attachments a{color:var(--accent,#1677a8);overflow-wrap:anywhere}.modal-head{flex-shrink:0}.modal-head h2,.modal-head h3{overflow-wrap:anywhere}.modal-head button{flex-shrink:0}.modal.hidden,.message-frame.hidden{display:none}@media(max-width:760px){.modal{padding:10px}.modal-dialog,.modal-box,.modal-card{width:100%!important;max-height:calc(100dvh - 20px)!important;height:auto!important;border-radius:8px}.modal-content{padding:0 14px 14px}dialog{width:calc(100vw - 20px);max-height:calc(100dvh - 20px);padding:14px}}\n'

BOUNCE_CLEANER_CSS = (
    '.bc-overlay{position:fixed;inset:0;z-index:1250;background:rgba(15,23,42,.55);display:flex;align-items:center;justify-content:center;padding:16px}'
    '.bc-overlay.hidden{display:none!important}'
    '.bc-dialog{width:min(760px,100%);max-height:calc(100dvh - 32px);overflow:auto;background:#fff;color:#1e293b;border:1px solid #e2e8f0;border-radius:8px;padding:20px 22px;box-shadow:0 20px 60px rgba(15,23,42,.24);font:14px/1.55 system-ui,-apple-system,"Microsoft YaHei",sans-serif}'
    '.bc-head{display:flex;align-items:flex-start;justify-content:space-between;gap:12px;margin-bottom:12px;padding-bottom:12px;border-bottom:1px solid #e6eaf0}'
    '.bc-head h2{margin:0;font-size:17px;font-weight:650}.bc-head p{margin:4px 0 0;font-size:12px;color:#64748b}'
    '.bc-close{border:1px solid #dce2eb!important;background:#fff!important;color:#5c687c!important;border-radius:4px;min-height:30px!important;padding:4px 10px!important;cursor:pointer;font-size:13px}'
    '.bc-filters{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:12px}'
    '.bc-filters label{display:block;font-size:12px;color:#64748b;margin:0 0 4px!important}'
    '.bc-filters select,.bc-filters input{width:100%;min-height:36px!important;padding:6px 9px!important;border:1px solid #dce2eb;border-radius:4px;font:inherit;background:#fff;color:inherit}'
    '.bc-checks{display:flex;gap:16px;flex-wrap:wrap;margin:8px 0 14px;font-size:12.5px;color:#475569}'
    '.bc-checks label{display:inline-flex!important;align-items:center;gap:6px;margin:0!important;cursor:pointer;color:inherit}'
    '.bc-kpis{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-bottom:14px}'
    '.bc-kpi{padding:12px 14px;border:1px solid #e6eaf0;border-radius:6px;background:#f8fafc}'
    '.bc-kpi small{display:block;font-size:11.5px;color:#64748b;margin-bottom:4px}'
    '.bc-kpi strong{display:block;font-size:21px;font-weight:650;letter-spacing:-.3px}'
    '.bc-kpi .bc-sub{font-size:11px;color:#64748b;margin-top:2px}'
    '.bc-note{padding:10px 12px;border:1px solid #dbe6fb;border-left:3px solid #3c68cb;border-radius:5px;background:#f5f8ff;color:#475569;font-size:12px;margin-bottom:12px}'
    '.bc-section{margin-bottom:12px}.bc-section h3{margin:0 0 6px;font-size:13px;font-weight:600;color:#334155}'
    '.bc-table-wrap{max-height:170px;overflow:auto;border:1px solid #e6eaf0;border-radius:5px}'
    '.bc-table{width:100%;border-collapse:collapse;font-size:12px}'
    '.bc-table th,.bc-table td{padding:7px 9px;border-bottom:1px solid #edf1f5;text-align:left;vertical-align:top;overflow-wrap:anywhere}'
    '.bc-table th{background:#f8f9fc;color:#64748b;font-weight:600;white-space:nowrap}'
    '.bc-pill{display:inline-block;padding:1px 6px;border-radius:3px;font-size:11px;font-weight:600}'
    '.bc-pill.bounce{background:#fef2f2;color:#b84b53}.bc-pill.delayed{background:#fffbeb;color:#b45309}'
    '.bc-state{padding:24px 16px;text-align:center;color:#64748b;border:1px dashed #cbd5e1;border-radius:6px;margin:10px 0}'
    '.bc-error{padding:11px 13px;border:1px solid #f5c2c7;border-radius:5px;background:#fff5f6;color:#b84b53;font-size:12.5px;margin:10px 0}'
    '.bc-ok{padding:11px 13px;border:1px solid #a7f3d0;border-radius:5px;background:#ecfdf5;color:#065f46;font-size:12.5px;margin:10px 0}'
    '.bc-footer{display:flex;align-items:center;justify-content:flex-end;gap:8px;flex-wrap:wrap;margin-top:14px;padding-top:12px;border-top:1px solid #e6eaf0}'
    '.bc-footer .bc-danger{background:#b84b53!important;border-color:#b84b53!important;color:#fff!important}'
    '.bc-footer .bc-danger:hover{background:#9e3941!important;border-color:#9e3941!important}'
    '.bc-footer .bc-danger:disabled{opacity:.45!important;cursor:not-allowed}'
    'html[data-theme="dark"] .bc-dialog{background:#111827;color:#e5edf8;border-color:#1f2a3d}'
    'html[data-theme="dark"] .bc-head,html[data-theme="dark"] .bc-footer,html[data-theme="dark"] .bc-table-wrap,html[data-theme="dark"] .bc-table th,html[data-theme="dark"] .bc-table td{border-color:#1f2a3d}'
    'html[data-theme="dark"] .bc-kpi{background:#0f172a;border-color:#1f2a3d}'
    'html[data-theme="dark"] .bc-table th{background:#151e2f;color:#94a3b8}'
    'html[data-theme="dark"] .bc-note{background:#121b2c;border-color:#233452;border-left-color:#5b8af5;color:#cbd5e1}'
    'html[data-theme="dark"] .bc-filters select,html[data-theme="dark"] .bc-filters input{background:#0f172a;border-color:#26344a;color:#e5edf8}'
    'html[data-theme="dark"] .bc-close{background:#151e2f!important;border-color:#26344a!important;color:#cbd5e1!important}'
    'html[data-theme="dark"] .bc-error{background:#2b1215;border-color:#6b2128;color:#fca5a5}'
    'html[data-theme="dark"] .bc-ok{background:#0d281f;border-color:#1c5e48;color:#6ee7b7}'
    '@media(max-width:620px){.bc-filters,.bc-kpis{grid-template-columns:1fr}}'
)

BOUNCE_CLEANER_JS = r"""window.BounceCleaner=(()=>{
 const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const fmtSize=b=>{b=Number(b)||0;const u=['B','KB','MB','GB'];let i=0;while(b>=1024&&i<u.length-1){b/=1024;i++}return b.toFixed(i?2:0)+' '+u[i]};
 const apiBase=()=>{const p=location.pathname;const idx=p.indexOf('/mail-control/');return idx>=0?p.slice(0,idx+'/mail-control/'.length)+'api/':'/admin/mail-control/api/'};
 let root=null,busy=false,lastPreview=null,onCleanedCb=null,domainsLoaded=false;
 async function req(path,options){
  const r=await fetch(apiBase()+path,Object.assign({credentials:'same-origin',cache:'no-store'},options||{}));
  const j=await r.json().catch(()=>({error:r.statusText}));
  if(!r.ok)throw Error(j.error||r.statusText);
  return j;
 }
 function ensureDom(){
  if(root)return root;
  root=document.createElement('div');
  root.id='bc-overlay';
  root.className='bc-overlay hidden';
  root.setAttribute('role','dialog');
  root.setAttribute('aria-modal','true');
  root.setAttribute('aria-labelledby','bc-title');
  root.innerHTML=`<div class="bc-dialog">
   <div class="bc-head">
    <div><h2 id="bc-title">一键清理系统退信 / 延迟提醒邮件</h2><p>批量清除 Mail Delivery System / PostMaster 退信与延迟重试提醒，释放服务器物理磁盘与数据库索引空间</p></div>
    <button type="button" class="bc-close" id="bc-close" aria-label="关闭">关闭</button>
   </div>
   <div class="bc-filters">
    <div><label for="bc-domain">清理范围（域名）</label><select id="bc-domain"><option value="">全站所有域名</option></select></div>
    <div><label for="bc-mailbox">精确邮箱（可选，留空清理所选域名全部邮箱）</label><input id="bc-mailbox" type="email" placeholder="例如 support@qnnn.link"></div>
   </div>
   <div class="bc-checks">
    <label><input id="bc-include-delayed" type="checkbox" checked>同时清理延迟重试提醒（Delayed Mail / Postmaster Warning）</label>
    <label><input id="bc-reclaim-db" type="checkbox" checked>大批量清理后后台压缩索引文件回收磁盘空间</label>
   </div>
   <div id="bc-msg"></div>
   <div id="bc-body"><div class="bc-state">正在扫描系统退信…</div></div>
   <div class="bc-footer">
    <button type="button" class="secondary" id="bc-rescan">重新扫描</button>
    <button type="button" class="secondary" id="bc-cancel">取消</button>
    <button type="button" class="bc-danger" id="bc-confirm" disabled>确认永久清理</button>
   </div>
  </div>`;
  document.body.appendChild(root);
  const close=()=>{if(busy)return;root.classList.add('hidden')};
  root.querySelector('#bc-close').onclick=close;
  root.querySelector('#bc-cancel').onclick=close;
  root.onclick=e=>{if(e.target===root)close()};
  document.addEventListener('keydown',e=>{if(e.key==='Escape'&&root&&!root.classList.contains('hidden'))close()});
  root.querySelector('#bc-rescan').onclick=()=>preview();
  root.querySelector('#bc-domain').onchange=()=>preview();
  root.querySelector('#bc-include-delayed').onchange=()=>preview();
  root.querySelector('#bc-mailbox').onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();preview()}};
  root.querySelector('#bc-confirm').onclick=()=>executeCleanup();
  return root;
 }
 function setBusy(v){
  busy=v;
  if(!root)return;
  ['#bc-close','#bc-cancel','#bc-rescan','#bc-domain','#bc-mailbox','#bc-include-delayed','#bc-reclaim-db'].forEach(s=>{const el=root.querySelector(s);if(el)el.disabled=v});
  const btn=root.querySelector('#bc-confirm');
  if(btn)btn.disabled=v||!lastPreview||!Number(lastPreview.total_count||0);
 }
 async function loadDomains(){
  if(domainsLoaded||!root)return;
  try{
   const j=await req('domains');
   const sel=root.querySelector('#bc-domain');
   const cur=sel.value;
   sel.innerHTML='<option value="">全站所有域名</option>'+(j.domains||[]).map(d=>`<option value="${esc(d.name)}">${esc(d.name)}</option>`).join('');
   if(cur)sel.value=cur;
   domainsLoaded=true;
  }catch(_){}
 }
 async function preview(){
  ensureDom();
  const body=root.querySelector('#bc-body');
  const msg=root.querySelector('#bc-msg');
  msg.innerHTML='';
  lastPreview=null;
  setBusy(true);
  body.innerHTML='<div class="bc-state">正在扫描系统退信与延迟通知，请稍候…</div>';
  try{
   const params=new URLSearchParams({
    domain:root.querySelector('#bc-domain').value.trim(),
    mailbox:root.querySelector('#bc-mailbox').value.trim(),
    include_delayed:root.querySelector('#bc-include-delayed').checked?'1':'0'
   });
   const d=await req('bounces/preview?'+params.toString());
   lastPreview=d;
   if(!d.total_count){
    body.innerHTML='<div class="bc-state">当前范围内没有检测到系统退信或延迟提醒邮件，无需清理。</div>';
    root.querySelector('#bc-confirm').textContent='无需清理';
    return;
   }
   const boxesHtml=(d.mailboxes||[]).slice(0,15).map(b=>{
    const fldStr=Object.entries(b.folders||{}).map(([k,v])=>`${k}: ${v}`).join(' · ');
    return `<tr><td><b>${esc(b.mailbox)}</b></td><td>${Number(b.count).toLocaleString()} 封</td><td>${esc(fmtSize(b.bytes))}</td><td><small>${esc(fldStr)}</small></td></tr>`;
   }).join('');
   const samplesHtml=(d.samples||[]).map(s=>`<tr><td><span class="bc-pill ${s.kind==='delayed'?'delayed':'bounce'}">${s.kind==='delayed'?'延迟提醒':'硬退信'}</span></td><td>${esc(s.subject)}</td><td>${esc(s.from||'—')}</td><td>${Number(s.count).toLocaleString()}</td></tr>`).join('');
   body.innerHTML=`
    <div class="bc-kpis">
     <div class="bc-kpi"><small>匹配系统退信总数</small><strong style="color:#b84b53">${Number(d.total_count).toLocaleString()} 封</strong><div class="bc-sub">退信失败 ${Number(d.hard_bounce_count||0).toLocaleString()} · 延迟提醒 ${Number(d.delayed_count||0).toLocaleString()}</div></div>
     <div class="bc-kpi"><small>预计释放邮件空间</small><strong>${esc(fmtSize(d.total_bytes))}</strong><div class="bc-sub">同时清理 Maildir 物理文件与索引</div></div>
     <div class="bc-kpi"><small>涉及邮箱数量</small><strong>${Number(d.mailboxes_count||0).toLocaleString()} 个</strong><div class="bc-sub">扫描耗时 ${esc(d.elapsed_ms)} ms</div></div>
    </div>
    <div class="bc-note"><b>防误删保护已启用：</b>仅清理标准系统退信与延迟投递通知；已自动排除 <code>postmaster@</code> 正常站内公告、业务告警邮件及所有 <code>Re:/Fwd:</code> 人工回复邮件。</div>
    <div class="bc-section"><h3>受影响邮箱分布（Top ${Math.min(15,(d.mailboxes||[]).length)}）</h3><div class="bc-table-wrap"><table class="bc-table"><thead><tr><th>邮箱</th><th>数量</th><th>体积</th><th>文件夹</th></tr></thead><tbody>${boxesHtml}</tbody></table></div></div>
    <div class="bc-section"><h3>命中主题 / 发件人样本确认</h3><div class="bc-table-wrap"><table class="bc-table"><thead><tr><th>类型</th><th>主题</th><th>发件人</th><th>封数</th></tr></thead><tbody>${samplesHtml}</tbody></table></div></div>`;
   root.querySelector('#bc-confirm').textContent=`确认永久清理 ${Number(d.total_count).toLocaleString()} 封退信（约 ${fmtSize(d.total_bytes)}）`;
  }catch(err){
   body.innerHTML=`<div class="bc-error">扫描系统退信失败：${esc(err.message)}</div>`;
   root.querySelector('#bc-confirm').textContent='确认永久清理';
  }finally{
   setBusy(false);
  }
 }
 async function executeCleanup(){
  if(busy||!lastPreview||!lastPreview.total_count)return;
  const total=Number(lastPreview.total_count||0),bytes=fmtSize(lastPreview.total_bytes);
  if(!window.confirm(`确定永久删除匹配的 ${total.toLocaleString()} 封系统退信/延迟通知（预计释放 ${bytes}）吗？此操作将直接从对应邮箱永久清除，不可恢复。`))return;
  const msg=root.querySelector('#bc-msg');
  const btn=root.querySelector('#bc-confirm');
  msg.innerHTML='';
  setBusy(true);
  btn.textContent='正在通过 Dovecot 批量清理中，请稍候…';
  try{
   const res=await req('bounces/cleanup',{
    method:'POST',
    headers:{'Content-Type':'application/json'},
    body:JSON.stringify({
     confirm:true,
     domain:root.querySelector('#bc-domain').value.trim(),
     mailbox:root.querySelector('#bc-mailbox').value.trim(),
     include_delayed:root.querySelector('#bc-include-delayed').checked,
     reclaim_db:root.querySelector('#bc-reclaim-db').checked
    })
   });
   const errNote=(res.errors&&res.errors.length)?`<br>部分异常：${esc(res.errors.slice(0,3).join('；'))}`:'';
   const vacNote=res.vacuum_scheduled?'；索引库已安排后台压缩回收空间':'';
   msg.innerHTML=`<div class="bc-ok"><b>清理完成：</b>已永久删除 <b>${Number(res.deleted_count||0).toLocaleString()}</b> 封系统退信，释放约 <b>${esc(fmtSize(res.freed_bytes))}</b>（涉及 ${Number(res.mailboxes_cleaned||0)} 个邮箱，耗时 ${esc(res.elapsed_ms)} ms${vacNote}）。${errNote}</div>`;
   if(typeof onCleanedCb==='function'){try{onCleanedCb(res)}catch(_){}}
   await preview();
   if(!lastPreview||!lastPreview.total_count){
    root.querySelector('#bc-body').innerHTML='<div class="bc-state">所选范围内的系统退信已全部清理干净。</div>';
   }
  }catch(err){
   msg.innerHTML=`<div class="bc-error">清理失败：${esc(err.message)}</div>`;
   setBusy(false);
   btn.textContent='重试清理';
  }
 }
 async function open(opts={}){
  ensureDom();
  onCleanedCb=typeof opts.onCleaned==='function'?opts.onCleaned:null;
  root.classList.remove('hidden');
  await loadDomains();
  root.querySelector('#bc-domain').value=opts.domain||'';
  root.querySelector('#bc-mailbox').value=opts.mailbox||'';
  root.querySelector('#bc-include-delayed').checked=opts.includeDelayed!==false;
  await preview();
 }
 return {open,preview};
})();
"""

NAVIGATION_JS = '(function () {\n  \'use strict\';\n  var rootPath = \'/admin/mail-control/\';\n  var entries = [\n    {label: \'全局邮件查询\', path: \'global/\', icon: \'fa-search\'},\n    {label: \'发送邮件查询\', path: \'sent/\', icon: \'fa-share-square\'},\n    {label: \'投递护航\', path: \'deliverability/\', icon: \'fa-shield-alt\'},\n    {label: \'邮件控制\', path: \'\', icon: \'fa-envelope\'},\n    {label: \'自定义发件\', path: \'custom-send/\', icon: \'fa-paper-plane\'},\n    {label: \'附件与存储\', path: \'storage/\', icon: \'fa-hdd\'},\n    {label: \'批量邮箱\', path: \'accounts/\', icon: \'fa-users\'},\n    {label: \'邮件营销\', path: \'marketing/\', icon: \'fa-bullhorn\'},\n    {label: \'发件 API\', path: \'marketing/?tab=api\', icon: \'fa-code\'},\n    {label: \'云笔记管理\', path: \'notes/\', icon: \'fa-book\'}\n  ];\n\n  function selected(item) {\n    var current = location.pathname.replace(/\\/+$/, \'\') || \'/\';\n    var target = new URL(rootPath + item.path, location.origin);\n    if (item.path === \'marketing/?tab=api\') {\n      return current === target.pathname.replace(/\\/+$/, \'\') && new URLSearchParams(location.search).get(\'tab\') === \'api\';\n    }\n    if (item.path === \'marketing/\') {\n      return current.indexOf(rootPath + \'marketing\') === 0 && new URLSearchParams(location.search).get(\'tab\') !== \'api\';\n    }\n    return current === target.pathname.replace(/\\/+$/, \'\');\n  }\n\n  function installLinks(sidebar) {\n    var list = sidebar.querySelector(\'.nav-sidebar\');\n    // The original admin template exposes this link only to global administrators.\n    if (!list || !list.querySelector(\'a[href="/admin/admin/list"]\') || list.querySelector(\'[data-mail-control-nav]\')) return false;\n    var domain = list.querySelector(\'a[href="/admin/domain"]\');\n    var before = domain ? domain.closest(\'li\').nextElementSibling : null;\n    var heading = document.createElement(\'li\');\n    heading.className = \'nav-header text-uppercase text-primary\';\n    heading.dataset.mailControlNav = \'header\';\n    heading.setAttribute(\'role\', \'none\');\n    heading.textContent = \'邮件工具\';\n    list.insertBefore(heading, before);\n    entries.forEach(function (item) {\n      var li = document.createElement(\'li\');\n      li.className = \'nav-item\';\n      li.dataset.mailControlNav = item.path || \'control\';\n      li.setAttribute(\'role\', \'none\');\n      var link = document.createElement(\'a\');\n      link.href = rootPath + item.path;\n      link.className = \'nav-link\' + (selected(item) ? \' active\' : \'\');\n      link.setAttribute(\'role\', \'menuitem\');\n      if (selected(item)) link.setAttribute(\'aria-current\', \'page\');\n      var icon = document.createElement(\'i\');\n      icon.className = \'nav-icon fa \' + item.icon;\n      icon.setAttribute(\'aria-hidden\', \'true\');\n      var label = document.createElement(\'p\');\n      label.textContent = item.label;\n      link.append(icon, label);\n      li.appendChild(link);\n      list.insertBefore(li, before);\n    });\n    var webmailLink = list.querySelector(\'a[href="/webmail"], a[href="/webmail/"]\');\n    if (webmailLink && !list.querySelector(\'a[href="/notes/"]\')) {\n      var nli = document.createElement(\'li\');\n      nli.className = \'nav-item\';\n      nli.dataset.mailControlNav = \'user-notes\';\n      nli.setAttribute(\'role\', \'none\');\n      var nlink = document.createElement(\'a\');\n      nlink.href = \'/notes/\';\n      nlink.className = \'nav-link\';\n      nlink.setAttribute(\'role\', \'menuitem\');\n      var nicon = document.createElement(\'i\');\n      nicon.className = \'nav-icon fa fa-book-open\';\n      nicon.setAttribute(\'aria-hidden\', \'true\');\n      var nlabel = document.createElement(\'p\');\n      nlabel.textContent = \'我的云笔记\';\n      nlink.append(nicon, nlabel);\n      nli.appendChild(nlink);\n      var wli = webmailLink.closest(\'li\');\n      if (wli && wli.parentNode) wli.parentNode.insertBefore(nli, wli.nextSibling);\n    }\n    return true;\n  }\n\n  function safeSidebar(source) {\n    var sidebar = source.cloneNode(true);\n    sidebar.querySelectorAll(\'a[href]\').forEach(function(link){\n      var url=new URL(link.getAttribute(\'href\'),location.origin);\n      if(url.origin===location.origin && url.pathname.indexOf(\'/admin/antispam\')===0){link.href=\'/admin/antispam/\';link.removeAttribute(\'target\');link.removeAttribute(\'data-clicked\');}\n    });\n    sidebar.querySelectorAll(\'script, style, iframe, form\').forEach(function (node) { node.remove(); });\n    sidebar.querySelectorAll(\'*\').forEach(function (node) {\n      Array.from(node.attributes).forEach(function (attribute) {\n        if (/^on/i.test(attribute.name)) node.removeAttribute(attribute.name);\n      });\n    });\n    sidebar.querySelectorAll(\'a.active\').forEach(function (link) { link.classList.remove(\'active\'); link.removeAttribute(\'aria-current\'); });\n    return sidebar;\n  }\n\n  async function toolShell() {\n    if (document.getElementById(\'mail-control-side-nav\')) return;\n    var response = await (window.flowNavigationResponse || fetch(\'/admin/domain\', {cache: \'no-store\', credentials: \'same-origin\'}));\n    if (!response) response = await fetch(\'/admin/domain\', {cache: \'no-store\', credentials: \'same-origin\'});\n    if (!response.ok || new URL(response.url).pathname.indexOf(\'/admin/\') !== 0) throw Error(\'管理导航加载失败\');\n    var original = new DOMParser().parseFromString(await response.text(), \'text/html\');\n    var source = original.querySelector(\'.sidebar\');\n    if (!source) throw Error(\'管理导航加载失败\');\n    var sidebar = safeSidebar(source);\n    if (!installLinks(sidebar)) return;\n\n    var host = document.createElement(\'aside\');\n    host.id = \'mail-control-side-nav\';\n    host.setAttribute(\'aria-label\', \'Mailu 导航\');\n    var shadow = host.attachShadow({mode: \'open\'});\n    // Shadow styles keep the Mailu framework from changing the tool forms and dialogs.\n    original.querySelectorAll(\'head link[rel="stylesheet"]\').forEach(function (link) {\n      var url = new URL(link.getAttribute(\'href\'), location.origin);\n      if (url.pathname.indexOf(\'/admin/mail-control/ui/\') === 0) return;\n      if (url.origin !== location.origin) return;\n      var copy = document.createElement(\'link\');\n      copy.rel = \'stylesheet\';\n      copy.href = url.href;\n      copy.onload = function () {\n        // Chrome does not register @font-face rules contained only in a shadow tree.\n        var rules;\n        try { rules = Array.from(copy.sheet.cssRules); } catch (error) { return; }\n        rules.filter(function (rule) {\n          return rule.type === CSSRule.FONT_FACE_RULE;\n        }).forEach(function (rule) {\n          try {\n          var family = rule.style.getPropertyValue(\'font-family\').replace(/^"|"$/g, \'\');\n          var source = rule.style.getPropertyValue(\'src\').replace(/url\\(([\'"]?)(.*?)\\1\\)/g, function (match, quote, value) {\n            var fontUrl = new URL(value, url.href);\n            if (fontUrl.origin !== location.origin) throw Error(\'Font origin is not allowed\');\n            return \'url(\' + JSON.stringify(fontUrl.href) + \')\';\n          });\n          var font = new FontFace(family, source, {\n            style: rule.style.getPropertyValue(\'font-style\') || \'normal\',\n            weight: rule.style.getPropertyValue(\'font-weight\') || \'normal\',\n            display: \'swap\'\n          });\n          document.fonts.add(font);\n          font.load().catch(function () {});\n          } catch (error) {}\n        });\n      };\n      shadow.appendChild(copy);\n    });\n    var style = document.createElement(\'style\');\n    style.textContent = \':host{display:block;font:14px system-ui,sans-serif;color:#c2c7d0;background:#343a40;letter-spacing:0}.sidebar{height:calc(100% - 58px);padding:0 8px;overflow-y:auto!important}.brand{height:58px;display:flex;align-items:center;padding:0 20px;border-bottom:1px solid #4b545c;font-size:20px;color:#fff;text-decoration:none}.nav-sidebar{list-style:none;padding:0;margin:0}.nav-sidebar .nav-header{font-size:12px;padding:10px 12px 6px;color:#8db3d8!important}.nav-sidebar .nav-link{display:flex;align-items:center;gap:8px;margin-bottom:3px;padding:8px 12px;border-radius:4px;color:#c2c7d0;text-decoration:none;white-space:normal}.nav-sidebar .nav-link:hover,.nav-sidebar .nav-link:focus-visible{background:#ffffff1a;color:#fff}.nav-sidebar .nav-link.active{background:#007bff;color:#fff}.nav-sidebar .nav-icon{flex:none;width:22px;text-align:center}.nav-sidebar p{margin:0;line-height:20px;overflow-wrap:anywhere}.user-panel .info{min-width:0}.user-panel .info a{color:#c2c7d0;overflow-wrap:anywhere}.user-panel{border-bottom:1px solid #4b545c}.close-nav{display:none;position:absolute;right:8px;top:11px;width:36px;height:36px;border:0;background:transparent;color:white;cursor:pointer;font:26px system-ui}.close-nav:focus-visible{outline:2px solid #fff}@media(max-width:900px){.close-nav{display:block}}\';\n    shadow.appendChild(style);\n    var flowStyle = document.createElement("style");\n    flowStyle.dataset.flowSidebar = "true";\n    flowStyle.textContent = \'/* Shared native/Shadow DOM sidebar. Existing menu nodes and permissions stay intact. */\\n:host {\\n  --flow-text:#2d3544; --flow-muted:#68788e; --flow-line:#e6eaf0;\\n  --flow-blue:#3c68cb; --flow-blue-soft:#edf2fc; --flow-sidebar:#f9fafc;\\n  display:block; width:194px!important; color:var(--flow-text); background:var(--flow-sidebar)!important;\\n  font:14px/1.5 Inter,"Noto Sans SC","Microsoft YaHei",system-ui,sans-serif;\\n  letter-spacing:0; color-scheme:light;\\n}\\n.flow-sidebar-surface { --flow-text:#2d3544; --flow-muted:#68788e; --flow-line:#e6eaf0; --flow-blue:#3c68cb; --flow-blue-soft:#edf2fc; --flow-sidebar:#f9fafc; }\\n.flow-sidebar-surface, :host { box-shadow:none!important; border-right:1px solid var(--flow-line)!important; }\\n:host *, .flow-sidebar-surface * { box-sizing:border-box; letter-spacing:0; }\\n:host .brand, .flow-sidebar-surface .brand-link {\\n  display:flex!important; align-items:center; gap:10px; height:74px; min-height:74px;\\n  padding:0 20px!important; margin:0; color:var(--flow-text)!important; background:var(--flow-sidebar)!important;\\n  border-bottom:1px solid var(--flow-line)!important; font-size:22px!important; font-weight:650;\\n  line-height:1.2; text-decoration:none; white-space:normal;\\n}\\n.flow-sidebar-surface .brand-link .brand-image { float:none; max-height:25px; width:25px; height:25px; margin:0!important; opacity:1; border-radius:4px; box-shadow:none!important; }\\n.flow-sidebar-surface .brand-link .brand-text { margin:0!important; font-weight:650!important; font-size:22px; }\\n:host .brand i, .flow-sidebar-surface .brand-link>i { color:var(--flow-blue); font-size:22px; }\\n:host .sidebar, .flow-sidebar-surface .sidebar {\\n  display:flex!important; flex-direction:column; height:calc(100dvh - 74px)!important;\\n  min-height:0; padding:0 9px!important; overflow-x:hidden!important; overflow-y:auto!important;\\n  scrollbar-width:thin; scrollbar-color:#cad4e6 transparent;\\n}\\n:host .sidebar>nav, .flow-sidebar-surface .sidebar>nav { flex:1 0 auto; min-width:0; margin:0!important; padding:0; }\\n:host .nav-sidebar, .flow-sidebar-surface .nav-sidebar { width:100%!important; margin:0; padding:0; list-style:none; display:flex; flex-direction:column; }\\n:host .nav-sidebar>.nav-item, .flow-sidebar-surface .nav-sidebar>.nav-item { width:100%; margin:0; }\\n:host .nav-sidebar .nav-header, .flow-sidebar-surface .nav-sidebar .nav-header {\\n  padding:17px 10px 7px!important; margin:0; color:var(--flow-muted)!important; background:none!important;\\n  font-size:12px!important; font-weight:500; line-height:18px; text-transform:none!important;\\n}\\n:host .nav-sidebar .nav-link, .flow-sidebar-surface .nav-sidebar .nav-link {\\n  position:relative; display:flex!important; align-items:center; gap:10px; min-height:36px;\\n  width:100%!important; padding:7px 10px!important; margin:0 0 2px!important; border:0!important;\\n  border-radius:4px!important; background:transparent; color:var(--flow-muted)!important;\\n  font-size:14px!important; font-weight:400; line-height:22px; text-decoration:none;\\n  white-space:normal; box-shadow:none!important;\\n}\\n:host .nav-sidebar .nav-link:hover, :host .nav-sidebar .nav-link:focus-visible,\\n.flow-sidebar-surface .nav-sidebar .nav-link:hover, .flow-sidebar-surface .nav-sidebar .nav-link:focus-visible { background:#eef1f7!important; color:var(--flow-text)!important; }\\n:host .nav-sidebar .nav-link.active, .flow-sidebar-surface .nav-sidebar .nav-link.active {\\n  background:var(--flow-blue-soft)!important; color:var(--flow-blue)!important; font-weight:600;\\n}\\n:host .nav-sidebar .nav-link.active:before, .flow-sidebar-surface .nav-sidebar .nav-link.active:before {\\n  content:""; position:absolute; left:0; top:8px; bottom:8px; width:2px; border-radius:2px; background:var(--flow-blue);\\n}\\n:host .nav-sidebar .nav-icon, .flow-sidebar-surface .nav-sidebar .nav-icon {\\n  flex:none; width:18px!important; min-width:18px; margin:0!important; text-align:center; font-size:16px!important;\\n}\\n:host .nav-sidebar p, .flow-sidebar-surface .nav-sidebar p { display:block!important; width:auto!important; min-width:0; margin:0!important; line-height:22px; overflow-wrap:anywhere; }\\n:host .nav-sidebar p .text-xs, .flow-sidebar-surface .nav-sidebar p .text-xs { font-size:10px!important; margin-left:3px; }\\n:host .user-panel, .flow-sidebar-surface .user-panel {\\n  display:flex!important; align-items:center; gap:9px; flex:none; min-height:58px;\\n  padding:12px 3px!important; margin:0 3px 2px!important; border-bottom:1px solid var(--flow-line)!important;\\n  white-space:normal; overflow:visible;\\n}\\n:host .user-panel .image, .flow-sidebar-surface .user-panel .image { padding:0; flex:none; }\\n:host .user-panel .image>div, .flow-sidebar-surface .user-panel .image>div {\\n  display:grid; place-items:center; width:28px; height:28px; border-radius:6px; background:#eaf0fb!important; box-shadow:none!important;\\n}\\n:host .user-panel .image i, .flow-sidebar-surface .user-panel .image i { font-size:14px!important; color:var(--flow-blue)!important; }\\n:host .user-panel .info, .flow-sidebar-surface .user-panel .info { min-width:0; padding:0; flex:1; }\\n:host .user-panel .info a, .flow-sidebar-surface .user-panel .info a {\\n  color:var(--flow-text)!important; font-size:12px; line-height:18px; text-decoration:none; overflow-wrap:anywhere;\\n}\\n:host .close-nav { display:none; position:absolute; top:20px; right:8px; width:32px; height:32px; padding:0; border:0; border-radius:4px; background:transparent; color:var(--flow-muted)!important; font:25px/1 system-ui; cursor:pointer; }\\n:host .close-nav:hover { background:#eef1f7; color:var(--flow-text)!important; }\\n:host a:focus-visible, :host button:focus-visible,\\n.flow-sidebar-surface a:focus-visible, .flow-sidebar-surface button:focus-visible { outline:2px solid var(--flow-blue)!important; outline-offset:2px; }\\n@media(max-width:900px) {\\n  :host { width:236px!important; }\\n  :host .close-nav { display:block; }\\n  :host .brand { padding-right:45px!important; }\\n}\\n\';\n    shadow.appendChild(flowStyle);\n    var brand = document.createElement(\'a\');\n    brand.className = \'brand\';\n    brand.href = \'/admin/domain\';\n    brand.textContent = \'Mailu\';\n    var close = document.createElement(\'button\');\n    close.type = \'button\';\n    close.className = \'close-nav\';\n    close.textContent = \'\\u00d7\';\n    close.title = \'关闭导航\';\n    close.setAttribute(\'aria-label\', \'关闭导航\');\n    shadow.append(brand, close, sidebar);\n\n    var layout = document.createElement(\'style\');\n    layout.id = \'mail-control-shell-style\';\n    layout.textContent = \'body.mail-control-shell{margin-left:194px;min-width:0}#mail-control-side-nav{position:fixed;inset:0 auto 0 0;width:194px;height:100dvh;z-index:1000}body.mail-control-shell>header{background:#fff;color:#17212b;border-bottom:1px solid #d9e1e8}body.mail-control-shell>header a{color:#1677a8}body.mail-control-shell>main{min-width:0}#mail-control-nav-toggle{display:none}#mail-control-nav-backdrop{display:none}@media(max-width:900px){body.mail-control-shell{margin-left:0;padding-top:44px}#mail-control-side-nav{transform:translateX(-100%);transition:transform .15s ease}body.mail-control-nav-open #mail-control-side-nav{transform:translateX(0)}#mail-control-nav-toggle{display:flex;align-items:center;gap:10px;position:fixed;top:0;left:0;right:0;height:44px;z-index:900;width:100%;border:0;border-bottom:1px solid #d9e1e8;border-radius:0;background:#fff;color:#17212b;padding:0 14px;font:14px system-ui;cursor:pointer}#mail-control-nav-toggle .menu-symbol{font-size:22px;line-height:1}body.mail-control-nav-open #mail-control-nav-backdrop{display:block;position:fixed;inset:0;z-index:999;background:#0006;border:0;width:100%;height:100%;border-radius:0}}@media(prefers-reduced-motion:reduce){#mail-control-side-nav{transition:none}}\';\n    var toggle = document.createElement(\'button\');\n    toggle.id = \'mail-control-nav-toggle\';\n    toggle.type = \'button\';\n    toggle.title = \'打开导航\';\n    toggle.setAttribute(\'aria-label\', \'打开导航\');\n    toggle.setAttribute(\'aria-controls\', host.id);\n    toggle.setAttribute(\'aria-expanded\', \'false\');\n    toggle.innerHTML = \'<span class="menu-symbol" aria-hidden="true">&#9776;</span><span>Mailu</span>\';\n    var backdrop = document.createElement(\'button\');\n    backdrop.id = \'mail-control-nav-backdrop\';\n    backdrop.type = \'button\';\n    backdrop.setAttribute(\'aria-label\', \'关闭导航\');\n    var inertContent = [];\n    function opened(value) {\n      document.body.classList.toggle(\'mail-control-nav-open\', value);\n      toggle.setAttribute(\'aria-expanded\', String(value));\n      if (value) inertContent = Array.from(document.body.children).filter(function (node) {\n        if (node === host || node === backdrop || node === toggle || node.tagName === \'SCRIPT\') return;\n        return !node.inert;\n      });\n      inertContent.forEach(function (node) { node.inert = value; });\n      if (!value) inertContent = [];\n      if (value) close.focus();\n      else toggle.focus();\n    }\n    toggle.onclick = function () { opened(true); };\n    close.onclick = backdrop.onclick = function () { opened(false); };\n    document.addEventListener(\'keydown\', function (event) { if (event.key === \'Escape\' && document.body.classList.contains(\'mail-control-nav-open\')) opened(false); });\n    document.head.appendChild(layout);\n    document.body.classList.add(\'mail-control-shell\');\n    document.body.prepend(host, toggle, backdrop);\n  }\n\n  function init() {\n    if (window.self !== window.top || new URLSearchParams(location.search).get(\'embedded\') === \'1\') return;\n    var sidebar = document.querySelector(\'.main-sidebar .sidebar\');\n    if (sidebar) { installLinks(sidebar); return; }\n    if (location.pathname.indexOf(rootPath) !== 0 && location.pathname.indexOf(\'/admin/antispam/\') !== 0) return;\n    toolShell().catch(function (error) { console.warn(error.message); });\n  }\n  if (document.querySelector(\'.main-sidebar .sidebar\') || document.querySelector(\'body > main\') || document.getElementById(\'mainUI\')) init();\n  else if (document.readyState === \'loading\') document.addEventListener(\'DOMContentLoaded\', init);\n  else init();\n})();\n'



FLOW_UI_ASSETS = {'flow-tools.css': '/* Selected Mailu theme: 秩序蓝白. Loaded only by the mail-control tools. */\nbody.flow-tools {\n  --ink: #2d3544;\n  --muted: #8390a6;\n  --line: #e6eaf0;\n  --accent: #3c68cb;\n  --accent-dark: #315bb7;\n  --accent-soft: #edf2fc;\n  --green: #3c68cb;\n  --green-dark: #315bb7;\n  --green-soft: #edf2fc;\n  --danger: #b84b53;\n  --bg: #fff;\n  --card: #fff;\n  --ok: #2e7d60;\n  color-scheme: light;\n  color: var(--ink);\n  background: var(--bg);\n  font: 14px/1.5 system-ui, -apple-system, "Segoe UI", "Microsoft YaHei", sans-serif;\n  min-width: 0;\n}\nbody.flow-tools *, body.flow-tools *::before, body.flow-tools *::after { box-sizing: border-box; }\nbody.flow-tools.mail-control-shell { margin-left:194px!important; }\nbody.flow-tools #mail-control-nav-toggle { background:#fff; color:#68788e; }\n@media(max-width:900px) { body.flow-tools.mail-control-shell { margin-left:0!important; padding-top:44px; } }\nhtml.flow-embedded-surface body.flow-tools.mail-control-shell { margin-left:0!important; padding-top:0; }\nbody.flow-tools > header {\n  padding: 20px 24px 17px;\n  color: var(--ink);\n  background: #fff;\n  border-bottom: 1px solid var(--line);\n}\nbody.flow-tools > header h1 { margin: 5px 0 0; font-size: 23px; font-weight: 650; letter-spacing: -.35px; line-height: 1.35; }\nbody.flow-tools > header p { color: var(--muted); margin: 6px 0 0; font-size: 12px; }\nbody.flow-tools > header .crumb { margin: 0 0 6px; font-size: 12px; }\nbody.flow-tools > header a { color: var(--accent); font-size: 12px; text-decoration: none; margin-bottom: 0; }\nbody.flow-tools main {\n  width: 100%; max-width: 1600px; min-width: 0;\n  margin: 0 auto; padding: 22px 24px 32px;\n}\nbody.flow-tools.embedded main { padding: 18px 22px; }\nbody.flow-tools h2 { font-size: 16px; font-weight: 650; line-height: 1.4; }\nbody.flow-tools h3 { font-size: 14px; font-weight: 600; line-height: 1.5; }\nbody.flow-tools .panel {\n  min-width: 0; padding: 18px; margin-bottom: 16px;\n  background: #fff; border: 1px solid var(--line); border-radius: 5px; box-shadow: none;\n}\nbody.flow-tools .panel h2 { margin: 0 0 14px; font-size: 16px; }\nbody.flow-tools .grid { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 18px; align-items: start; }\nbody.flow-tools .grid > *, body.flow-tools .row > *, body.flow-tools .fields > *, body.flow-tools .form-grid > * { min-width: 0; }\nbody.flow-tools .fields { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px 16px; }\nbody.flow-tools .fields .wide { grid-column: 1 / -1; }\nbody.flow-tools label, body.flow-tools label.field { font-size: 12px; color: #627087; margin: 10px 0 6px; }\nbody.flow-tools .fields label { margin-top: 0; }\nbody.flow-tools input:not([type=checkbox]):not([type=radio]):not([type=hidden]):not([type=range]),\nbody.flow-tools select, body.flow-tools textarea {\n  max-width: 100%; min-width: 0; min-height: 39px; height: auto;\n  padding: 8px 10px; border: 1px solid #dce2eb; border-radius: 4px;\n  font: inherit; color: var(--ink); background: #fff; box-shadow: none;\n}\nbody.flow-tools textarea { line-height: 1.65; resize: vertical; }\nbody.flow-tools input::placeholder, body.flow-tools textarea::placeholder { color: #99a3b3; }\nbody.flow-tools input[type=checkbox], body.flow-tools input[type=radio] {\n  width: 16px; height: 16px; min-width: 16px; padding: 0; margin: 0;\n  vertical-align: middle; accent-color: var(--accent); cursor: pointer;\n}\nbody.flow-tools input:focus-visible, body.flow-tools select:focus-visible,\nbody.flow-tools textarea:focus-visible, body.flow-tools .editor:focus-visible {\n  outline: 2px solid #3c68cb33; outline-offset: 1px; border-color: #6f90d9;\n}\nbody.flow-tools button {\n  min-height: 37px; max-width: 100%; padding: 8px 13px; margin-top: 0;\n  border: 1px solid var(--accent); border-radius: 4px;\n  background: var(--accent); color: #fff; font-family: inherit; font-size: 13px; line-height: 1.4;\n  cursor: pointer; white-space: normal;\n}\nbody.flow-tools button:hover { background: var(--accent-dark); border-color: var(--accent-dark); color: #fff; }\nbody.flow-tools button.secondary,\nbody.flow-tools .pager button,\nbody.flow-tools button.close,\nbody.flow-tools button.modal-close,\nbody.flow-tools .modal-head > button {\n  color: #5c687c !important; background: #fff !important; border: 1px solid #dce2eb;\n}\nbody.flow-tools button.secondary:hover,\nbody.flow-tools .pager button:hover,\nbody.flow-tools .modal-head > button:hover { color: var(--accent) !important; background: #f6f8fc !important; border-color: #b9cbed; }\nbody.flow-tools button.danger { border-color: #edcbd0; background: #fff; color: var(--danger); }\nbody.flow-tools button.danger:hover { color: #9e3941; border-color: #dca6ad; background: #fff5f6; }\nbody.flow-tools button:disabled { opacity: .45; cursor: not-allowed; }\nbody.flow-tools button:focus-visible, body.flow-tools a:focus-visible, body.flow-tools summary:focus-visible { outline: 2px solid #7998df; outline-offset: 2px; }\nbody.flow-tools button.small { min-height: 30px; padding: 5px 9px; font-size: 12px; }\nbody.flow-tools a { color: var(--accent); }\nbody.flow-tools .toolbar, body.flow-tools .actions, body.flow-tools .send-actions,\nbody.flow-tools .modal-actions, body.flow-tools .check-row, body.flow-tools .switch-row {\n  gap: 8px; flex-wrap: wrap;\n}\nbody.flow-tools .toolbar { margin: 14px 0; }\nbody.flow-tools .toolbar input, body.flow-tools .toolbar select { min-width: 0; }\nbody.flow-tools .toolbar label, body.flow-tools .check-row label,\nbody.flow-tools .switch-row label, body.flow-tools .check, body.flow-tools .radio-row label { font-size: 12px; }\nbody.flow-tools .check, body.flow-tools .check-row label, body.flow-tools .switch-row label,\nbody.flow-tools .radio-row label { gap: 7px; }\nbody.flow-tools .check-row { gap: 12px 18px; }\nbody.flow-tools .muted, body.flow-tools .meta, body.flow-tools .hint,\nbody.flow-tools .status:not(.error):not(.ok), body.flow-tools .file-list { color: var(--muted); font-size: 12px; }\nbody.flow-tools .hint { margin: 6px 0; line-height: 1.6; }\nbody.flow-tools .error, body.flow-tools .failure { color: var(--danger); }\nbody.flow-tools .ok, body.flow-tools .success { color: #2e7d60; }\nbody.flow-tools .summary, body.flow-tools .sender, body.flow-tools .result { font-size: 13px; overflow-wrap: anywhere; }\nbody.flow-tools .summary { background: #f7f8fb; border-color: var(--line); }\nbody.flow-tools .scroll, body.flow-tools .table-wrap { min-width: 0; max-width: 100%; overflow: auto; border-color: var(--line); border-radius: 4px; }\nbody.flow-tools table { width: 100%; border-collapse: collapse; font-size: 13px; }\nbody.flow-tools th, body.flow-tools td { padding: 11px 10px; border-bottom: 1px solid var(--line); }\nbody.flow-tools th { color: #718097; background: #f8f9fc; font-size: 12px; font-weight: 600; }\nbody.flow-tools td { color: var(--ink); }\nbody.flow-tools td small { color: var(--muted); font-size: 11px; }\nbody.flow-tools tbody tr:hover > td { background-color: #f8faff; }\nbody.flow-tools td .actions { flex-wrap: nowrap; gap: 10px; }\nbody.flow-tools td .actions button, body.flow-tools button.link, body.flow-tools button.copy {\n  min-height: 28px; padding: 3px 0; margin: 0; color: var(--accent); background: transparent; border: 0; text-align: left;\n}\nbody.flow-tools td .actions button:hover, body.flow-tools button.link:hover, body.flow-tools button.copy:hover { color: var(--accent-dark); background: transparent; text-decoration: underline; }\nbody.flow-tools td .actions button.danger { color: var(--danger); }\nbody.flow-tools .tag, body.flow-tools .pill { color: var(--accent); background: var(--accent-soft); border-radius: 4px; font-size: 11px; }\nbody.flow-tools .tag.gray, body.flow-tools .pill.gray, body.flow-tools td .status.gray { background: #f0f2f6; color: #7c8799; }\nbody.flow-tools .pill.red { color: var(--danger); background: #fff0f2; }\nbody.flow-tools .stats { gap: 12px; }\nbody.flow-tools .stat { padding: 15px 18px; border: 1px solid var(--line); border-radius: 5px; background: #fff; box-shadow: none; }\nbody.flow-tools .stat-title, body.flow-tools .stat small { color: var(--muted); font-size: 12px; }\nbody.flow-tools .stat-value, body.flow-tools .stat strong { font-size: 25px; font-weight: 650; letter-spacing: -.5px; }\nbody.flow-tools .filters { padding: 14px 16px; gap: 8px; border-color: var(--line); border-radius: 5px; }\nbody.flow-tools .filters label { margin: 0; }\nbody.flow-tools .filters button { border-color: #dce2eb; background: #fff; color: #5c687c; }\nbody.flow-tools .filters button:hover { color: var(--accent); background: #f6f8fc; border-color: #b9cbed; }\nbody.flow-tools .filters button.primary { color: #fff; background: var(--accent); border-color: var(--accent); }\nbody.flow-tools .pager { gap: 8px; flex-wrap: wrap; font-size: 12px; }\nbody.flow-tools .pager select { width: auto; min-height: 34px; }\nbody.flow-tools .nav { gap: 0; padding: 0; margin: 0 0 18px; border-bottom: 1px solid var(--line); }\nbody.flow-tools .nav button { min-height: 43px; padding: 10px 18px; border: 0; border-bottom: 2px solid transparent; border-radius: 0; background: transparent; color: #718097; }\nbody.flow-tools .nav button.active { color: var(--accent); border-bottom-color: var(--accent); background: transparent; }\nbody.flow-tools > .tabs { padding: 0 24px; border-bottom-color: var(--line); }\nbody.flow-tools > .tabs a { color: var(--accent); border-bottom-color: var(--accent); font-size: 13px; }\nbody.flow-tools .editor-toolbar { background: #f8f9fc; border-color: #dce2eb; gap: 4px; }\nbody.flow-tools .editor-toolbar button, body.flow-tools.flow-marketing-task .panel > .toolbar button { min-height: 29px; padding: 4px 9px; background: #fff; color: var(--ink); border: 1px solid var(--line); }\nbody.flow-tools.flow-marketing-task .panel > .toolbar { margin: 0; border-color: #dce2eb; background: #f8f9fc; }\nbody.flow-tools .editor-toolbar button:hover { background: var(--accent-soft); color: var(--accent); }\nbody.flow-tools .editor { min-height: 200px; max-width: 100%; border-color: #dce2eb; font-size: 14px; line-height: 1.65; overflow: auto; }\nbody.flow-tools .editor img { max-width: 100%; height: auto; }\nbody.flow-tools pre { white-space: pre-wrap; overflow-wrap: anywhere; word-break: break-word; font: 12px/1.7 ui-monospace, "Cascadia Code", Consolas, monospace; border-radius: 4px; }\nbody.flow-tools .code, body.flow-tools .command { background: #f7f8fb; color: #56637b; border: 1px solid var(--line); }\nbody.flow-tools .preview { width: 100%; height: 240px; min-height: 0; max-height: 60vh; background: #fff; border: 1px solid var(--line); border-radius: 4px; }\nbody.flow-tools .preview-box { min-height: 0; background: #fff; }\nbody.flow-tools .preview-meta { text-align: left; min-height: 0; padding-bottom: 12px; font-size: 12px; overflow-wrap: anywhere; }\nbody.flow-tools .empty { padding: 28px 16px; color: var(--muted); font-size: 13px; }\nbody.flow-tools .hidden { display: none !important; }\n\n/* Dialogs shrink to their content and remain centered within the viewport. */\nbody.flow-tools dialog {\n  position: fixed; inset: auto; top: 50%; left: 50%; transform: translate(-50%, -50%);\n  margin: 0; width: min(880px, calc(100vw - 32px)); height: auto;\n  max-height: calc(100dvh - 32px); padding: 20px; overflow: auto;\n  border: 1px solid var(--line); border-radius: 6px; background: #fff; color: var(--ink);\n  box-shadow: 0 12px 45px #25395a26;\n}\nbody.flow-tools dialog::backdrop { background: #263b5966; }\nbody.flow-tools .modal { position: fixed; inset: 0; z-index: 1100; align-items: center; justify-content: center; padding: 16px; background: #263b5966; }\nbody.flow-tools .modal-dialog, body.flow-tools .modal-box, body.flow-tools .modal-card {\n  height: auto !important; width: min(880px, 100%) !important;\n  max-height: calc(100dvh - 32px) !important; margin: auto; overflow: auto !important;\n  border: 1px solid var(--line); border-radius: 6px; background: #fff;\n  box-shadow: 0 12px 45px #25395a26;\n}\nbody.flow-tools .modal-head { align-items: flex-start; gap: 12px; }\nbody.flow-tools .modal-head h2, body.flow-tools .modal-head h3 { font-size: 18px; line-height: 1.45; margin: 0; }\nbody.flow-tools .modal-head > button { flex: none; min-height: 32px; padding: 5px 10px; font-size: 12px; }\nbody.flow-tools .modal-content { flex: none; min-height: 0; overflow: visible; }\nbody.flow-tools .modal-tabs { gap: 6px; }\nbody.flow-tools .modal-tabs button, body.flow-tools .tabs button { min-height: 33px; padding: 6px 11px; font-size: 12px; }\nbody.flow-tools .modal-tabs button:not(.active), body.flow-tools .tabs button:not(.active) { background: #fff; border: 1px solid var(--line); color: #718097; }\nbody.flow-tools .message-frame { display: block; width: 100%; height: 120px; min-height: 0 !important; max-height: 60vh !important; margin-top: 14px; border: 1px solid var(--line); border-radius: 4px; background: #fff; }\nbody.flow-tools .message-text, body.flow-tools #text-view { min-height: 0; height: auto; max-height: 60vh; overflow: auto; background: #f8f9fc; border: 1px solid var(--line); padding: 14px; font-size: 13px; }\nbody.flow-tools .meta { line-height: 1.8; }\nbody.flow-tools .attachments, body.flow-tools .message-attachments, body.flow-tools #attachments { overflow-wrap: anywhere; font-size: 12px; }\nbody.flow-tools .attachments a, body.flow-tools .message-attachments a, body.flow-tools #attachments a { display: inline-block; margin: 5px 12px 0 0; }\n\n/* Global search keeps the original table controls and dialog event handlers. */\nbody.flow-tools .flow-filter-toggle { display: none; }\nbody.flow-tools.flow-global .flow-global-filters { margin-bottom: 18px; padding: 15px 18px 12px; }\nbody.flow-tools.flow-global .flow-global-filters > .muted { margin: 8px 0 0; font-size: 11px; }\nbody.flow-tools.flow-global .flow-global-filters > .toolbar { margin: 12px 0 0; }\nbody.flow-tools.flow-global .flow-global-filters #auto { margin-right: 5px; }\nbody.flow-tools .flow-inbox-layout { display: block; min-width: 0; }\nbody.flow-tools.flow-global .flow-global-list { padding: 0; overflow: hidden; margin: 0; }\nbody.flow-tools.flow-global .flow-global-list > .toolbar { padding: 12px 14px; margin: 0; gap: 8px; }\nbody.flow-tools.flow-global .flow-global-list > .toolbar:first-child { border-bottom: 1px solid var(--line); }\nbody.flow-tools.flow-global .flow-global-list #status { flex-basis: 100%; font-size: 11px; }\nbody.flow-tools.flow-global .flow-global-list > .toolbar:last-child { border-top: 1px solid var(--line); }\nbody.flow-tools.flow-global .flow-global-list #page { font-size: 12px; color: #718097; }\nbody.flow-tools.flow-global .flow-global-list #limit { min-height: 32px; padding: 4px 7px; }\nbody.flow-tools.flow-global .flow-global-list .scroll { max-height: 68vh; overflow: auto; }\nbody.flow-tools.flow-global .flow-global-list table { display: block; min-width: 0; width: 100%; }\nbody.flow-tools.flow-global .flow-global-list thead, body.flow-tools.flow-global .flow-global-list tbody { display: block; }\nbody.flow-tools.flow-global .flow-global-list thead tr { display: block; padding: 8px 14px; background: #f8f9fc; border-bottom: 1px solid var(--line); }\nbody.flow-tools.flow-global .flow-global-list th { display: none; border: 0; }\nbody.flow-tools.flow-global .flow-global-list th:first-child { display: flex; align-items: center; gap: 8px; padding: 0; font-weight: 400; }\nbody.flow-tools .flow-select-label { font-size: 11px; color: #8390a6; }\nbody.flow-tools.flow-global .flow-global-list tbody tr {\n  display: grid; grid-template-columns: 20px minmax(0, 1fr) auto; gap: 3px 9px;\n  padding: 12px 14px; border-bottom: 1px solid var(--line); background: #fff;\n}\nbody.flow-tools.flow-global .flow-global-list tbody tr:last-child { border-bottom: 0; }\nbody.flow-tools.flow-global .flow-global-list td { display: block; padding: 0; border: 0; background: transparent; min-width: 0; overflow-wrap: anywhere; }\nbody.flow-tools.flow-global .flow-global-list tr.unread { background: #fbfcff; }\nbody.flow-tools.flow-global .flow-global-list tr.flow-current-message { background: #edf2fc; box-shadow: inset 3px 0 #3c68cb; }\nbody.flow-tools.flow-global .flow-global-list tbody tr:hover { background: #f5f8fe; }\nbody.flow-tools.flow-global .flow-global-list td:nth-child(1) { grid-column: 1; grid-row: 1 / 4; padding-top: 5px; }\nbody.flow-tools.flow-global .flow-global-list td:nth-child(2) { grid-column: 2; grid-row: 3; font-size: 11px; color: #8390a6; }\nbody.flow-tools.flow-global .flow-global-list td:nth-child(2) small { display: inline; margin: 0 0 0 8px; font-size: 10px; }\nbody.flow-tools.flow-global .flow-global-list td:nth-child(3) { grid-column: 2 / 4; grid-row: 1; }\nbody.flow-tools.flow-global .flow-global-list td:nth-child(3) button { width: 100%; min-height: 24px; padding: 0; font-size: 14px; font-weight: 500; line-height: 1.5; color: var(--ink); }\nbody.flow-tools.flow-global .flow-global-list tr.unread td:nth-child(3) button { font-weight: 650; }\nbody.flow-tools.flow-global .flow-global-list td:nth-child(4) { grid-column: 2; grid-row: 2; font-size: 12px; color: #718097; }\nbody.flow-tools.flow-global .flow-global-list td:nth-child(5) { display: none; }\nbody.flow-tools.flow-global .flow-global-list td:nth-child(6) { grid-column: 3; grid-row: 2; font-size: 10px; color: #8390a6; white-space: nowrap; }\nbody.flow-tools.flow-global .flow-global-list td:nth-child(7) { grid-column: 3; grid-row: 3; font-size: 10px; color: #8390a6; text-align: right; }\nbody.flow-tools.flow-global .flow-global-list td.empty { grid-column: 1 / -1; grid-row: auto; padding: 28px 12px; text-align: center; }\nbody.flow-tools .flow-reader { display: none; min-width: 0; }\nbody.flow-tools .flow-reader-placeholder { padding: 54px 24px; text-align: center; border: 1px solid var(--line); border-radius: 5px; background: #fff; color: var(--muted); font-size: 12px; }\nbody.flow-tools .flow-reader-placeholder strong { display: block; margin-bottom: 8px; font-size: 15px; font-weight: 550; color: #627087; }\nbody.flow-tools.flow-reader-layout .flow-inbox-layout { display: grid; grid-template-columns: minmax(330px, .82fr) minmax(0, 1.18fr); gap: 20px; align-items: start; }\nbody.flow-tools.flow-reader-layout .flow-reader { display: block; position: sticky; top: 20px; }\nbody.flow-tools.flow-reader-layout dialog.flow-reader-detail {\n  position: static; inset: auto; transform: none; width: 100%; height: auto;\n  max-height: none; margin: 0; padding: 20px; overflow: visible;\n  border: 1px solid var(--line); border-radius: 5px; box-shadow: none;\n}\nbody.flow-tools.flow-reader-layout dialog.flow-reader-detail[open] { display: block; }\nbody.flow-tools.flow-reader-layout .flow-reader .modal-head h2 { font-size: 20px; font-weight: 600; }\nbody.flow-tools.flow-reader-layout .flow-reader .meta { margin: 12px 0; padding: 0 0 12px; border-bottom: 1px solid var(--line); font-size: 12px; }\nbody.flow-tools.flow-reader-layout .flow-reader .toolbar { margin: 0; }\nbody.flow-tools.flow-reader-layout .flow-reader .toolbar button { min-height: 32px; font-size: 12px; padding: 6px 10px; }\nbody.flow-tools.flow-reader-layout .flow-reader .message-frame { margin-top: 14px; }\nbody.flow-tools.flow-reader-layout .flow-reader #attachments:empty { margin: 0; }\nbody.flow-tools.flow-reader-layout .flow-reader #attachments:not(:empty) { padding-top: 10px; border-top: 1px solid var(--line); }\nbody.flow-tools.flow-global #html-tab.flow-active-tab,\nbody.flow-tools.flow-global #text-tab.flow-active-tab { color: var(--accent) !important; border-color: #b9cbed; background: var(--accent-soft) !important; }\nbody.flow-tools.flow-api table { min-width: 1050px; }\nbody.flow-tools.flow-marketing-list table { min-width: 1080px; }\nbody.flow-tools.flow-marketing-task .grid { grid-template-columns: minmax(0, 1.05fr) minmax(0, .95fr); }\nbody.flow-tools.flow-marketing-task .grid > .preview-box { position: sticky; top: 20px; }\nbody.flow-tools.flow-accounts #account-list { max-width: 100%; overflow: auto; }\nbody.flow-tools.flow-accounts #account-list td { overflow-wrap: anywhere; }\nbody.flow-tools.flow-control #messages, body.flow-tools.flow-accounts #create-result { min-width: 0; max-width: 100%; overflow: auto; }\nbody.flow-tools.flow-control #messages table { min-width: 560px; }\nbody.flow-tools.flow-compose .fields { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); }\nbody.flow-tools.flow-compose #sender { margin: 14px 0; padding: 10px 12px; border: 1px solid #dbe5fa; border-radius: 4px; background: #f7f9ff; }\nbody.flow-tools.flow-view > header #meta { margin: 12px 0 0; font-size: 12px; }\nbody.flow-tools.flow-view main { max-width: 1200px; }\n\n@media (max-width: 1319px) {\n  body.flow-tools.flow-marketing-task .grid { grid-template-columns: minmax(0, 1fr); }\n  body.flow-tools.flow-marketing-task .grid > .preview-box { position: static; }\n}\n@media (max-width: 1099px) {\n  body.flow-tools .grid { grid-template-columns: minmax(0, 1fr); }\n  body.flow-tools .wide { grid-column: auto; }\n  body.flow-tools .fields .wide { grid-column: 1 / -1; }\n  body.flow-tools .stats { grid-template-columns: repeat(2, minmax(0, 1fr)); }\n  body.flow-tools .fields { grid-template-columns: repeat(2, minmax(0, 1fr)); }\n}\n@media (max-width: 760px) {\n  body.flow-tools > header { padding: 17px 14px 14px; }\n  body.flow-tools > header h1 { font-size: 21px; }\n  body.flow-tools main, body.flow-tools.embedded main { margin: 0; padding: 14px 12px 24px; }\n  body.flow-tools .panel { padding: 14px; margin-bottom: 14px; }\n  body.flow-tools .fields, body.flow-tools.flow-compose .fields, body.flow-tools .row,\n  body.flow-tools .row.three, body.flow-tools .form-grid { grid-template-columns: minmax(0, 1fr); }\n  body.flow-tools .fields .wide, body.flow-tools .form-grid .full { grid-column: auto; }\n  body.flow-tools .toolbar select, body.flow-tools .toolbar input { width: auto; }\n  body.flow-tools .toolbar input:not([type=checkbox]):not([type=radio]) { flex: 1 1 180px; }\n  body.flow-tools .toolbar-right { min-width: 0; flex-wrap: wrap; }\n  body.flow-tools .toolbar-right input { min-width: 0; }\n  body.flow-tools .filters > * { width: auto !important; }\n  body.flow-tools .filters input, body.flow-tools .filters select { flex: 1 1 130px; }\n  body.flow-tools .filters input.search { flex-basis: 100%; }\n  body.flow-tools.flow-api .filters { display: grid; grid-template-columns: minmax(0, 1fr) 12px minmax(0, 1fr); align-items: center; }\n  body.flow-tools.flow-api .filters > * { min-width: 0; width: 100% !important; }\n  body.flow-tools.flow-api .filters label,\n  body.flow-tools.flow-api .filters #time-range,\n  body.flow-tools.flow-api .filters #active-filter,\n  body.flow-tools.flow-api .filters #keyword { grid-column: 1 / -1; }\n  body.flow-tools.flow-api .filters #start-date, body.flow-tools.flow-api .filters #search { grid-column: 1; }\n  body.flow-tools.flow-api .filters span { grid-column: 2; text-align: center; font-size: 12px; }\n  body.flow-tools.flow-api .filters #end-date, body.flow-tools.flow-api .filters #refresh-data { grid-column: 3; }\n  body.flow-tools .stats { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; }\n  body.flow-tools .stat { padding: 12px; }\n  body.flow-tools .stat-value, body.flow-tools .stat strong { font-size: 22px; }\n  body.flow-tools .inline-field { display: flex; align-items: center; }\n  body.flow-tools .inline-field button { flex: none; }\n  body.flow-tools > .tabs { padding-left: 14px; padding-right: 14px; }\n  body.flow-tools .back { float: none; display: inline-block; margin: 8px 0 0; }\n  body.flow-tools dialog { width: calc(100vw - 20px); max-height: calc(100dvh - 20px); padding: 15px; }\n  body.flow-tools .modal { padding: 10px; }\n  body.flow-tools .modal-dialog, body.flow-tools .modal-box, body.flow-tools .modal-card { width: 100% !important; max-height: calc(100dvh - 20px) !important; height: auto !important; border-radius: 6px; }\n  body.flow-tools .modal-box, body.flow-tools .modal-card { padding: 15px; }\n  body.flow-tools .modal-head { padding-left: 14px; padding-right: 14px; }\n  body.flow-tools dialog .modal-head, body.flow-tools .modal-box .modal-head { padding-left: 0; padding-right: 0; }\n  body.flow-tools .modal-head h2, body.flow-tools .modal-head h3 { font-size: 17px; }\n  body.flow-tools .modal-actions, body.flow-tools .modal-tabs, body.flow-tools .modal-content { padding-left: 14px; padding-right: 14px; }\n  body.flow-tools .modal-box .modal-actions { padding-left: 0; padding-right: 0; }\n  body.flow-tools .flow-filter-toggle { display: inline-flex; align-items: center; width: 100%; justify-content: space-between; margin: 0 0 12px; background: #f7f9fc; color: #5c687c; border-color: var(--line); }\n  body.flow-tools .flow-filter-toggle:hover { background: #edf2fc; color: var(--accent); border-color: #b9cbed; }\n  body.flow-tools .flow-global-filters.flow-filters-collapsed > .fields,\n  body.flow-tools .flow-global-filters.flow-filters-collapsed > .muted,\n  body.flow-tools .flow-global-filters.flow-filters-collapsed #search,\n  body.flow-tools .flow-global-filters.flow-filters-collapsed #reset { display: none; }\n  body.flow-tools.flow-global .flow-global-filters { padding: 12px; margin-bottom: 14px; }\n  body.flow-tools.flow-global .flow-global-filters > .toolbar { margin-top: 0; }\n  body.flow-tools.flow-global .flow-global-filters > .toolbar label { margin-left: auto !important; font-size: 11px; }\n  body.flow-tools.flow-global .flow-global-list tbody tr { padding: 12px; column-gap: 8px; }\n  body.flow-tools.flow-global .flow-global-list td:nth-child(3) button { font-size: 13px; }\n  body.flow-tools.flow-global .flow-global-list td:nth-child(6) { font-size: 9px; }\n  body.flow-tools.flow-global .flow-global-list td:nth-child(2) { font-size: 10px; }\n  body.flow-tools.flow-global .flow-global-list .scroll { max-height: none; }\n  body.flow-tools.flow-global .flow-global-list > .toolbar { padding: 10px 12px; }\n  body.flow-tools.flow-global .flow-global-list > .toolbar:last-child { gap: 6px; }\n  body.flow-tools.flow-global .flow-global-list > .toolbar:last-child button { min-height: 32px; padding: 5px 8px; font-size: 11px; }\n  body.flow-tools.flow-global .flow-global-list > .toolbar:last-child label { flex-basis: 100%; font-size: 11px; }\n}\n@media (prefers-reduced-motion: reduce) {\n  body.flow-tools * { scroll-behavior: auto !important; }\n}\n\n/* Keyword scope and honest in-flight state for global mail queries. */\nbody.flow-tools .keyword-search { display:grid; grid-template-columns:135px minmax(0,1fr); gap:8px; }\nbody.flow-tools .keyword-search > * { min-width:0; }\nbody.flow-tools .query-progress { display:flex; align-items:center; gap:9px; flex-wrap:wrap; min-height:24px; margin-top:12px; color:var(--accent); font-size:12px; }\nbody.flow-tools .query-progress[hidden] { display:none; }\nbody.flow-tools .query-progress progress { width:140px; max-width:40%; height:7px; accent-color:var(--accent); }\nbody.flow-tools .query-progress small { color:var(--muted); }\n@media(max-width:600px) { body.flow-tools .keyword-search { grid-template-columns:1fr; } body.flow-tools .query-progress progress { width:100px; } }\n', 'flow-tools.js': "/* Progressive visual enhancement. Existing mail-control APIs own all data/actions. */\n(function () {\n  'use strict';\n  function init() {\n    if (!document.body || document.body.dataset.flowToolsReady) return;\n    var body = document.body;\n    var main = document.querySelector('body > main');\n    if (!main) return;\n    body.dataset.flowToolsReady = '1';\n    body.classList.add('flow-tools');\n\n    var pages = [\n      ['flow-global', '#rows', '#detail'],\n      ['flow-compose', '#compose'],\n      ['flow-accounts', '#localparts'],\n      ['flow-api', '#api-form'],\n      ['flow-marketing-task', '#sender-domain'],\n      ['flow-marketing-list', '#task-list'],\n      ['flow-marketing-manage', '#tab-campaigns'],\n      ['flow-control', '#message-modal'],\n      ['flow-view', 'body > header #subject']\n    ];\n    pages.some(function (page) {\n      if (page.slice(1).every(function (selector) { return document.querySelector(selector); })) {\n        body.classList.add(page[0]);\n        return true;\n      }\n      return false;\n    });\n    if (body.classList.contains('flow-global')) {\n      try { enhanceGlobal(main); }\n      catch (error) { console.warn('Mailu theme enhancement: ' + error.message); }\n    }\n  }\n\n  function enhanceGlobal(main) {\n    var detail = document.getElementById('detail');\n    var rows = document.getElementById('rows');\n    var list = rows && rows.closest('section.panel');\n    var filters = main.querySelector('section.panel');\n    if (!detail || !list || !filters || detail === list || typeof detail.showModal !== 'function' || typeof detail.show !== 'function') return;\n\n    var body = document.body;\n    var desktop = window.matchMedia('(min-width: 1100px)');\n    var originalShowModal = detail.showModal;\n    var originalShow = detail.show;\n    var originalClose = detail.close;\n    var anchor = document.createComment('flow-detail-original-position');\n    var layout = document.createElement('div');\n    var reader = document.createElement('section');\n    var placeholder = document.createElement('div');\n    var mobileFilters = document.createElement('button');\n    var selectLabel = document.createElement('span');\n    var switching = false;\n    var observer;\n    var rowsObserver;\n    var refreshTimer;\n    var pendingRow = null;\n    var activeKey = '';\n\n    function rowKey(row) {\n      if (!row || row.cells.length < 7) return '';\n      return [row.cells[1].firstChild ? row.cells[1].firstChild.textContent : '', row.cells[2].textContent, row.cells[3].textContent, row.cells[5].textContent, row.cells[6].textContent].join('\\u001f');\n    }\n    function markCurrent() {\n      Array.from(rows.querySelectorAll('tr')).forEach(function (row) {\n        var current = detail.open && activeKey && rowKey(row) === activeKey;\n        row.classList.toggle('flow-current-message', !!current);\n        var link = row.querySelector('[data-view]');\n        if (link) {\n          if (current) link.setAttribute('aria-current', 'true');\n          else link.removeAttribute('aria-current');\n        }\n      });\n    }\n    function syncReader() {\n      placeholder.hidden = !!detail.open;\n      var frame = document.getElementById('html-view');\n      var text = document.getElementById('text-view');\n      var htmlTab = document.getElementById('html-tab');\n      var textTab = document.getElementById('text-tab');\n      var htmlActive = frame && !frame.classList.contains('hidden');\n      if (htmlTab) {\n        htmlTab.classList.toggle('flow-active-tab', !!htmlActive);\n        htmlTab.setAttribute('aria-pressed', String(!!htmlActive));\n      }\n      if (textTab) {\n        textTab.classList.toggle('flow-active-tab', !htmlActive && !!text);\n        textTab.setAttribute('aria-pressed', String(!htmlActive && !!text));\n      }\n      markCurrent();\n    }\n    function notifyResize() {\n      var frame = document.getElementById('html-view');\n      if (frame && window.MailViewer) {\n        // The existing viewer owns measurement through its window resize listener.\n        requestAnimationFrame(function () { window.dispatchEvent(new Event('resize')); });\n      }\n    }\n    function showWithMode() {\n      if (desktop.matches && body.classList.contains('flow-reader-layout')) {\n        originalShow.call(detail);\n      } else originalShowModal.call(detail);\n      syncReader();\n      notifyResize();\n    }\n    function switchMode() {\n      if (switching) return;\n      switching = true;\n      try {\n        var isOpen = detail.open;\n        if (isOpen) originalClose.call(detail);\n        if (desktop.matches) {\n          reader.appendChild(detail);\n          detail.classList.add('flow-reader-detail');\n          body.classList.add('flow-reader-layout');\n        } else {\n          anchor.parentNode.insertBefore(detail, anchor.nextSibling);\n          detail.classList.remove('flow-reader-detail');\n          body.classList.remove('flow-reader-layout');\n        }\n        if (isOpen) showWithMode();\n        syncReader();\n        notifyResize();\n      } finally { switching = false; }\n    }\n    function rowClicked(event) {\n      var link = event.target.closest('[data-view]');\n      if (link && rows.contains(link)) pendingRow = link.closest('tr');\n    }\n    function detailUpdated(records) {\n      if (pendingRow && records.some(function (record) {\n        return record.type === 'childList' && (record.target.id === 'subject' || record.target.id === 'meta');\n      })) {\n        activeKey = rowKey(pendingRow);\n        pendingRow = null;\n      }\n      syncReader();\n    }\n    function filterToggle() {\n      var collapsed = filters.classList.toggle('flow-filters-collapsed');\n      mobileFilters.textContent = collapsed ? '展开筛选' : '收起筛选';\n      mobileFilters.setAttribute('aria-expanded', String(!collapsed));\n    }\n    function rollback(error) {\n      if (observer) observer.disconnect();\n      if (rowsObserver) rowsObserver.disconnect();\n      if (refreshTimer) clearInterval(refreshTimer);\n      rows.removeEventListener('click', rowClicked, true);\n      detail.removeEventListener('close', syncReader);\n      if (desktop.removeEventListener) desktop.removeEventListener('change', switchMode);\n      else if (desktop.removeListener) desktop.removeListener(switchMode);\n      detail.showModal = originalShowModal;\n      var isOpen = detail.open;\n      if (isOpen) originalClose.call(detail);\n      if (anchor.parentNode) anchor.parentNode.insertBefore(detail, anchor.nextSibling);\n      detail.classList.remove('flow-reader-detail');\n      if (layout.parentNode) layout.parentNode.insertBefore(list, layout);\n      layout.remove();\n      anchor.remove(); mobileFilters.remove(); selectLabel.remove();\n      list.classList.remove('flow-global-list');\n      filters.classList.remove('flow-global-filters', 'flow-filters-collapsed');\n      body.classList.remove('flow-reader-layout');\n      if (isOpen) originalShowModal.call(detail);\n      console.warn('Mailu theme fallback: ' + error.message);\n    }\n\n    try {\n      detail.parentNode.insertBefore(anchor, detail);\n      layout.className = 'flow-inbox-layout';\n      reader.className = 'flow-reader';\n      reader.setAttribute('aria-label', '邮件阅读区');\n      placeholder.className = 'flow-reader-placeholder';\n      var title = document.createElement('strong');\n      title.textContent = '选择一封邮件';\n      placeholder.append(title, document.createTextNode('点击左侧邮件主题，在此查看完整正文和附件。'));\n      reader.appendChild(placeholder);\n      list.parentNode.insertBefore(layout, list);\n      layout.append(list, reader);\n      list.classList.add('flow-global-list');\n      filters.classList.add('flow-global-filters', 'flow-filters-collapsed');\n      var fields = filters.querySelector('.fields');\n      if (fields) {\n        if (!fields.id) fields.id = 'flow-global-filter-fields';\n        mobileFilters.type = 'button';\n        mobileFilters.className = 'flow-filter-toggle';\n        mobileFilters.textContent = '展开筛选';\n        mobileFilters.setAttribute('aria-expanded', 'false');\n        mobileFilters.setAttribute('aria-controls', fields.id);\n        mobileFilters.addEventListener('click', filterToggle);\n        filters.insertBefore(mobileFilters, fields);\n      }\n      var selectAll = document.getElementById('select-all');\n      if (selectAll && selectAll.parentNode) {\n        selectLabel.className = 'flow-select-label';\n        selectLabel.textContent = '选择当前页全部邮件';\n        selectAll.parentNode.appendChild(selectLabel);\n      }\n      detail.setAttribute('aria-labelledby', 'subject');\n      detail.showModal = showWithMode;\n      detail.addEventListener('close', syncReader);\n      rows.addEventListener('click', rowClicked, true);\n      observer = new MutationObserver(detailUpdated);\n      observer.observe(detail, { subtree: true, childList: true, attributes: true, attributeFilter: ['class', 'open'] });\n      rowsObserver = new MutationObserver(markCurrent);\n      rowsObserver.observe(rows, { childList: true });\n      if (desktop.addEventListener) desktop.addEventListener('change', switchMode);\n      else if (desktop.addListener) desktop.addListener(switchMode);\n      switchMode();\n\n      // The query page owns a single visibility-aware refresh scheduler.\n      // Its desktop reader is non-modal and is included in that scheduler.\n\n    } catch (error) { rollback(error); }\n  }\n\n  // The server places this script immediately after main, before data-loading\n  // scripts. Build the reading pane while parsing, before the first painted page.\n  if (document.querySelector('body > main')) init();\n  else if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init, { once: true });\n  else init();\n})();\n", 'flow-admin.css': '/* Scoped to the native Mailu AdminLTE shell; no webmail/Rspamd/tool content selectors. */\nbody.mailu-flow-admin {\n  --flow-text:#2d3544; --flow-muted:#68788e; --flow-line:#e6eaf0;\n  --flow-blue:#3c68cb; --flow-blue-soft:#edf2fc; --flow-sidebar:#f9fafc;\n  --flow-danger:#bd5148; --flow-soft:#f7f8fb;\n  font:14px/1.6 Inter,"Noto Sans SC","Microsoft YaHei",system-ui,sans-serif;\n  color:var(--flow-text); background:#fff; min-width:320px; letter-spacing:0; -webkit-font-smoothing:antialiased;\n}\n.mailu-flow-admin *, .mailu-flow-admin *:before, .mailu-flow-admin *:after { box-sizing:border-box; }\n.mailu-flow-admin .wrapper { background:#fff; min-width:0; overflow:visible; }\n.mailu-flow-admin a { color:var(--flow-blue); }\n.mailu-flow-admin a:hover { color:#315bb7; }\n.mailu-flow-admin .main-sidebar { position:fixed!important; top:0; left:0; bottom:0; width:194px!important; height:100dvh; margin:0!important; transform:none; background:var(--flow-sidebar)!important; overflow:hidden; z-index:1038; transition:transform .16s ease; }\n.mailu-flow-admin .main-header, .mailu-flow-admin .content-wrapper, .mailu-flow-admin .main-footer { margin-left:194px!important; transition:none!important; }\n.mailu-flow-admin .main-header {\n  height:58px; min-height:58px; background:#fff!important; border:0; border-bottom:1px solid var(--flow-line);\n  padding:0 25px; color:var(--flow-muted); box-shadow:none!important; flex-wrap:nowrap;\n}\n.mailu-flow-admin .main-header .navbar-nav { align-items:center; min-width:0; }\n.mailu-flow-admin .main-header .nav-link { padding:8px 10px; height:auto; color:var(--flow-muted)!important; font-size:13px; overflow-wrap:anywhere; }\n.mailu-flow-admin .main-header .nav-link:hover { color:var(--flow-blue)!important; }\n.mailu-flow-admin .main-header [data-widget="pushmenu"] { display:none!important; }\n.mailu-flow-admin .main-header .navbar-brand { font-size:14px; color:var(--flow-text); }\n.mailu-flow-admin .content-wrapper { background:#fff!important; min-width:0; min-height:calc(100dvh - 114px)!important; padding:0 30px 25px; }\n.mailu-flow-admin .content-header { padding:26px 0 20px; }\n.mailu-flow-admin .content-header h1 { font-size:23px!important; line-height:1.5; font-weight:600; margin:0; overflow-wrap:anywhere; }\n.mailu-flow-admin .content-header h1 small { display:block; margin-top:5px; font-size:13px; font-weight:400; color:var(--flow-muted); }\n.mailu-flow-admin .content-header .breadcrumb { padding:0; margin:0; font-size:12px; color:var(--flow-muted); background:none; flex-wrap:wrap; }\n.mailu-flow-admin .content-header .row { align-items:center; gap:10px 0; }\n.mailu-flow-admin .content, .mailu-flow-admin .content>.container-fluid { padding:0; min-width:0; }\n.mailu-flow-admin .content>.container-fluid { max-width:1600px; }\n.mailu-flow-admin .container, .mailu-flow-admin .container-fluid, .mailu-flow-admin .row>[class*="col"] { min-width:0; }\n.mailu-flow-admin .main-footer { padding:17px 30px; border-top:1px solid var(--flow-line); background:#fff; font-size:12px; color:var(--flow-muted); }\n.mailu-flow-admin h2, .mailu-flow-admin h3, .mailu-flow-admin .card-title { font-size:17px; font-weight:600; line-height:1.6; }\n.mailu-flow-admin h4, .mailu-flow-admin h5, .mailu-flow-admin h6 { font-size:14px; font-weight:600; }\n.mailu-flow-admin p { overflow-wrap:anywhere; }\n.mailu-flow-admin .card, .mailu-flow-admin .box { border:1px solid var(--flow-line); border-radius:5px; box-shadow:none!important; background:#fff; margin-bottom:22px; }\n.mailu-flow-admin .card[class*="card-outline"], .mailu-flow-admin .box { border-top:1px solid var(--flow-line); }\n.mailu-flow-admin .card-header, .mailu-flow-admin .box-header { padding:16px 20px; background:#fff; border-bottom:1px solid var(--flow-line); display:flex; align-items:center; justify-content:space-between; gap:12px; flex-wrap:wrap; }\n.mailu-flow-admin .card-header:after, .mailu-flow-admin .box-header:after { display:none; }\n.mailu-flow-admin .card-header .card-title, .mailu-flow-admin .box-header .box-title { float:none; margin:0; }\n.mailu-flow-admin .card-tools { position:static; margin:0 0 0 auto; display:flex; gap:7px; align-items:center; flex-wrap:wrap; }\n.mailu-flow-admin .card-body, .mailu-flow-admin .box-body { padding:20px; min-width:0; }\n.mailu-flow-admin .card-footer, .mailu-flow-admin .box-footer { padding:14px 20px; background:var(--flow-soft); border-top:1px solid var(--flow-line); }\n.mailu-flow-admin label { color:var(--flow-text); font-size:14px; font-weight:500!important; margin-bottom:7px; }\n.mailu-flow-admin .form-group { margin-bottom:20px; min-width:0; }\n.mailu-flow-admin .form-control, .mailu-flow-admin .custom-select, .mailu-flow-admin .select2-container--default .select2-selection--single,\n.mailu-flow-admin .select2-container--default .select2-selection--multiple {\n  min-height:39px; height:auto; max-width:100%; border:1px solid #dfe5ee; border-radius:5px;\n  background:#fff; color:var(--flow-text); font-family:inherit; font-size:14px; line-height:1.5; padding:8px 11px; box-shadow:none;\n}\n.mailu-flow-admin input:not([type="checkbox"]):not([type="radio"]):not([type="hidden"]):not([type="submit"]):not([type="button"]), .mailu-flow-admin select, .mailu-flow-admin textarea { max-width:100%; }\n.mailu-flow-admin textarea.form-control { height:auto; min-height:110px; resize:vertical; }\n.mailu-flow-admin .form-control:focus, .mailu-flow-admin .custom-select:focus { border-color:#8da8e9; box-shadow:0 0 0 2px #3c68cb16; }\n.mailu-flow-admin .form-control::placeholder { color:#8a96a8; opacity:1; }\n.mailu-flow-admin .form-control:disabled, .mailu-flow-admin .form-control[readonly] { color:#607087; background:var(--flow-soft); }\n.mailu-flow-admin .input-group { min-width:0; flex-wrap:nowrap; }\n.mailu-flow-admin .input-group>.form-control { min-width:0; width:1%; }\n.mailu-flow-admin .input-group-text { border-color:#dfe5ee; background:var(--flow-soft); font-size:13px; overflow-wrap:anywhere; }\n.mailu-flow-admin input[type="checkbox"], .mailu-flow-admin input[type="radio"] { accent-color:var(--flow-blue); }\n.mailu-flow-admin .help-block, .mailu-flow-admin .form-text, .mailu-flow-admin .text-muted { color:var(--flow-muted)!important; font-size:12px; line-height:1.7; overflow-wrap:anywhere; }\n.mailu-flow-admin .invalid-feedback, .mailu-flow-admin .has-error .help-block, .mailu-flow-admin .text-danger { color:var(--flow-danger)!important; font-size:13px; line-height:1.6; }\n.mailu-flow-admin .has-error .form-control, .mailu-flow-admin .form-control.is-invalid { border-color:var(--flow-danger)!important; }\n.mailu-flow-admin .btn { min-height:37px; max-width:100%; border-radius:4px; padding:7px 12px; font-size:14px; line-height:1.5; box-shadow:none!important; white-space:normal; }\n.mailu-flow-admin .btn-sm, .mailu-flow-admin .btn-xs { min-height:31px; padding:4px 9px; font-size:12px; }\n.mailu-flow-admin .btn-primary, .mailu-flow-admin .btn-info { color:#fff; background:var(--flow-blue); border-color:var(--flow-blue); }\n.mailu-flow-admin .btn-primary:hover, .mailu-flow-admin .btn-info:hover { color:#fff; background:#315bb7; border-color:#315bb7; }\n.mailu-flow-admin .btn-default, .mailu-flow-admin .btn-secondary { color:var(--flow-text); background:#fff; border-color:#dfe5ee; }\n.mailu-flow-admin .btn-default:hover, .mailu-flow-admin .btn-secondary:hover { background:var(--flow-soft); color:var(--flow-text); }\n.mailu-flow-admin .btn-danger { background:var(--flow-danger); border-color:var(--flow-danger); color:#fff; }\n.mailu-flow-admin .btn-outline-danger { border-color:#efc8c3; background:#fff5f3; color:#af4b42; }\n.mailu-flow-admin .btn-link { color:var(--flow-blue); }\n.mailu-flow-admin .btn:disabled, .mailu-flow-admin .btn.disabled { opacity:.45; }\n.mailu-flow-admin .btn-group { flex-wrap:wrap; }\n.mailu-flow-admin .flow-table-scroll, .mailu-flow-admin .table-responsive { max-width:100%; overflow-x:auto; scrollbar-width:thin; }\n.mailu-flow-admin .table { margin-bottom:0; color:var(--flow-text); font-size:14px; border-color:var(--flow-line); }\n.mailu-flow-admin .table thead th { color:var(--flow-muted); font-size:12px; font-weight:500; background:var(--flow-soft); border-bottom:1px solid var(--flow-line); padding:11px 13px; vertical-align:middle; }\n.mailu-flow-admin .table tbody td, .mailu-flow-admin .table tbody th { padding:13px; border-color:var(--flow-line); vertical-align:middle; line-height:1.6; }\n.mailu-flow-admin .table tbody tr:nth-of-type(odd) { background:transparent; }\n.mailu-flow-admin .table tbody tr:hover { background:#f7f9fd; }\n.mailu-flow-admin .table .btn { white-space:nowrap; }\n.mailu-flow-admin .table td code { overflow-wrap:anywhere; }\n.mailu-flow-admin .flow-table-scroll:focus-visible { outline:2px solid var(--flow-blue); outline-offset:2px; }\n.mailu-flow-admin .badge { font-size:12px; padding:4px 7px; font-weight:500; border-radius:4px; }\n.mailu-flow-admin .badge-info, .mailu-flow-admin .badge-primary { color:var(--flow-blue); background:var(--flow-blue-soft); }\n.mailu-flow-admin .alert { border-radius:5px; padding:13px 16px; font-size:14px; line-height:1.7; overflow-wrap:anywhere; box-shadow:none; }\n.mailu-flow-admin .alert-info { background:#edf3fd; border:1px solid #dbe6fc; color:#315591; }\n.mailu-flow-admin .alert-danger { background:#fff2ef; border:1px solid #efcfca; color:#a6453d; }\n.mailu-flow-admin .alert-warning { background:#fff8e9; border:1px solid #eddfbb; color:#876825; }\n.mailu-flow-admin .alert-success { background:#edf7f2; border:1px solid #d6e9df; color:#337158; }\n.mailu-flow-admin .nav-tabs { border-color:var(--flow-line); gap:12px; overflow-x:auto; flex-wrap:nowrap; }\n.mailu-flow-admin .nav-tabs .nav-link { border:0; border-bottom:2px solid transparent; border-radius:0; padding:14px 8px; white-space:nowrap; color:var(--flow-muted); }\n.mailu-flow-admin .nav-tabs .nav-link.active { color:var(--flow-blue); border-bottom-color:var(--flow-blue); background:#fff; }\n.mailu-flow-admin .page-link { color:var(--flow-blue); border-color:var(--flow-line); }\n.mailu-flow-admin .page-item.active .page-link { background:var(--flow-blue); border-color:var(--flow-blue); }\n.mailu-flow-admin pre { padding:16px; border:1px solid var(--flow-line); border-radius:5px; background:var(--flow-soft); white-space:pre-wrap; overflow-wrap:anywhere; font-size:12px; line-height:1.7; }\n.mailu-flow-admin code { color:#4266a0; font-size:12px; }\n.mailu-flow-admin .modal-dialog { min-height:calc(100% - 48px); display:flex; align-items:center; width:calc(100% - 48px); max-width:600px; margin:24px auto; }\n.mailu-flow-admin .modal-content { border:1px solid var(--flow-line); border-radius:7px; box-shadow:0 20px 70px #23385638; max-height:calc(100dvh - 48px); overflow:hidden; }\n.mailu-flow-admin .modal-body { overflow-y:auto; min-height:0; padding:20px 24px; }\n.mailu-flow-admin .modal-header, .mailu-flow-admin .modal-footer { flex-shrink:0; padding:16px 24px; border-color:var(--flow-line); }\n.mailu-flow-admin .modal-footer { background:var(--flow-soft); flex-wrap:wrap; }\n.mailu-flow-admin .modal-title { font-size:17px; font-weight:600; }\n.mailu-flow-admin :is(a,button,input,select,textarea):focus-visible { outline:2px solid var(--flow-blue); outline-offset:2px; }\n#flow-admin-nav-toggle, #flow-admin-nav-close, #flow-admin-nav-backdrop { display:none; }\n@media(max-width:1100px) {\n  .mailu-flow-admin .content-wrapper { padding-right:22px; padding-left:22px; }\n  .mailu-flow-admin .main-header { padding:0 17px; }\n}\n@media(max-width:900px) {\n  .mailu-flow-admin .main-sidebar { width:236px!important; transform:translateX(-100%)!important; z-index:1051; }\n  .mailu-flow-admin.flow-admin-nav-open .main-sidebar { transform:translateX(0)!important; }\n  .mailu-flow-admin .main-header, .mailu-flow-admin .content-wrapper, .mailu-flow-admin .main-footer { margin-left:0!important; }\n  .mailu-flow-admin .main-header { padding:0 12px; height:58px; }\n  #flow-admin-nav-toggle, #flow-admin-nav-close { display:inline-flex; align-items:center; justify-content:center; width:33px; height:33px; flex:none; padding:0; margin-right:6px; border:0; border-radius:4px; background:transparent; color:#68788e; cursor:pointer; }\n  #flow-admin-nav-close { position:absolute; right:8px; top:20px; z-index:2; margin:0; font-size:25px; line-height:1; }\n  .mailu-flow-admin .brand-link { padding-right:45px!important; }\n  #flow-admin-nav-toggle:hover, #flow-admin-nav-close:hover { background:#eef1f7; color:#3c68cb; }\n  .mailu-flow-admin.flow-admin-nav-open { overflow:hidden; }\n  .mailu-flow-admin.flow-admin-nav-open #flow-admin-nav-backdrop { display:block; position:fixed; inset:0; width:100%; height:100%; border:0; border-radius:0; padding:0; margin:0; background:#1b294955; z-index:1050; cursor:pointer; }\n  .mailu-flow-admin .content-wrapper { padding:0 15px 20px; }\n  .mailu-flow-admin .content-header { padding:21px 0 17px; }\n  .mailu-flow-admin .content-header h1 { font-size:22px!important; }\n  .mailu-flow-admin .content-header .breadcrumb.float-sm-right { float:none!important; margin-top:5px; }\n  .mailu-flow-admin .main-footer { padding:15px; overflow-wrap:anywhere; }\n  .mailu-flow-admin .card-header, .mailu-flow-admin .box-header { padding:14px 15px; }\n  .mailu-flow-admin .card-body, .mailu-flow-admin .box-body { padding:16px 15px; }\n  .mailu-flow-admin .card-footer, .mailu-flow-admin .box-footer { padding:12px 15px; }\n  .mailu-flow-admin .table th, .mailu-flow-admin .table td { white-space:nowrap; }\n  .mailu-flow-admin .table td code { white-space:normal; }\n  .mailu-flow-admin .form-inline { gap:10px; align-items:stretch; }\n  .mailu-flow-admin .form-inline>.form-group, .mailu-flow-admin .form-inline>.form-control { width:100%; }\n  .mailu-flow-admin .form-inline label { justify-content:flex-start; }\n  .mailu-flow-admin .form-inline .btn { width:auto; }\n  .mailu-flow-admin .form-group .input-group-text { max-width:45vw; }\n  .mailu-flow-admin .modal-dialog { min-height:calc(100% - 24px); width:calc(100% - 24px); margin:12px auto; }\n  .mailu-flow-admin .modal-content { max-height:calc(100dvh - 24px); }\n  .mailu-flow-admin .modal-header, .mailu-flow-admin .modal-footer { padding:15px 16px; }\n  .mailu-flow-admin .modal-body { padding:17px 16px; }\n}\n@media(prefers-reduced-motion:reduce) { .mailu-flow-admin .main-sidebar { transition:none; } }\n/* The outer Mailu shell owns navigation when a native page is embedded. */\nhtml.flow-embedded-surface .mailu-flow-admin .main-sidebar { display:none!important; }\nhtml.flow-embedded-surface .mailu-flow-admin :is(.main-header,.content-wrapper,.main-footer) { margin-left:0!important; }\n', 'flow-admin.js': '(function () {\n  \'use strict\';\n  var sidebarStyle = \'/admin/mail-control/ui/flow-sidebar.css\';\n  var toolsRoot = \'/admin/mail-control/\';\n  var mounted = new WeakSet();\n\n  // Move only existing navigation nodes. A restricted user never receives additional links.\n  function arrange(sidebar) {\n    var list = sidebar.querySelector(\'.nav-sidebar\');\n    if (!list) return;\n    var tools = Array.from(list.children).filter(function (node) { return node.dataset.mailControlNav && node.dataset.mailControlNav !== \'header\'; });\n    var toolHeading = list.querySelector(\'[data-mail-control-nav="header"]\');\n    if (toolHeading && tools.length && list.firstElementChild !== toolHeading) {\n      toolHeading.textContent = \'邮件工作台\';\n      var globalTool = tools.find(function (node) { return node.dataset.mailControlNav === \'global/\'; });\n      if (globalTool) tools = [globalTool].concat(tools.filter(function (node) { return node !== globalTool; }));\n      var fragment = document.createDocumentFragment();\n      fragment.appendChild(toolHeading);\n      tools.forEach(function (node) { fragment.appendChild(node); });\n      list.prepend(fragment);\n    }\n    var current = location.pathname.replace(/\\/+$/, \'\') || \'/\';\n    var match = null;\n    var longest = 0;\n    list.querySelectorAll(\'a[href]\').forEach(function (link) {\n      var target;\n      try { target = new URL(link.getAttribute(\'href\'), location.origin); } catch (error) { return; }\n      if (target.origin !== location.origin || target.pathname.indexOf(\'/admin/\') !== 0 || target.pathname.indexOf(toolsRoot) === 0) return;\n      var targetPath = target.pathname.replace(/\\/+$/, \'\');\n      if ((current === targetPath || current.indexOf(targetPath + \'/\') === 0) && targetPath.length > longest) { match = link; longest = targetPath.length; }\n    });\n    if (match && current.indexOf(toolsRoot) !== 0) {\n      list.querySelectorAll(\'a.active\').forEach(function (link) { if (link !== match) { link.classList.remove(\'active\'); link.removeAttribute(\'aria-current\'); } });\n      match.classList.add(\'active\');\n      match.setAttribute(\'aria-current\', \'page\');\n    }\n  }\n\n  function enhanceTables(root) {\n    root.querySelectorAll(\'.content-wrapper table.table\').forEach(function (table) {\n      if (table.closest(\'.flow-table-scroll,.table-responsive\')) return;\n      var scroll = document.createElement(\'div\');\n      scroll.className = \'flow-table-scroll\';\n      scroll.tabIndex = 0;\n      scroll.setAttribute(\'role\', \'region\');\n      var heading = table.closest(\'.card,.box\');\n      heading = heading && heading.querySelector(\'.card-title,.box-title\');\n      scroll.setAttribute(\'aria-label\', (heading && heading.textContent.trim() || \'数据表\') + \'，可横向滚动\');\n      table.parentNode.insertBefore(scroll, table);\n      scroll.appendChild(table);\n    });\n  }\n\n  function nativeDrawer(sidebar) {\n    if (document.getElementById(\'flow-admin-nav-toggle\')) return;\n    var header = document.querySelector(\'.main-header\');\n    if (!header) return;\n    var toggle = document.createElement(\'button\');\n    toggle.id = \'flow-admin-nav-toggle\';\n    toggle.type = \'button\';\n    toggle.setAttribute(\'aria-label\', \'打开导航\');\n    toggle.setAttribute(\'aria-expanded\', \'false\');\n    if (!sidebar.id) sidebar.id = \'flow-admin-sidebar\';\n    toggle.setAttribute(\'aria-controls\', sidebar.id);\n    var icon = document.createElement(\'i\');\n    icon.className = \'fa fa-bars\';\n    icon.setAttribute(\'aria-hidden\', \'true\');\n    toggle.appendChild(icon);\n    var close = document.createElement(\'button\');\n    close.id = \'flow-admin-nav-close\';\n    close.type = \'button\';\n    close.textContent = \'\\u00d7\';\n    close.setAttribute(\'aria-label\', \'关闭导航\');\n    var backdrop = document.createElement(\'button\');\n    backdrop.id = \'flow-admin-nav-backdrop\';\n    backdrop.type = \'button\';\n    backdrop.setAttribute(\'aria-label\', \'关闭导航\');\n    backdrop.tabIndex = -1;\n    var inertNodes = [];\n    var media = matchMedia(\'(max-width:900px)\');\n    function setOpen(open, restoreFocus) {\n      document.body.classList.toggle(\'flow-admin-nav-open\', open);\n      toggle.setAttribute(\'aria-expanded\', String(open));\n      if (open) {\n        inertNodes = Array.from(document.querySelectorAll(\'.main-header,.content-wrapper,.main-footer\')).filter(function (node) { return !node.inert; });\n        inertNodes.forEach(function (node) { node.inert = true; });\n        close.focus();\n      } else {\n        inertNodes.forEach(function (node) { node.inert = false; });\n        inertNodes = [];\n        if (restoreFocus !== false) toggle.focus();\n      }\n    }\n    toggle.addEventListener(\'click\', function () { setOpen(true); });\n    close.addEventListener(\'click\', function () { setOpen(false); });\n    backdrop.addEventListener(\'click\', function () { setOpen(false); });\n    document.addEventListener(\'keydown\', function (event) {\n      if (!document.body.classList.contains(\'flow-admin-nav-open\')) return;\n      if (event.key === \'Escape\') { event.preventDefault(); setOpen(false); return; }\n      if (event.key !== \'Tab\') return;\n      var focusable = Array.from(sidebar.querySelectorAll(\'a[href],button:not([disabled]),[tabindex="0"]\')).filter(function (node) { return node.getClientRects().length; });\n      if (!focusable.length) return;\n      var first = focusable[0], last = focusable[focusable.length - 1];\n      if (event.shiftKey && (document.activeElement === first || !sidebar.contains(document.activeElement))) { event.preventDefault(); last.focus(); }\n      else if (!event.shiftKey && (document.activeElement === last || !sidebar.contains(document.activeElement))) { event.preventDefault(); first.focus(); }\n    });\n    media.addEventListener(\'change\', function () { if (!media.matches) setOpen(false, false); });\n    header.prepend(toggle);\n    sidebar.prepend(close);\n    document.body.appendChild(backdrop);\n  }\n\n  function enhance() {\n    var native = document.querySelector(\'.main-sidebar\');\n    if (native && document.querySelector(\'.content-wrapper\')) {\n      document.body.classList.add(\'mailu-flow-admin\');\n      native.classList.add(\'flow-sidebar-surface\');\n      arrange(native);\n      nativeDrawer(native);\n      enhanceTables(document);\n    }\n    var host = document.getElementById(\'mail-control-side-nav\');\n    if (host && host.shadowRoot) {\n      var shadow = host.shadowRoot;\n      if (!mounted.has(shadow)) {\n        if (!shadow.querySelector(\'[data-flow-sidebar]\')) {\n          var style = document.createElement(\'link\');\n          style.rel = \'stylesheet\';\n          style.href = sidebarStyle;\n          style.dataset.flowSidebar = \'true\';\n          shadow.appendChild(style);\n        }\n        mounted.add(shadow);\n      }\n      arrange(shadow);\n    }\n  }\n\n  function init() {\n    if (window.self !== window.top || location.pathname.indexOf(\'/admin/\') !== 0 || new URLSearchParams(location.search).get(\'embedded\') === \'1\') return;\n    // The native stylesheet is a render-blocking head resource. This fallback is\n    // only needed by older pages that have not received the new response filter.\n    if (document.querySelector(\'.main-sidebar\') && !document.querySelector(\'link[data-flow-native-sidebar]\')) {\n      var link = document.createElement(\'link\');\n      link.rel = \'stylesheet\';\n      link.href = sidebarStyle;\n      link.dataset.flowNativeSidebar = \'true\';\n      document.head.appendChild(link);\n    }\n    enhance();\n    var scheduled = false;\n    var observer = new MutationObserver(function () {\n      if (scheduled) return;\n      scheduled = true;\n      requestAnimationFrame(function () { scheduled = false; enhance(); });\n    });\n    observer.observe(document.body, {childList:true, subtree:true});\n  }\n  if (document.body && (document.querySelector(\'.main-sidebar\') || document.getElementById(\'mail-control-side-nav\'))) init();\n  else if (document.readyState === \'loading\') document.addEventListener(\'DOMContentLoaded\', init);\n  else init();\n})();\n', 'flow-sidebar.css': '/* Shared native/Shadow DOM sidebar. Existing menu nodes and permissions stay intact. */\n:host {\n  --flow-text:#2d3544; --flow-muted:#68788e; --flow-line:#e6eaf0;\n  --flow-blue:#3c68cb; --flow-blue-soft:#edf2fc; --flow-sidebar:#f9fafc;\n  display:block; width:194px!important; color:var(--flow-text); background:var(--flow-sidebar)!important;\n  font:14px/1.5 Inter,"Noto Sans SC","Microsoft YaHei",system-ui,sans-serif;\n  letter-spacing:0; color-scheme:light;\n}\n.flow-sidebar-surface { --flow-text:#2d3544; --flow-muted:#68788e; --flow-line:#e6eaf0; --flow-blue:#3c68cb; --flow-blue-soft:#edf2fc; --flow-sidebar:#f9fafc; }\n.flow-sidebar-surface, :host { box-shadow:none!important; border-right:1px solid var(--flow-line)!important; }\n:host *, .flow-sidebar-surface * { box-sizing:border-box; letter-spacing:0; }\n:host .brand, .flow-sidebar-surface .brand-link {\n  display:flex!important; align-items:center; gap:10px; height:74px; min-height:74px;\n  padding:0 20px!important; margin:0; color:var(--flow-text)!important; background:var(--flow-sidebar)!important;\n  border-bottom:1px solid var(--flow-line)!important; font-size:22px!important; font-weight:650;\n  line-height:1.2; text-decoration:none; white-space:normal;\n}\n.flow-sidebar-surface .brand-link .brand-image { float:none; max-height:25px; width:25px; height:25px; margin:0!important; opacity:1; border-radius:4px; box-shadow:none!important; }\n.flow-sidebar-surface .brand-link .brand-text { margin:0!important; font-weight:650!important; font-size:22px; }\n:host .brand i, .flow-sidebar-surface .brand-link>i { color:var(--flow-blue); font-size:22px; }\n:host .sidebar, .flow-sidebar-surface .sidebar {\n  display:flex!important; flex-direction:column; height:calc(100dvh - 74px)!important;\n  min-height:0; padding:0 9px!important; overflow-x:hidden!important; overflow-y:auto!important;\n  scrollbar-width:thin; scrollbar-color:#cad4e6 transparent;\n}\n:host .sidebar>nav, .flow-sidebar-surface .sidebar>nav { flex:1 0 auto; min-width:0; margin:0!important; padding:0; }\n:host .nav-sidebar, .flow-sidebar-surface .nav-sidebar { width:100%!important; margin:0; padding:0; list-style:none; display:flex; flex-direction:column; }\n:host .nav-sidebar>.nav-item, .flow-sidebar-surface .nav-sidebar>.nav-item { width:100%; margin:0; }\n:host .nav-sidebar .nav-header, .flow-sidebar-surface .nav-sidebar .nav-header {\n  padding:17px 10px 7px!important; margin:0; color:var(--flow-muted)!important; background:none!important;\n  font-size:12px!important; font-weight:500; line-height:18px; text-transform:none!important;\n}\n:host .nav-sidebar .nav-link, .flow-sidebar-surface .nav-sidebar .nav-link {\n  position:relative; display:flex!important; align-items:center; gap:10px; min-height:36px;\n  width:100%!important; padding:7px 10px!important; margin:0 0 2px!important; border:0!important;\n  border-radius:4px!important; background:transparent; color:var(--flow-muted)!important;\n  font-size:14px!important; font-weight:400; line-height:22px; text-decoration:none;\n  white-space:normal; box-shadow:none!important;\n}\n:host .nav-sidebar .nav-link:hover, :host .nav-sidebar .nav-link:focus-visible,\n.flow-sidebar-surface .nav-sidebar .nav-link:hover, .flow-sidebar-surface .nav-sidebar .nav-link:focus-visible { background:#eef1f7!important; color:var(--flow-text)!important; }\n:host .nav-sidebar .nav-link.active, .flow-sidebar-surface .nav-sidebar .nav-link.active {\n  background:var(--flow-blue-soft)!important; color:var(--flow-blue)!important; font-weight:600;\n}\n:host .nav-sidebar .nav-link.active:before, .flow-sidebar-surface .nav-sidebar .nav-link.active:before {\n  content:""; position:absolute; left:0; top:8px; bottom:8px; width:2px; border-radius:2px; background:var(--flow-blue);\n}\n:host .nav-sidebar .nav-icon, .flow-sidebar-surface .nav-sidebar .nav-icon {\n  flex:none; width:18px!important; min-width:18px; margin:0!important; text-align:center; font-size:16px!important;\n}\n:host .nav-sidebar p, .flow-sidebar-surface .nav-sidebar p { display:block!important; width:auto!important; min-width:0; margin:0!important; line-height:22px; overflow-wrap:anywhere; }\n:host .nav-sidebar p .text-xs, .flow-sidebar-surface .nav-sidebar p .text-xs { font-size:10px!important; margin-left:3px; }\n:host .user-panel, .flow-sidebar-surface .user-panel {\n  display:flex!important; align-items:center; gap:9px; flex:none; min-height:58px;\n  padding:12px 3px!important; margin:0 3px 2px!important; border-bottom:1px solid var(--flow-line)!important;\n  white-space:normal; overflow:visible;\n}\n:host .user-panel .image, .flow-sidebar-surface .user-panel .image { padding:0; flex:none; }\n:host .user-panel .image>div, .flow-sidebar-surface .user-panel .image>div {\n  display:grid; place-items:center; width:28px; height:28px; border-radius:6px; background:#eaf0fb!important; box-shadow:none!important;\n}\n:host .user-panel .image i, .flow-sidebar-surface .user-panel .image i { font-size:14px!important; color:var(--flow-blue)!important; }\n:host .user-panel .info, .flow-sidebar-surface .user-panel .info { min-width:0; padding:0; flex:1; }\n:host .user-panel .info a, .flow-sidebar-surface .user-panel .info a {\n  color:var(--flow-text)!important; font-size:12px; line-height:18px; text-decoration:none; overflow-wrap:anywhere;\n}\n:host .close-nav { display:none; position:absolute; top:20px; right:8px; width:32px; height:32px; padding:0; border:0; border-radius:4px; background:transparent; color:var(--flow-muted)!important; font:25px/1 system-ui; cursor:pointer; }\n:host .close-nav:hover { background:#eef1f7; color:var(--flow-text)!important; }\n:host a:focus-visible, :host button:focus-visible,\n.flow-sidebar-surface a:focus-visible, .flow-sidebar-surface button:focus-visible { outline:2px solid var(--flow-blue)!important; outline-offset:2px; }\n@media(max-width:900px) {\n  :host { width:236px!important; }\n  :host .close-nav { display:block; }\n  :host .brand { padding-right:45px!important; }\n}\n', 'flow-surfaces.css': '/* Existing Rspamd controls and SnappyMail theme tokens; message bodies stay untouched. */\nbody[data-flow-surface="rspamd"] { font:14px/1.6 system-ui,"Microsoft YaHei",sans-serif; color:#2d3544; background:#fff; --bs-primary:#3c68cb; --bs-link-color:#3c68cb; }\nbody[data-flow-surface="rspamd"].mail-control-shell { margin-left:194px!important; }\nbody[data-flow-surface="rspamd"] #navBar { background:#fff!important; border-bottom:1px solid #e6eaf0; padding:12px 20px; }\nbody[data-flow-surface="rspamd"] #mainUI>.container-fluid { padding:20px 24px; }\nbody[data-flow-surface="rspamd"] .card { border:1px solid #e6eaf0; border-radius:5px; box-shadow:none!important; }\nbody[data-flow-surface="rspamd"] #mainUI .row>* { min-width:0; }\nbody[data-flow-surface="rspamd"] .card { min-width:0; max-width:100%; }\nbody[data-flow-surface="rspamd"] .card-body { min-width:0; overflow-x:auto; }\nbody[data-flow-surface="rspamd"] .card-body svg { max-width:100%; }\nbody[data-flow-surface="rspamd"] .card-header { padding:13px 16px; background:#f7f8fb; background-image:none; border-color:#e6eaf0; color:#627087; }\nbody[data-flow-surface="rspamd"] .nav-link { color:#627087; border-radius:4px; }\nbody[data-flow-surface="rspamd"] .nav-link.active { background:#edf2fc!important; color:#3c68cb!important; }\nbody[data-flow-surface="rspamd"] .btn { border-radius:4px; box-shadow:none; }\nbody[data-flow-surface="rspamd"] .btn-primary { --bs-btn-bg:#3c68cb; --bs-btn-border-color:#3c68cb; --bs-btn-hover-bg:#315bb7; --bs-btn-hover-border-color:#315bb7; }\nbody[data-flow-surface="rspamd"] :is(.form-control,.form-select) { border-color:#dce2eb; border-radius:4px; }\nbody[data-flow-surface="rspamd"] .table thead th { background:#f7f8fb; font-size:12px; font-weight:500; color:#627087; }\nbody[data-flow-surface="rspamd"] .table :is(td,th) { padding:10px 12px; border-color:#e6eaf0; }\nbody[data-flow-surface="rspamd"] .modal-dialog { max-width:min(800px,calc(100vw - 32px)); min-height:calc(100dvh - 32px); margin:16px auto; display:flex; align-items:center; }\nbody[data-flow-surface="rspamd"] .modal-content { max-height:calc(100dvh - 32px); border:1px solid #e6eaf0; border-radius:6px; }\nbody[data-flow-surface="rspamd"] .modal-body { overflow:auto; }\nbody[data-flow-surface="rspamd"] #mail-control-nav-toggle { background:#fff; color:#627087; border-bottom:1px solid #e6eaf0; }\nbody#rl-app {\n color-scheme:light; --main-color:#2d3544; --main-bg-color:#f9fafc; --main-bg-image:none;\n --fontSans:system-ui,"Microsoft YaHei",sans-serif; --loading-color:#68788e; --loading-text-shadow:none;\n --login-color:#2d3544; --login-bg-color:#fff; --login-box-shadow:0 12px 45px #23385612; --login-border:1px solid #e6eaf0; --login-border-radius:6px;\n --dropdown-menu-color:#2d3544; --dropdown-menu-bg-color:#fff; --dropdown-menu-hover-bg-color:#edf2fc; --dropdown-menu-hover-color:#3c68cb; --dropdown-menu-disable-color:#99a3b3;\n --folders-color:#68788e; --folders-disabled-color:#99a3b3; --folders-selected-color:#3c68cb; --folders-selected-bg-color:#edf2fc; --folders-focused-color:#3c68cb; --folders-focused-bg-color:#edf2fc; --folders-hover-color:#2d3544; --folders-hover-bg-color:#eef1f7; --folders-drop-color:#3c68cb; --folders-drop-bg-color:#edf2fc;\n --settings-menu-color:#68788e; --settings-menu-selected-color:#3c68cb; --settings-menu-selected-bg-color:#edf2fc; --settings-menu-hover-color:#2d3544; --settings-menu-hover-bg-color:#eef1f7; --message-list-toolbar-bg-color:#fff;\n background-image:none!important;\n}\nbody#rl-app :is(.thm-message-list-top-toolbar,.thm-message-list-bottom-toolbar) { background:#fff!important; border-color:#e6eaf0; box-shadow:none; }\nbody#rl-app #rl-left { border-right:1px solid #e6eaf0; }\nbody#rl-app .btn { border-radius:4px; text-shadow:none; box-shadow:none; }\nbody#rl-app .btn-primary { color:#fff; background:#3c68cb; background-image:none; border-color:#3c68cb; }\nbody#rl-app .btn-primary:hover { background:#315bb7; border-color:#315bb7; }\nbody#rl-app .buttonCompose { background:#3c68cb!important; background-image:none!important; border-color:#3c68cb!important; color:#fff!important; }\nbody#rl-app .messageListItem { border-color:#e6eaf0; }\nbody#rl-app .messageListItem.unseen { background:#f4f7fd; border-left-color:#3c68cb; }\nbody#rl-app .messageListItem.selected { background:#edf2fc; }\nbody#rl-app :is(input[type=text],input[type=password],input[type=email],textarea,select) { border-color:#dce2eb; border-radius:4px; }\nbody#rl-app .dropdown-menu { border:1px solid #e6eaf0; border-radius:5px; box-shadow:0 10px 30px #23385618; }\n@media(max-width:900px) {\n body[data-flow-surface="rspamd"].mail-control-shell { margin-left:0!important; padding-top:44px; }\n body[data-flow-surface="rspamd"] #mainUI>.container-fluid { padding:16px 12px; }\n body[data-flow-surface="rspamd"] #navBar { padding:10px 12px; }\n body[data-flow-surface="rspamd"] .table-responsive { max-width:100%; overflow:auto; }\n}\n', 'flow-surfaces.js': "(function(){\n 'use strict';\n function init(){\n  if(document.getElementById('navBar')&&document.getElementById('mainUI'))document.body.dataset.flowSurface='rspamd';\n }\n if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();\n})();\n", 'flow-bootstrap.js': "/* Runs in head. Only marks theme surfaces and prioritises existing table columns. */\n(function () {\n  'use strict';\n  var path = location.pathname;\n  var embedded = window.self !== window.top || new URLSearchParams(location.search).get('embedded') === '1';\n  var native = path.indexOf('/admin/') === 0 && path.indexOf('/admin/mail-control/') !== 0 && path.indexOf('/admin/antispam/') !== 0;\n  var rspamd = path.indexOf('/admin/antispam/') === 0;\n  if (embedded) document.documentElement.classList.add('flow-embedded-surface');\n  function apply() {\n    var body = document.body;\n    if (!body) return;\n    if (native) body.classList.add('mailu-flow-admin');\n    if (native) document.querySelectorAll('.main-sidebar').forEach(function (sidebar) { sidebar.classList.add('flow-sidebar-surface'); });\n    if (rspamd) {\n      body.dataset.flowSurface = 'rspamd';\n      if (!embedded) body.classList.add('mail-control-shell');\n    }\n    // Mailu's DataTables app initialises at the end of body. Set priorities as\n    // the table is parsed so its first Responsive pass retains the domain name.\n    if (native && (path === '/admin/domain' || path === '/admin/domain/')) {\n      document.querySelectorAll('table.dataTable thead tr').forEach(function (row) {\n        if (row.cells.length < 3) return;\n        row.cells[2].dataset.priority = '1';\n        row.cells[0].dataset.priority = '2';\n        row.cells[1].dataset.priority = '3';\n      });\n    }\n  }\n  var observer = new MutationObserver(apply);\n  observer.observe(document.documentElement, {childList:true, subtree:true});\n  apply();\n  document.addEventListener('DOMContentLoaded', function () { apply(); observer.disconnect(); }, {once:true});\n})();\n", 'flow-shell.css': '/* Font Awesome 5 Free, the same icon set shipped by Mailu\'s vendor.css.\n * Icons: CC BY 4.0; fonts: SIL OFL 1.1. https://fontawesome.com/license/free */\n@font-face{font-family:"Font Awesome 5 Free";font-style:normal;font-weight:900;font-display:swap;src:url("/static/fa-solid-900.woff2") format("woff2")}\n.flow-server-sidebar .fas,#mail-control-nav-toggle .fas{font-family:"Font Awesome 5 Free";font-weight:900;font-style:normal;font-variant:normal;text-rendering:auto;line-height:1;-webkit-font-smoothing:antialiased}\n.flow-server-sidebar .fa-search:before{content:"\\f002"}.flow-server-sidebar .fa-envelope:before{content:"\\f0e0"}.flow-server-sidebar .fa-paper-plane:before{content:"\\f1d8"}.flow-server-sidebar .fa-hdd:before{content:"\\f0a0"}.flow-server-sidebar .fa-share-square:before{content:"\\f14d"}.flow-server-sidebar .fa-users:before{content:"\\f0c0"}.flow-server-sidebar .fa-bullhorn:before{content:"\\f0a1"}.flow-server-sidebar .fa-code:before{content:"\\f121"}.flow-server-sidebar .fa-wrench:before{content:"\\f0ad"}.flow-server-sidebar .fa-lock:before{content:"\\f023"}.flow-server-sidebar .fa-plane:before{content:"\\f072"}.flow-server-sidebar .fa-ticket-alt:before{content:"\\f3ff"}.flow-server-sidebar .fa-laptop:before{content:"\\f109"}.flow-server-sidebar .fa-user:before{content:"\\f007"}.flow-server-sidebar .fa-reply-all:before{content:"\\f122"}.flow-server-sidebar .fa-trash-alt:before{content:"\\f2ed"}.flow-server-sidebar .fa-globe:before{content:"\\f0ac"}.flow-server-sidebar .fa-life-ring:before{content:"\\f1cd"}.flow-server-sidebar .fa-sign-out-alt:before{content:"\\f2f5"}.flow-server-sidebar .fa-external-link-alt:before{content:"\\f35d"}#mail-control-nav-toggle .fa-bars:before{content:"\\f0c9"}\n:is(body.flow-tools,body[data-flow-surface="rspamd"]) #mail-control-side-nav.flow-server-sidebar{position:fixed;inset:0 auto 0 0;width:194px;height:100dvh;z-index:1000;background:#f9fafc;color:#2d3544;border-right:1px solid #e6eaf0;font:14px/1.5 system-ui,"Microsoft YaHei",sans-serif}\n:is(body.flow-tools,body[data-flow-surface="rspamd"]) .flow-server-sidebar .brand-link{display:flex;align-items:center;gap:10px;height:74px;padding:0 20px;color:#2d3544;text-decoration:none;border-bottom:1px solid #e6eaf0;font-size:22px;font-weight:650;line-height:1.2}\n:is(body.flow-tools,body[data-flow-surface="rspamd"]) .flow-server-sidebar .brand-image{width:25px;height:25px;object-fit:contain;border-radius:4px}\n:is(body.flow-tools,body[data-flow-surface="rspamd"]) .flow-server-sidebar .sidebar{display:flex;flex-direction:column;height:calc(100dvh - 74px);min-height:0;padding:0 9px;overflow-x:hidden;overflow-y:auto;scrollbar-width:thin;background:transparent}\n:is(body.flow-tools,body[data-flow-surface="rspamd"]) .flow-server-sidebar .user-panel{display:flex;align-items:center;gap:9px;flex:none;min-height:58px;padding:12px 3px;margin:0 3px 2px;border-bottom:1px solid #e6eaf0;white-space:normal;overflow:visible}\n:is(body.flow-tools,body[data-flow-surface="rspamd"]) .flow-server-sidebar .user-panel .image{flex:none}.flow-server-sidebar .user-panel .image>div{display:grid;place-items:center;width:28px;height:28px;border-radius:6px;background:#eaf0fb}.flow-server-sidebar .user-panel .image i{font-size:14px;color:#3c68cb}.flow-server-sidebar .user-panel .info{min-width:0;flex:1}.flow-server-sidebar .user-panel .info a{color:#2d3544;font-size:12px;line-height:18px;text-decoration:none;overflow-wrap:anywhere}\n:is(body.flow-tools,body[data-flow-surface="rspamd"]) .flow-server-sidebar nav{flex:1 0 auto;min-width:0}.flow-server-sidebar .nav-sidebar{width:100%;margin:0;padding:0;list-style:none}.flow-server-sidebar .nav-sidebar .nav-header{padding:17px 10px 7px;color:#68788e;font-size:12px;font-weight:500;line-height:18px}.flow-server-sidebar .nav-sidebar .nav-item{width:100%;margin:0}.flow-server-sidebar .nav-sidebar .nav-link{position:relative;display:flex;align-items:center;gap:10px;min-height:36px;width:100%;padding:7px 10px;margin:0 0 2px;border-radius:4px;color:#68788e;font-size:14px;line-height:22px;text-decoration:none;white-space:normal}.flow-server-sidebar .nav-sidebar .nav-link:hover,.flow-server-sidebar .nav-sidebar .nav-link:focus-visible{background:#eef1f7;color:#2d3544}.flow-server-sidebar .nav-sidebar .nav-link.active{background:#edf2fc;color:#3c68cb;font-weight:600}.flow-server-sidebar .nav-sidebar .nav-link.active:before{content:"";position:absolute;left:0;top:8px;bottom:8px;width:2px;border-radius:2px;background:#3c68cb}.flow-server-sidebar .nav-sidebar .nav-icon{flex:none;width:18px;min-width:18px;margin:0;text-align:center;font-size:16px}.flow-server-sidebar .nav-sidebar p{display:block;width:auto;min-width:0;margin:0;line-height:22px;overflow-wrap:anywhere}.flow-server-sidebar .nav-sidebar .text-xs{font-size:10px;margin-left:3px}\n:is(body.flow-tools,body[data-flow-surface="rspamd"]) .flow-server-sidebar a:focus-visible,:is(body.flow-tools,body[data-flow-surface="rspamd"]) .flow-server-sidebar button:focus-visible,:is(body.flow-tools,body[data-flow-surface="rspamd"]) #mail-control-nav-toggle:focus-visible{outline:2px solid #3c68cb;outline-offset:2px}\n:is(body.flow-tools,body[data-flow-surface="rspamd"]) .flow-server-sidebar .flow-shell-close{display:none}\n:is(body.flow-tools,body[data-flow-surface="rspamd"]) #mail-control-nav-toggle,:is(body.flow-tools,body[data-flow-surface="rspamd"]) #mail-control-nav-backdrop{display:none}\nhtml.flow-embedded-surface :is(body.flow-tools,body[data-flow-surface="rspamd"]) .flow-server-sidebar,html.flow-embedded-surface :is(body.flow-tools,body[data-flow-surface="rspamd"]) #mail-control-nav-toggle{display:none!important}\n@media(max-width:900px){\n :is(body.flow-tools,body[data-flow-surface="rspamd"]) #mail-control-side-nav.flow-server-sidebar{width:236px;transform:translateX(-100%);transition:transform .15s ease;z-index:1000}\n :is(body.flow-tools,body[data-flow-surface="rspamd"]).mail-control-nav-open #mail-control-side-nav.flow-server-sidebar{transform:translateX(0)}\n :is(body.flow-tools,body[data-flow-surface="rspamd"]) .flow-server-sidebar .flow-shell-close{display:flex;position:absolute;right:8px;top:20px;width:32px;height:32px;align-items:center;justify-content:center;padding:0;min-height:0;border:0;border-radius:4px;background:transparent;color:#68788e;font:25px/1 system-ui;cursor:pointer;z-index:1}\n :is(body.flow-tools,body[data-flow-surface="rspamd"]) #mail-control-nav-toggle{display:flex;align-items:center;gap:10px;position:fixed;top:0;left:0;right:0;height:44px;z-index:900;width:100%;border:0;border-bottom:1px solid #e6eaf0;border-radius:0;background:#fff;color:#68788e;padding:0 14px;font:14px system-ui;cursor:pointer}\n :is(body.flow-tools,body[data-flow-surface="rspamd"]).mail-control-nav-open #mail-control-nav-backdrop{display:block;position:fixed;inset:0;z-index:999;background:#1b294955;border:0;width:100%;height:100%;border-radius:0;padding:0;margin:0}\n :is(body.flow-tools,body[data-flow-surface="rspamd"]).mail-control-nav-open{overflow:hidden}\n :is(body.flow-tools,body[data-flow-surface="rspamd"]) .flow-server-sidebar .brand-link{padding-right:45px!important}\n}\n@media(prefers-reduced-motion:reduce){:is(body.flow-tools,body[data-flow-surface="rspamd"]) #mail-control-side-nav.flow-server-sidebar{transition:none}}\n', 'flow-shell.js': "/* Hydrate the already-rendered navigation; never fetch account/menu data. */\n(function(){\n 'use strict';\n var host=document.getElementById('mail-control-side-nav');\n if(!host||!host.classList.contains('flow-server-sidebar')||self!==top)return;\n var toggle=document.getElementById('mail-control-nav-toggle'),close=document.getElementById('flow-shell-close'),backdrop=document.getElementById('mail-control-nav-backdrop');\n var inertNodes=[],previousFocus=null,media=matchMedia('(max-width:900px)');\n function setOpen(value,restore){\n  document.body.classList.toggle('mail-control-nav-open',value);toggle.setAttribute('aria-expanded',String(value));\n  if(value){previousFocus=document.activeElement;inertNodes=Array.from(document.body.children).filter(function(n){return n!==host&&n!==toggle&&n!==backdrop&&n.tagName!=='SCRIPT'&&n.tagName!=='STYLE'&&!n.inert});inertNodes.forEach(function(n){n.inert=true});close.focus()}\n  else{inertNodes.forEach(function(n){n.inert=false});inertNodes=[];if(restore!==false)(previousFocus&&previousFocus.isConnected?previousFocus:toggle).focus()}\n }\n toggle.addEventListener('click',function(){setOpen(true)});close.addEventListener('click',function(){setOpen(false)});backdrop.addEventListener('click',function(){setOpen(false)});\n document.addEventListener('keydown',function(e){\n  if(!document.body.classList.contains('mail-control-nav-open'))return;\n  if(e.key==='Escape'){e.preventDefault();setOpen(false);return}\n  if(e.key!=='Tab')return;\n  var nodes=Array.from(host.querySelectorAll('a[href],button:not([disabled])')).filter(function(n){return n.getClientRects().length});if(!nodes.length)return;\n  var first=nodes[0],last=nodes[nodes.length-1];\n  if(e.shiftKey&&(document.activeElement===first||!host.contains(document.activeElement))){e.preventDefault();last.focus()}\n  else if(!e.shiftKey&&(document.activeElement===last||!host.contains(document.activeElement))){e.preventDefault();first.focus()}\n });\n media.addEventListener('change',function(){if(!media.matches)setOpen(false,false)});\n})();\n", 'flow-help.css': '/* Inline, non-modal usage notes for the 秩序蓝白 theme. */\n.flow-help-card {\n  width:100%; max-width:100%; grid-column:1 / -1; margin:0 0 18px; padding:14px 18px;\n  border:1px solid #dbe4f4; border-left:3px solid #3c68cb; border-radius:6px;\n  background:#f7f9fe; color:#2d3544; box-sizing:border-box; overflow-wrap:anywhere;\n}\n.flow-help-card * { box-sizing:border-box; }\n.flow-help-title { margin:0 0 5px; color:#315bb7; font-size:15px; line-height:1.5; font-weight:650; }\n.flow-help-text, .flow-help-example { margin:3px 0 0; color:#596a83; font-size:13px; line-height:1.7; }\n.flow-help-example { color:#405574; }\n.flow-help-example strong { color:#315bb7; font-weight:600; }\nbody.flow-tools > main > .flow-help-card { margin-bottom:16px; }\nbody.flow-tools > main > .flow-help-card + .panel,\nbody.flow-tools > main > .flow-help-card + .grid,\nbody.flow-tools > main > .flow-help-card + .filters { margin-top:0; }\n@media (max-width:900px) {\n  .flow-help-card { margin-bottom:14px; padding:12px 14px; }\n  .flow-help-title { font-size:14px; }\n  .flow-help-text, .flow-help-example { font-size:12px; line-height:1.65; }\n}\n', 'flow-help.js': "/* Static, route-aware usage notes for Mailu pages. No network requests or form hooks. */\n(function () {\n  'use strict';\n\n  var notes = {\n    domain: ['域名管理', '先新增并验证域名，再为域名配置邮箱、别名和投递策略。', '例：example.com；确认 DNS 的 MX、SPF、DKIM 与 DMARC 指向当前 Mailu。'],\n    alias: ['别名管理', '别名把一个收件地址映射到一个或多个目标地址；目标可以是站内邮箱，也可以是外部邮箱。', '例：sales@example.com → support@example.com。整域转发：别名前缀填写 % 并勾选 SQL LIKE 通配，将 %@example.com 指向目标；该域已有邮箱也会转发并保留本地副本，之后新增的邮箱自动继承。普通别名和前缀通配仅按原规则处理未建邮箱；目标相同只投递一份，循环目标会跳过。'],\n    'alias-create': ['新增别名', '填写来源前缀和目标邮箱；多个目标按页面提示分隔，可以填写外部邮箱。', '例：info → help@example.com。整域转发填写 % 并勾选 SQL LIKE 通配：已有及今后新建的邮箱会自动保留副本并转发，无需逐个开启用户转发。'],\n    'alias-edit': ['编辑别名', '修改来源或目标后保存，已有邮件不会被搬移；保存后再次检查来源地址和全部目标。', '例：把 old@example.com 的目标从 support@example.com 改为 help@example.com。'],\n    relay: ['中继域', '中继域把指定域的邮件交给外部 SMTP；确认对端允许当前服务器后再保存并测试投递。', '例：smtp.example.com:25；也可按对端要求使用 mx:example.com 或 lmtp:example.com，普通本地域仍按本地投递。'],\n    alternative: ['替代域名', '替代域名把一个备用域映射到主域的邮箱地址；先确认主域邮箱已经存在，再测试收件和发件。', '例：备用域 alias.example.com 映射主域 example.com，发送给 alice@alias.example.com 时对应主域邮箱接收。'],\n    user: ['邮箱用户', '创建用户时选择已配置域名并设置初始密码；修改配额或状态后，建议用客户端和网页邮箱分别验证。停用主要控制登录状态，请按业务需要另行处理投递。', '例：alice@example.com；密码请使用随机长密码，不要复用网站后台密码。'],\n    'user-create': ['新增邮箱', '填写本地部分、域名和初始密码后保存；首次登录后建议立即更新密码并检查自动回复。', '例：alice + example.com → alice@example.com。'],\n    'user-edit': ['编辑邮箱', '可调整状态、配额及用户属性；停用控制账号登录，请先确认业务影响和后续收件安排。', '例：将离职账号设为停用前，先导出或转交仍需保留的邮件。'],\n    settings: ['账户设置', '可设置显示名称、垃圾邮件处理和个人邮件转发；转发时填写目标并决定是否保留本地副本。域名 % 通配副本规则自动生效，无需在这里逐个设置。', '例：alice@example.com 转发到 external@example.net，勾选保留副本后两个邮箱均可收件；若域名副本规则生效，本地副本仍会保留。'],\n    reply: ['自动回复', '启用后设置回复主题、正文和生效时间；先用外部邮箱发送普通邮件验证回复内容。', '例：主题“已收到您的来信”，正文写明预计回复时间；避免在正文放置密码或敏感信息。'],\n    password: ['更新密码', '按页面要求填写并确认新密码后保存；保存完成后重新登录并更新客户端保存的凭据。', '例：使用至少 14 位随机密码，包含大小写、数字和符号。'],\n    token: ['认证令牌', '令牌用于邮箱客户端等登录场景；只在创建时保存密钥，泄露后立即撤销并重新创建。', '例：为手机邮箱客户端单独创建一个令牌，不要把它当作本扩展的营销 API 密钥。'],\n    fetch: ['外部邮箱收取', '填写外部邮箱服务器、端口、加密方式及登录凭据，保存后按收取周期导入邮件；这是主动拉取，不是 SMTP 自动转发。', '例：从 pop.example.net:995 使用 TLS 收取 alice@example.net 的来信，导入当前邮箱；服务器是否支持 POP3/IMAP 以页面选项为准。'],\n    client: ['客户端设置', '按页面显示的 IMAP、SMTP、加密方式和端口配置客户端；优先使用 TLS。', '例：SMTP 通常使用 587 + STARTTLS；具体端口以此页和客户端提示为准。'],\n    admin: ['管理员', '仅向可信人员授予管理员权限；变更后用目标账号重新登录检查权限范围。', '例：日常收发邮件使用普通邮箱账号，管理操作使用独立管理员账号。'],\n    announcement: ['公告', '公告会显示在 Mailu 管理页面；内容保持简短并注明生效时间，保存后检查普通用户看到的范围。', '例：维护窗口：2026-10-20 02:00–03:00（北京时间）。'],\n    control: ['邮件控制', '选择邮箱与文件夹查询邮件，点击查看正文；发送前可以先验证内容，删除操作请核对选择范围。', '例：先定位来信，再打开正文确认；验证发件内容不会提交实际邮件。'],\n    deliverability: ['投递护航', '统一管理出站纯 IPv4 策略、腾讯/网易/Gmail 分域名平滑限速队列、硬退信死信自动熔断名单、外部 SMTP 智能分流与全站多域名 DNS 信誉体检。', '例：将 qq.com 设为慢速队列（并发 1、间隔 12 秒），遇到 550 Mailbox not found 自动拉入本地熔断名单，保护发信 IP 与域名信誉。'],\n    global: ['全局邮件查询', '域名、邮箱前缀和完整邮箱支持精确筛选，关键词用于搜索邮件；打开邮件后可查看正文、附件并删除选中的邮件。', '例：域名 example.com + 前缀 support，只匹配 support@example.com；不会把 support1@example.com 一并纳入。'],\n    custom: ['自定义发件', '选择本站域名并填写任意合法前缀即可发件；发送前检查收件人、回复地址和附件。', '例：1@example.com；地址无需预先创建，但回复地址应填写一个实际可收件邮箱。'],\n    accounts: ['批量邮箱', '先选择域名，再逐行填写邮箱前缀或完整地址；批量删除前确认勾选范围和数据保留要求。', '例：alice、bob、team@example.com；初始密码不要直接在聊天或工单中传播。'],\n    marketing: ['邮件营销', '先建立联系人、模板和发件设置，再创建任务；正式发送前使用测试邮箱检查排版和退订链接。', '例：先发送给 test@example.com，确认主题、正文、链接和统计后再安排任务。'],\n    api: ['发件 API', '为每个调用方单独创建 API 密钥并限制用途；请求失败时先查看状态、时间范围和响应信息。', '例：服务端使用 Authorization: Bearer <API_KEY>；密钥只放在服务端环境变量中。'],\n    task: ['营销任务', '选择发件人、联系人组和模板后检查预览，再选择立即发送或定时发送；发送中的任务不要重复提交。', '例：先选择 test@example.com 所在测试组，确认预览后再设置发送时间。'],\n    antispam: ['反垃圾邮件', '先查看状态、吞吐量和历史记录定位问题；修改配置前记录原值，保存后用测试邮件验证判断结果。', '例：查看 test@example.com 的测试邮件评分；不要为解决一封邮件被拦截而整体关闭过滤。'],\n  };\n\n  function keyFor(pathname, search) {\n    var path = (pathname || '').replace(/\\/+$/, '') || '/';\n    var query = new URLSearchParams(search || '');\n    if (path === '/admin/domain' || /^\\/admin\\/domain\\/(create|edit|details)(\\/|$)/.test(path)) return 'domain';\n    if (path === '/admin/alias' || /^\\/admin\\/alias\\/list(\\/|$)/.test(path)) return 'alias';\n    if (/^\\/admin\\/alias\\/(create|new)(\\/|$)/.test(path)) return 'alias-create';\n    if (/^\\/admin\\/alias\\/edit(\\/|$)/.test(path) || /^\\/admin\\/alias\\/\\d+$/.test(path)) return 'alias-edit';\n    if (path === '/admin/user' || /^\\/admin\\/user\\/list(\\/|$)/.test(path)) return 'user';\n    if (/^\\/admin\\/user\\/(create|new)(\\/|$)/.test(path)) return 'user-create';\n    if (/^\\/admin\\/user\\/edit(\\/|$)/.test(path) || /^\\/admin\\/user\\/\\d+$/.test(path)) return 'user-edit';\n    if (path === '/admin/user/settings' || /^\\/admin\\/user\\/usersettings(\\/|$)/.test(path)) return 'settings';\n    if (/^\\/admin\\/user\\/reply(\\/|$)/.test(path)) return 'reply';\n    if (/^\\/admin\\/user\\/password(\\/|$)/.test(path)) return 'password';\n    if (/^\\/admin\\/token\\/(list|create|delete)(\\/|$)/.test(path)) return 'token';\n    if (/^\\/admin\\/fetch\\/(list|create|edit|delete)(\\/|$)/.test(path)) return 'fetch';\n    if (path === '/admin/client') return 'client';\n    if (path === '/admin/admin/list' || /^\\/admin\\/admin\\/create(\\/|$)/.test(path) || /^\\/admin\\/manager\\/list(\\/|$)/.test(path)) return 'admin';\n    if (path === '/admin/relay/alternative' || /^\\/admin\\/alternative(\\/|$)/.test(path)) return 'alternative';\n    if (path === '/admin/relay' || /^\\/admin\\/relay\\/(create|edit|delete)(\\/|$)/.test(path)) return 'relay';\n    if (path === '/admin/announcement') return 'announcement';\n    if (path === '/admin/antispam') return 'antispam';\n    if (path === '/admin/mail-control' || path === '/admin/mail-control/') return 'control';\n    if (path === '/admin/mail-control/deliverability') return 'deliverability';\n    if (path === '/admin/mail-control/global') return 'global';\n    if (path === '/admin/mail-control/custom-send') return 'custom';\n    if (path === '/admin/mail-control/accounts') return 'accounts';\n    if (path === '/admin/mail-control/marketing/task') return 'task';\n    if (path === '/admin/mail-control/marketing' || path === '/admin/mail-control/marketing/manage') return query.get('tab') === 'api' ? 'api' : 'marketing';\n    return null;\n  }\n\n  function makeCard(note) {\n    var card = document.createElement('section');\n    card.className = 'flow-help-card';\n    card.dataset.flowHelpCard = 'true';\n    card.setAttribute('aria-label', '使用方法');\n    var title = document.createElement('h2');\n    title.className = 'flow-help-title';\n    title.textContent = '使用方法：' + note[0];\n    var text = document.createElement('p');\n    text.className = 'flow-help-text';\n    text.textContent = note[1];\n    var example = document.createElement('p');\n    example.className = 'flow-help-example';\n    var label = document.createElement('strong');\n    label.textContent = '示例与边界：';\n    example.append(label, document.createTextNode(note[2]));\n    card.append(title, text, example);\n    return card;\n  }\n\n  function mount() {\n    if (document.documentElement.dataset.flowHelpReady === '1') return;\n    var key = keyFor(location.pathname, location.search);\n    var note = key && notes[key];\n    if (!note) return;\n    var host;\n    if (location.pathname.indexOf('/admin/mail-control') === 0) {\n      host = document.querySelector('body.flow-tools > main') || document.querySelector('body.flow-tools main');\n    } else {\n      host = document.querySelector('.content-wrapper > .content') || document.querySelector('.content-wrapper .content') || (key === 'antispam' && document.querySelector('#mainUI > .container-fluid'));\n    }\n    if (!host || host.querySelector(':scope > [data-flow-help-card]')) return;\n    host.insertBefore(makeCard(note), host.firstElementChild || null);\n    document.documentElement.dataset.flowHelpReady = '1';\n  }\n\n  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mount, { once: true });\n  else mount();\n})();\n", 'flow-upload.js': "/* Shared upload policy and genuine network progress. No global request hooks. */\n(function () {\n  'use strict';\n  if (window.MailUpload) return;\n  var policy = null, panel = null, line = null, progress = null, busy = false;\n  var policyUrl = '/admin/mail-control/api/uploads/policy';\n  function bytes(value) {\n    value = Math.max(0, Number(value) || 0);\n    if (value < 1024) return value + ' B';\n    if (value < 1048576) return (value / 1024).toFixed(1) + ' KB';\n    return (value / 1048576).toFixed(1) + ' MB';\n  }\n  function hint() {\n    return policy ? '最多 ' + policy.max_count + ' 个附件；单个 ≤ ' + policy.single_mb + ' MB；附件合计 ≤ ' + policy.total_mb + ' MB；整封邮件 ≤ ' + policy.message_mb + ' MB。' : '正在读取全站附件限制…';\n  }\n  function mount() {\n    if (panel) return;\n    var input = document.querySelector('input[type=file]#files,input[type=file]#attachments');\n    if (!input) return;\n    var style = document.createElement('style');\n    style.textContent = '.mail-upload-state{margin:10px 0 14px;padding:12px 14px;border:1px solid #e4eaf4;border-radius:6px;background:#f7f9fd;font-size:12px;line-height:1.65;color:#67758a}.mail-upload-state p{margin:0}.mail-upload-state progress{display:block;width:100%;height:8px;margin-top:9px;accent-color:#3c68cb}.mail-upload-state[data-error=true]{border-color:#e6b6bd;color:#aa3e4a;background:#fff7f8}.mail-upload-state [hidden]{display:none!important}';\n    document.head.appendChild(style);\n    panel = document.createElement('div');\n    panel.className = 'mail-upload-state';\n    panel.setAttribute('role', 'status');\n    panel.setAttribute('aria-live', 'polite');\n    var note = document.createElement('p'); note.dataset.uploadHint = ''; note.textContent = hint();\n    line = document.createElement('p'); line.hidden = true;\n    progress = document.createElement('progress'); progress.max = 100; progress.hidden = true;\n    panel.append(note, line, progress); input.insertAdjacentElement('afterend', panel);\n  }\n  function show(message, value, error) {\n    mount(); if (!panel) return;\n    panel.dataset.error = error ? 'true' : 'false';\n    line.hidden = !message; line.textContent = message || '';\n    progress.hidden = value === false;\n    if (typeof value === 'number') progress.value = Math.max(0, Math.min(100, value));\n    else progress.removeAttribute('value');\n  }\n  function validate(files) {\n    if (!policy) throw Error('附件限制尚未加载，请稍后重试');\n    files = Array.from(files || []);\n    if (files.length > Number(policy.max_count)) throw Error('附件数量不能超过 ' + policy.max_count + ' 个');\n    var total = 0;\n    files.forEach(function (file) {\n      var size = Number(file.size);\n      if (!Number.isFinite(size) || size < 0) throw Error('无法确认附件大小，请重新选择文件');\n      if (size > Number(policy.single_mb) * 1048576) throw Error((file.name || file.filename || '附件') + ' 超过单个 ' + policy.single_mb + ' MB 限制');\n      total += size;\n    });\n    if (total > Number(policy.total_mb) * 1048576) throw Error('附件合计 ' + bytes(total) + '，超过 ' + policy.total_mb + ' MB 限制');\n    return {count: files.length, bytes: total};\n  }\n  function reading(loaded, total) {\n    show('正在读取本地附件：' + bytes(loaded) + ' / ' + bytes(total) + '；尚未上传', total > 0 ? loaded / total * 100 : 0, false);\n  }\n  function reset() { if (!busy) show('', false, false); }\n  function selectedFilesChanged(input, error) {\n    // Only custom-send replaces its whole file selection. The API editor keeps\n    // an accumulated attachment list managed by its own valid change handler.\n    if (input.id !== 'files' || !document.getElementById('compose')) return;\n    var result = document.getElementById('result');\n    if (result) { result.classList.remove('visible'); result.textContent = ''; }\n    var files = Array.from(input.files || []), summary = document.getElementById('file-summary');\n    if (summary) summary.textContent = files.length ? files.map(function (file) { return file.name + ' (' + bytes(file.size) + ')'; }).join('、') : '未选择附件';\n    var status = document.getElementById('status');\n    if (status) {\n      status.className = error ? 'error' : 'muted';\n      status.textContent = error ? error.message : files.length ? '附件选择已更新，请重新检查发送内容。' : '当前未选择附件，请重新检查发送内容。';\n    }\n  }\n  var ready = fetch(policyUrl, {credentials: 'same-origin', cache: 'no-store'}).then(async function (response) {\n    var data; try { data = await response.json(); } catch (_) { throw Error('读取附件限制失败，请重新登录后重试'); }\n    if (!response.ok || data.error) throw Error(data.error || '读取附件限制失败（HTTP ' + response.status + '）');\n    var value = data.policy;\n    if (!value || ['single_mb', 'total_mb', 'max_count', 'message_mb'].some(function (key) { return !Number.isFinite(Number(value[key])) || Number(value[key]) <= 0; })) throw Error('服务器返回的附件限制无效');\n    policy = value; mount();\n    if (panel) panel.querySelector('[data-upload-hint]').textContent = hint();\n    return policy;\n  });\n  ready.catch(function (error) { show(error.message, false, true); });\n  function send(url, options) {\n    options = options || {};\n    return ready.then(function () {\n      if (busy) throw Error('已有上传请求正在处理，请等待完成');\n      if (options.signal && options.signal.aborted) throw Error('上传已取消');\n      busy = true;\n      show('准备上传请求…', 0, false);\n      return new Promise(function (resolve, reject) {\n        var xhr = new XMLHttpRequest(), done = false, abort;\n        function finish(error, value) {\n          if (done) return; done = true; busy = false;\n          if (options.signal && abort) options.signal.removeEventListener('abort', abort);\n          if (error) { show(error.message, false, true); reject(error); }\n          else { show('服务器已完成处理。', 100, false); resolve(value); }\n        }\n        try {\n          xhr.open(options.method || 'POST', new URL(url, location.href).href, true);\n          xhr.timeout = Number(options.timeout) || 300000;\n          xhr.withCredentials = options.credentials === 'include';\n          var headers = new Headers(options.headers || {});\n          headers.forEach(function (value, key) { xhr.setRequestHeader(key, value); });\n          xhr.upload.onprogress = function (event) {\n            if (event.lengthComputable && event.total > 0) {\n              var percent = Math.min(100, event.loaded / event.total * 100);\n              show('正在上传请求：' + bytes(event.loaded) + ' / ' + bytes(event.total) + '（' + percent.toFixed(1) + '%，含编码数据）', percent, false);\n            } else show('正在上传请求：已上传 ' + bytes(event.loaded), null, false);\n            if (typeof options.onprogress === 'function') options.onprogress(event);\n          };\n          xhr.upload.onload = function () { show('请求上传完成，服务器正在验证并处理邮件，请勿重复提交…', null, false); };\n          xhr.onload = function () {\n            var value;\n            try { value = JSON.parse(xhr.responseText); } catch (_) {\n              finish(Error(xhr.status === 413 ? '请求超过服务器允许的大小，请调整附件限制或缩小附件' : '服务器返回异常响应（HTTP ' + xhr.status + '）')); return;\n            }\n            if (xhr.status < 200 || xhr.status >= 300 || value.error) finish(Error(value.error || '请求失败（HTTP ' + xhr.status + '）'));\n            else finish(null, value);\n          };\n          xhr.onerror = function () { finish(Error('网络连接失败，未确认邮件是否提交，请先查看结果再重试')); };\n          xhr.ontimeout = function () { finish(Error('服务器响应超时，未确认邮件是否提交，请先查看结果再重试')); };\n          xhr.onabort = function () { finish(Error('上传已取消；如已上传完成，请先确认服务器处理结果')); };\n          if (options.signal) { abort = function () { xhr.abort(); }; options.signal.addEventListener('abort', abort, {once: true}); }\n          xhr.send(options.body === undefined ? null : options.body);\n        } catch (error) { finish(error); }\n      });\n    });\n  }\n  document.addEventListener('change', function (event) {\n    var input = event.target;\n    if (!input.matches || !input.matches('input[type=file]#files,input[type=file]#attachments')) return;\n    try { var result = validate(input.files); selectedFilesChanged(input); show(result.count ? '已选择 ' + result.count + ' 个文件，合计 ' + bytes(result.bytes) + '；待提交后开始上传' : '', false, false); }\n    catch (error) { input.value = ''; selectedFilesChanged(input, error); event.stopImmediatePropagation(); show(error.message, false, true); }\n  }, true);\n  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mount, {once: true}); else mount();\n  window.MailUpload = {ready: ready, validate: validate, hint: hint, send: send, reading: reading, reset: reset};\n})();\n", 'flow-navigation.js': '(function () {\n  \'use strict\';\n  var rootPath = \'/admin/mail-control/\';\n  var entries = [\n    {label: \'全局邮件查询\', path: \'global/\', icon: \'fa-search\'},\n    {label: \'发送邮件查询\', path: \'sent/\', icon: \'fa-share-square\'},\n    {label: \'投递护航\', path: \'deliverability/\', icon: \'fa-shield-alt\'},\n    {label: \'邮件控制\', path: \'\', icon: \'fa-envelope\'},\n    {label: \'自定义发件\', path: \'custom-send/\', icon: \'fa-paper-plane\'},\n    {label: \'附件与存储\', path: \'storage/\', icon: \'fa-hdd\'},\n    {label: \'批量邮箱\', path: \'accounts/\', icon: \'fa-users\'},\n    {label: \'邮件营销\', path: \'marketing/\', icon: \'fa-bullhorn\'},\n    {label: \'发件 API\', path: \'marketing/?tab=api\', icon: \'fa-code\'},\n    {label: \'云笔记管理\', path: \'notes/\', icon: \'fa-book\'}\n  ];\n\n  function selected(item) {\n    var current = location.pathname.replace(/\\/+$/, \'\') || \'/\';\n    var target = new URL(rootPath + item.path, location.origin);\n    if (item.path === \'marketing/?tab=api\') {\n      return current === target.pathname.replace(/\\/+$/, \'\') && new URLSearchParams(location.search).get(\'tab\') === \'api\';\n    }\n    if (item.path === \'marketing/\') {\n      return current.indexOf(rootPath + \'marketing\') === 0 && new URLSearchParams(location.search).get(\'tab\') !== \'api\';\n    }\n    return current === target.pathname.replace(/\\/+$/, \'\');\n  }\n\n  function installLinks(sidebar) {\n    var list = sidebar.querySelector(\'.nav-sidebar\');\n    // The original admin template exposes this link only to global administrators.\n    if (!list || !list.querySelector(\'a[href="/admin/admin/list"]\') || list.querySelector(\'[data-mail-control-nav]\')) return false;\n    var domain = list.querySelector(\'a[href="/admin/domain"]\');\n    var before = domain ? domain.closest(\'li\').nextElementSibling : null;\n    var heading = document.createElement(\'li\');\n    heading.className = \'nav-header text-uppercase text-primary\';\n    heading.dataset.mailControlNav = \'header\';\n    heading.setAttribute(\'role\', \'none\');\n    heading.textContent = \'邮件工具\';\n    list.insertBefore(heading, before);\n    entries.forEach(function (item) {\n      var li = document.createElement(\'li\');\n      li.className = \'nav-item\';\n      li.dataset.mailControlNav = item.path || \'control\';\n      li.setAttribute(\'role\', \'none\');\n      var link = document.createElement(\'a\');\n      link.href = rootPath + item.path;\n      link.className = \'nav-link\' + (selected(item) ? \' active\' : \'\');\n      link.setAttribute(\'role\', \'menuitem\');\n      if (selected(item)) link.setAttribute(\'aria-current\', \'page\');\n      var icon = document.createElement(\'i\');\n      icon.className = \'nav-icon fa \' + item.icon;\n      icon.setAttribute(\'aria-hidden\', \'true\');\n      var label = document.createElement(\'p\');\n      label.textContent = item.label;\n      link.append(icon, label);\n      li.appendChild(link);\n      list.insertBefore(li, before);\n    });\n    var webmailLink = list.querySelector(\'a[href="/webmail"], a[href="/webmail/"]\');\n    if (webmailLink && !list.querySelector(\'a[href="/notes/"]\')) {\n      var nli = document.createElement(\'li\');\n      nli.className = \'nav-item\';\n      nli.dataset.mailControlNav = \'user-notes\';\n      nli.setAttribute(\'role\', \'none\');\n      var nlink = document.createElement(\'a\');\n      nlink.href = \'/notes/\';\n      nlink.className = \'nav-link\';\n      nlink.setAttribute(\'role\', \'menuitem\');\n      var nicon = document.createElement(\'i\');\n      nicon.className = \'nav-icon fa fa-book-open\';\n      nicon.setAttribute(\'aria-hidden\', \'true\');\n      var nlabel = document.createElement(\'p\');\n      nlabel.textContent = \'我的云笔记\';\n      nlink.append(nicon, nlabel);\n      nli.appendChild(nlink);\n      var wli = webmailLink.closest(\'li\');\n      if (wli && wli.parentNode) wli.parentNode.insertBefore(nli, wli.nextSibling);\n    }\n    var webmailLink = list.querySelector(\'a[href="/webmail"], a[href="/webmail/"]\');\n    if (webmailLink && !list.querySelector(\'a[href="/notes/"]\')) {\n      var nli = document.createElement(\'li\');\n      nli.className = \'nav-item\';\n      nli.dataset.mailControlNav = \'user-notes\';\n      nli.setAttribute(\'role\', \'none\');\n      var nlink = document.createElement(\'a\');\n      nlink.href = \'/notes/\';\n      nlink.className = \'nav-link\';\n      nlink.setAttribute(\'role\', \'menuitem\');\n      var nicon = document.createElement(\'i\');\n      nicon.className = \'nav-icon fa fa-book-open\';\n      nicon.setAttribute(\'aria-hidden\', \'true\');\n      var nlabel = document.createElement(\'p\');\n      nlabel.textContent = \'我的云笔记\';\n      nlink.append(nicon, nlabel);\n      nli.appendChild(nlink);\n      var wli = webmailLink.closest(\'li\');\n      if (wli && wli.parentNode) wli.parentNode.insertBefore(nli, wli.nextSibling);\n    }\n    return true;\n  }\n\n  function safeSidebar(source) {\n    var sidebar = source.cloneNode(true);\n    sidebar.querySelectorAll(\'a[href]\').forEach(function(link){\n      var url=new URL(link.getAttribute(\'href\'),location.origin);\n      if(url.origin===location.origin && url.pathname.indexOf(\'/admin/antispam\')===0){link.href=\'/admin/antispam/\';link.removeAttribute(\'target\');link.removeAttribute(\'data-clicked\');}\n    });\n    sidebar.querySelectorAll(\'script, style, iframe, form\').forEach(function (node) { node.remove(); });\n    sidebar.querySelectorAll(\'*\').forEach(function (node) {\n      Array.from(node.attributes).forEach(function (attribute) {\n        if (/^on/i.test(attribute.name)) node.removeAttribute(attribute.name);\n      });\n    });\n    sidebar.querySelectorAll(\'a.active\').forEach(function (link) { link.classList.remove(\'active\'); link.removeAttribute(\'aria-current\'); });\n    return sidebar;\n  }\n\n  async function toolShell() {\n    if (document.getElementById(\'mail-control-side-nav\')) return;\n    var response = await (window.flowNavigationResponse || fetch(\'/admin/domain\', {cache: \'no-store\', credentials: \'same-origin\'}));\n    if (!response) response = await fetch(\'/admin/domain\', {cache: \'no-store\', credentials: \'same-origin\'});\n    if (!response.ok || new URL(response.url).pathname.indexOf(\'/admin/\') !== 0) throw Error(\'管理导航加载失败\');\n    var original = new DOMParser().parseFromString(await response.text(), \'text/html\');\n    var source = original.querySelector(\'.sidebar\');\n    if (!source) throw Error(\'管理导航加载失败\');\n    var sidebar = safeSidebar(source);\n    if (!installLinks(sidebar)) return;\n\n    var host = document.createElement(\'aside\');\n    host.id = \'mail-control-side-nav\';\n    host.setAttribute(\'aria-label\', \'Mailu 导航\');\n    var shadow = host.attachShadow({mode: \'open\'});\n    // Shadow styles keep the Mailu framework from changing the tool forms and dialogs.\n    original.querySelectorAll(\'head link[rel="stylesheet"]\').forEach(function (link) {\n      var url = new URL(link.getAttribute(\'href\'), location.origin);\n      if (url.pathname.indexOf(\'/admin/mail-control/ui/\') === 0) return;\n      if (url.origin !== location.origin) return;\n      var copy = document.createElement(\'link\');\n      copy.rel = \'stylesheet\';\n      copy.href = url.href;\n      copy.onload = function () {\n        // Chrome does not register @font-face rules contained only in a shadow tree.\n        var rules;\n        try { rules = Array.from(copy.sheet.cssRules); } catch (error) { return; }\n        rules.filter(function (rule) {\n          return rule.type === CSSRule.FONT_FACE_RULE;\n        }).forEach(function (rule) {\n          try {\n          var family = rule.style.getPropertyValue(\'font-family\').replace(/^"|"$/g, \'\');\n          var source = rule.style.getPropertyValue(\'src\').replace(/url\\(([\'"]?)(.*?)\\1\\)/g, function (match, quote, value) {\n            var fontUrl = new URL(value, url.href);\n            if (fontUrl.origin !== location.origin) throw Error(\'Font origin is not allowed\');\n            return \'url(\' + JSON.stringify(fontUrl.href) + \')\';\n          });\n          var font = new FontFace(family, source, {\n            style: rule.style.getPropertyValue(\'font-style\') || \'normal\',\n            weight: rule.style.getPropertyValue(\'font-weight\') || \'normal\',\n            display: \'swap\'\n          });\n          document.fonts.add(font);\n          font.load().catch(function () {});\n          } catch (error) {}\n        });\n      };\n      shadow.appendChild(copy);\n    });\n    var style = document.createElement(\'style\');\n    style.textContent = \':host{display:block;font:14px system-ui,sans-serif;color:#c2c7d0;background:#343a40;letter-spacing:0}.sidebar{height:calc(100% - 58px);padding:0 8px;overflow-y:auto!important}.brand{height:58px;display:flex;align-items:center;padding:0 20px;border-bottom:1px solid #4b545c;font-size:20px;color:#fff;text-decoration:none}.nav-sidebar{list-style:none;padding:0;margin:0}.nav-sidebar .nav-header{font-size:12px;padding:10px 12px 6px;color:#8db3d8!important}.nav-sidebar .nav-link{display:flex;align-items:center;gap:8px;margin-bottom:3px;padding:8px 12px;border-radius:4px;color:#c2c7d0;text-decoration:none;white-space:normal}.nav-sidebar .nav-link:hover,.nav-sidebar .nav-link:focus-visible{background:#ffffff1a;color:#fff}.nav-sidebar .nav-link.active{background:#007bff;color:#fff}.nav-sidebar .nav-icon{flex:none;width:22px;text-align:center}.nav-sidebar p{margin:0;line-height:20px;overflow-wrap:anywhere}.user-panel .info{min-width:0}.user-panel .info a{color:#c2c7d0;overflow-wrap:anywhere}.user-panel{border-bottom:1px solid #4b545c}.close-nav{display:none;position:absolute;right:8px;top:11px;width:36px;height:36px;border:0;background:transparent;color:white;cursor:pointer;font:26px system-ui}.close-nav:focus-visible{outline:2px solid #fff}@media(max-width:900px){.close-nav{display:block}}\';\n    shadow.appendChild(style);\n    var flowStyle = document.createElement("style");\n    flowStyle.dataset.flowSidebar = "true";\n    flowStyle.textContent = \'/* Shared native/Shadow DOM sidebar. Existing menu nodes and permissions stay intact. */\\n:host {\\n  --flow-text:#2d3544; --flow-muted:#68788e; --flow-line:#e6eaf0;\\n  --flow-blue:#3c68cb; --flow-blue-soft:#edf2fc; --flow-sidebar:#f9fafc;\\n  display:block; width:194px!important; color:var(--flow-text); background:var(--flow-sidebar)!important;\\n  font:14px/1.5 Inter,"Noto Sans SC","Microsoft YaHei",system-ui,sans-serif;\\n  letter-spacing:0; color-scheme:light;\\n}\\n.flow-sidebar-surface { --flow-text:#2d3544; --flow-muted:#68788e; --flow-line:#e6eaf0; --flow-blue:#3c68cb; --flow-blue-soft:#edf2fc; --flow-sidebar:#f9fafc; }\\n.flow-sidebar-surface, :host { box-shadow:none!important; border-right:1px solid var(--flow-line)!important; }\\n:host *, .flow-sidebar-surface * { box-sizing:border-box; letter-spacing:0; }\\n:host .brand, .flow-sidebar-surface .brand-link {\\n  display:flex!important; align-items:center; gap:10px; height:74px; min-height:74px;\\n  padding:0 20px!important; margin:0; color:var(--flow-text)!important; background:var(--flow-sidebar)!important;\\n  border-bottom:1px solid var(--flow-line)!important; font-size:22px!important; font-weight:650;\\n  line-height:1.2; text-decoration:none; white-space:normal;\\n}\\n.flow-sidebar-surface .brand-link .brand-image { float:none; max-height:25px; width:25px; height:25px; margin:0!important; opacity:1; border-radius:4px; box-shadow:none!important; }\\n.flow-sidebar-surface .brand-link .brand-text { margin:0!important; font-weight:650!important; font-size:22px; }\\n:host .brand i, .flow-sidebar-surface .brand-link>i { color:var(--flow-blue); font-size:22px; }\\n:host .sidebar, .flow-sidebar-surface .sidebar {\\n  display:flex!important; flex-direction:column; height:calc(100dvh - 74px)!important;\\n  min-height:0; padding:0 9px!important; overflow-x:hidden!important; overflow-y:auto!important;\\n  scrollbar-width:thin; scrollbar-color:#cad4e6 transparent;\\n}\\n:host .sidebar>nav, .flow-sidebar-surface .sidebar>nav { flex:1 0 auto; min-width:0; margin:0!important; padding:0; }\\n:host .nav-sidebar, .flow-sidebar-surface .nav-sidebar { width:100%!important; margin:0; padding:0; list-style:none; display:flex; flex-direction:column; }\\n:host .nav-sidebar>.nav-item, .flow-sidebar-surface .nav-sidebar>.nav-item { width:100%; margin:0; }\\n:host .nav-sidebar .nav-header, .flow-sidebar-surface .nav-sidebar .nav-header {\\n  padding:17px 10px 7px!important; margin:0; color:var(--flow-muted)!important; background:none!important;\\n  font-size:12px!important; font-weight:500; line-height:18px; text-transform:none!important;\\n}\\n:host .nav-sidebar .nav-link, .flow-sidebar-surface .nav-sidebar .nav-link {\\n  position:relative; display:flex!important; align-items:center; gap:10px; min-height:36px;\\n  width:100%!important; padding:7px 10px!important; margin:0 0 2px!important; border:0!important;\\n  border-radius:4px!important; background:transparent; color:var(--flow-muted)!important;\\n  font-size:14px!important; font-weight:400; line-height:22px; text-decoration:none;\\n  white-space:normal; box-shadow:none!important;\\n}\\n:host .nav-sidebar .nav-link:hover, :host .nav-sidebar .nav-link:focus-visible,\\n.flow-sidebar-surface .nav-sidebar .nav-link:hover, .flow-sidebar-surface .nav-sidebar .nav-link:focus-visible { background:#eef1f7!important; color:var(--flow-text)!important; }\\n:host .nav-sidebar .nav-link.active, .flow-sidebar-surface .nav-sidebar .nav-link.active {\\n  background:var(--flow-blue-soft)!important; color:var(--flow-blue)!important; font-weight:600;\\n}\\n:host .nav-sidebar .nav-link.active:before, .flow-sidebar-surface .nav-sidebar .nav-link.active:before {\\n  content:""; position:absolute; left:0; top:8px; bottom:8px; width:2px; border-radius:2px; background:var(--flow-blue);\\n}\\n:host .nav-sidebar .nav-icon, .flow-sidebar-surface .nav-sidebar .nav-icon {\\n  flex:none; width:18px!important; min-width:18px; margin:0!important; text-align:center; font-size:16px!important;\\n}\\n:host .nav-sidebar p, .flow-sidebar-surface .nav-sidebar p { display:block!important; width:auto!important; min-width:0; margin:0!important; line-height:22px; overflow-wrap:anywhere; }\\n:host .nav-sidebar p .text-xs, .flow-sidebar-surface .nav-sidebar p .text-xs { font-size:10px!important; margin-left:3px; }\\n:host .user-panel, .flow-sidebar-surface .user-panel {\\n  display:flex!important; align-items:center; gap:9px; flex:none; min-height:58px;\\n  padding:12px 3px!important; margin:0 3px 2px!important; border-bottom:1px solid var(--flow-line)!important;\\n  white-space:normal; overflow:visible;\\n}\\n:host .user-panel .image, .flow-sidebar-surface .user-panel .image { padding:0; flex:none; }\\n:host .user-panel .image>div, .flow-sidebar-surface .user-panel .image>div {\\n  display:grid; place-items:center; width:28px; height:28px; border-radius:6px; background:#eaf0fb!important; box-shadow:none!important;\\n}\\n:host .user-panel .image i, .flow-sidebar-surface .user-panel .image i { font-size:14px!important; color:var(--flow-blue)!important; }\\n:host .user-panel .info, .flow-sidebar-surface .user-panel .info { min-width:0; padding:0; flex:1; }\\n:host .user-panel .info a, .flow-sidebar-surface .user-panel .info a {\\n  color:var(--flow-text)!important; font-size:12px; line-height:18px; text-decoration:none; overflow-wrap:anywhere;\\n}\\n:host .close-nav { display:none; position:absolute; top:20px; right:8px; width:32px; height:32px; padding:0; border:0; border-radius:4px; background:transparent; color:var(--flow-muted)!important; font:25px/1 system-ui; cursor:pointer; }\\n:host .close-nav:hover { background:#eef1f7; color:var(--flow-text)!important; }\\n:host a:focus-visible, :host button:focus-visible,\\n.flow-sidebar-surface a:focus-visible, .flow-sidebar-surface button:focus-visible { outline:2px solid var(--flow-blue)!important; outline-offset:2px; }\\n@media(max-width:900px) {\\n  :host { width:236px!important; }\\n  :host .close-nav { display:block; }\\n  :host .brand { padding-right:45px!important; }\\n}\\n\';\n    shadow.appendChild(flowStyle);\n    var brand = document.createElement(\'a\');\n    brand.className = \'brand\';\n    brand.href = \'/admin/domain\';\n    brand.textContent = \'Mailu\';\n    var close = document.createElement(\'button\');\n    close.type = \'button\';\n    close.className = \'close-nav\';\n    close.textContent = \'\\u00d7\';\n    close.title = \'关闭导航\';\n    close.setAttribute(\'aria-label\', \'关闭导航\');\n    shadow.append(brand, close, sidebar);\n\n    var layout = document.createElement(\'style\');\n    layout.id = \'mail-control-shell-style\';\n    layout.textContent = \'body.mail-control-shell{margin-left:194px;min-width:0}#mail-control-side-nav{position:fixed;inset:0 auto 0 0;width:194px;height:100dvh;z-index:1000}body.mail-control-shell>header{background:#fff;color:#17212b;border-bottom:1px solid #d9e1e8}body.mail-control-shell>header a{color:#1677a8}body.mail-control-shell>main{min-width:0}#mail-control-nav-toggle{display:none}#mail-control-nav-backdrop{display:none}@media(max-width:900px){body.mail-control-shell{margin-left:0;padding-top:44px}#mail-control-side-nav{transform:translateX(-100%);transition:transform .15s ease}body.mail-control-nav-open #mail-control-side-nav{transform:translateX(0)}#mail-control-nav-toggle{display:flex;align-items:center;gap:10px;position:fixed;top:0;left:0;right:0;height:44px;z-index:900;width:100%;border:0;border-bottom:1px solid #d9e1e8;border-radius:0;background:#fff;color:#17212b;padding:0 14px;font:14px system-ui;cursor:pointer}#mail-control-nav-toggle .menu-symbol{font-size:22px;line-height:1}body.mail-control-nav-open #mail-control-nav-backdrop{display:block;position:fixed;inset:0;z-index:999;background:#0006;border:0;width:100%;height:100%;border-radius:0}}@media(prefers-reduced-motion:reduce){#mail-control-side-nav{transition:none}}\';\n    var toggle = document.createElement(\'button\');\n    toggle.id = \'mail-control-nav-toggle\';\n    toggle.type = \'button\';\n    toggle.title = \'打开导航\';\n    toggle.setAttribute(\'aria-label\', \'打开导航\');\n    toggle.setAttribute(\'aria-controls\', host.id);\n    toggle.setAttribute(\'aria-expanded\', \'false\');\n    toggle.innerHTML = \'<span class="menu-symbol" aria-hidden="true">&#9776;</span><span>Mailu</span>\';\n    var backdrop = document.createElement(\'button\');\n    backdrop.id = \'mail-control-nav-backdrop\';\n    backdrop.type = \'button\';\n    backdrop.setAttribute(\'aria-label\', \'关闭导航\');\n    var inertContent = [];\n    function opened(value) {\n      document.body.classList.toggle(\'mail-control-nav-open\', value);\n      toggle.setAttribute(\'aria-expanded\', String(value));\n      if (value) inertContent = Array.from(document.body.children).filter(function (node) {\n        if (node === host || node === backdrop || node === toggle || node.tagName === \'SCRIPT\') return;\n        return !node.inert;\n      });\n      inertContent.forEach(function (node) { node.inert = value; });\n      if (!value) inertContent = [];\n      if (value) close.focus();\n      else toggle.focus();\n    }\n    toggle.onclick = function () { opened(true); };\n    close.onclick = backdrop.onclick = function () { opened(false); };\n    document.addEventListener(\'keydown\', function (event) { if (event.key === \'Escape\' && document.body.classList.contains(\'mail-control-nav-open\')) opened(false); });\n    document.head.appendChild(layout);\n    document.body.classList.add(\'mail-control-shell\');\n    document.body.prepend(host, toggle, backdrop);\n  }\n\n  function init() {\n    if (window.self !== window.top || new URLSearchParams(location.search).get(\'embedded\') === \'1\') return;\n    var sidebar = document.querySelector(\'.main-sidebar .sidebar\');\n    if (sidebar) { installLinks(sidebar); return; }\n    if (location.pathname.indexOf(rootPath) !== 0 && location.pathname.indexOf(\'/admin/antispam/\') !== 0) return;\n    toolShell().catch(function (error) { console.warn(error.message); });\n  }\n  if (document.querySelector(\'.main-sidebar .sidebar\') || document.querySelector(\'body > main\') || document.getElementById(\'mainUI\')) init();\n  else if (document.readyState === \'loading\') document.addEventListener(\'DOMContentLoaded\', init);\n  else init();\n})();\n'}
FLOW_NAVIGATION_VERSION = '20261205full'
FLOW_UI_ASSETS['flow-tools.css'] += "\n/* Deliverability page overrides (ensure specificity over flow-tools generic label rules) */\nbody.flow-tools.flow-deliverability .switches label {\n  display: flex !important; align-items: flex-start !important; gap: 8px !important;\n  margin: 0 !important; font-size: 13px !important; color: var(--ink) !important; cursor: pointer;\n}\nbody.flow-tools.flow-deliverability .switches label input[type=\"checkbox\"] { margin-top: 2px !important; flex: none; }\nbody.flow-tools.flow-deliverability .switches label small { display: block; color: var(--muted); font-size: 11px; margin-top: 2px; line-height: 1.5; }\nbody.flow-tools.flow-deliverability .field-grid > div { display: flex; flex-direction: column; min-width: 0; }\nbody.flow-tools.flow-deliverability .field-grid label { display: block !important; margin: 0 0 6px !important; }\nbody.flow-tools.flow-deliverability .field-grid input,\nbody.flow-tools.flow-deliverability .field-grid select,\nbody.flow-tools.flow-deliverability .field-grid textarea { width: 100% !important; }\nbody.flow-tools.flow-deliverability td small { display: block; margin-top: 4px; }\n\n/* OTP & Verification Link Quick Copy Bar */\n.flow-insight-bar {\n  display: flex; align-items: center; gap: 10px; flex-wrap: wrap;\n  margin: 12px 0 0; padding: 9px 12px;\n  border: 1px solid #cfe0fb; border-radius: 6px;\n  background: linear-gradient(90deg, #f2f7ff 0%, #f8faff 100%);\n}\n.flow-insight-bar.hidden { display: none !important; }\n.flow-insight-group { display: inline-flex; align-items: center; gap: 6px; flex-wrap: wrap; }\n.flow-insight-tag {\n  font-size: 11px; font-weight: 600; padding: 2px 7px;\n  border-radius: 4px; background: #3c68cb; color: #fff;\n}\nbody.flow-tools .flow-otp-btn, .flow-otp-btn {\n  display: inline-flex; align-items: center; gap: 7px;\n  min-height: 28px !important; padding: 3px 10px !important;\n  border: 1px solid #b8cef6 !important; border-radius: 5px !important;\n  background: #fff !important; color: #1e3a8a !important; cursor: pointer;\n}\nbody.flow-tools .flow-otp-btn code, .flow-otp-btn code {\n  font: 700 14px/1.2 ui-monospace, Consolas, monospace; letter-spacing: .6px; color: inherit;\n}\nbody.flow-tools .flow-otp-btn span, .flow-otp-btn span { font-size: 11px; color: #3c68cb; font-weight: 600; }\n.flow-link-btn {\n  display: inline-flex; align-items: center; min-height: 28px; padding: 3px 10px;\n  border-radius: 5px; background: #edf2fc; color: #315bb7 !important;\n  font-size: 12px; font-weight: 600; text-decoration: none !important;\n}\n.flow-link-btn:hover { background: #dfe9fb; }\nbody.flow-tools .flow-copy-mini, .flow-copy-mini {\n  min-height: 26px !important; padding: 2px 8px !important;\n  font-size: 11px !important; border-radius: 4px !important;\n  background: transparent !important; border: 1px solid #cbd8ef !important; color: #52637a !important;\n}\n\n/* Obsidian Dark Mode for Mail Control Workbench */\nhtml[data-theme=\"dark\"], html[data-theme=\"dark\"] body.flow-tools {\n  --ink: #e5edf8;\n  --muted: #8b9bb4;\n  --line: #1f2a3d;\n  --accent: #5b8af5;\n  --accent-dark: #4777e6;\n  --accent-soft: rgba(91, 138, 245, 0.16);\n  --green: #5b8af5;\n  --green-dark: #4777e6;\n  --green-soft: rgba(91, 138, 245, 0.16);\n  --danger: #f06a73;\n  --bg: #0b0f17;\n  --card: #111827;\n  --ok: #34d399;\n  color-scheme: dark;\n  background: var(--bg) !important;\n  color: var(--ink) !important;\n}\nhtml[data-theme=\"dark\"] body.flow-tools > header,\nhtml[data-theme=\"dark\"] body.flow-tools > .tabs {\n  background: #0f1522 !important;\n  border-bottom-color: var(--line) !important;\n  color: var(--ink) !important;\n}\nhtml[data-theme=\"dark\"] body.flow-tools .panel,\nhtml[data-theme=\"dark\"] body.flow-tools .stat,\nhtml[data-theme=\"dark\"] body.flow-tools .filters,\nhtml[data-theme=\"dark\"] body.flow-tools .table-wrap,\nhtml[data-theme=\"dark\"] body.flow-tools .flow-reader-placeholder,\nhtml[data-theme=\"dark\"] body.flow-tools .preview-box,\nhtml[data-theme=\"dark\"] body.flow-tools .list,\nhtml[data-theme=\"dark\"] body.flow-tools .result,\nhtml[data-theme=\"dark\"] body.flow-tools dialog,\nhtml[data-theme=\"dark\"] body.flow-tools .modal-dialog,\nhtml[data-theme=\"dark\"] body.flow-tools .modal-box,\nhtml[data-theme=\"dark\"] body.flow-tools .modal-card,\nhtml[data-theme=\"dark\"] body.flow-tools .storage-card {\n  background: #111827 !important;\n  border-color: var(--line) !important;\n  color: var(--ink) !important;\n}\nhtml[data-theme=\"dark\"] body.flow-tools input:not([type=checkbox]):not([type=radio]):not([type=hidden]):not([type=range]),\nhtml[data-theme=\"dark\"] body.flow-tools select,\nhtml[data-theme=\"dark\"] body.flow-tools textarea,\nhtml[data-theme=\"dark\"] body.flow-tools .editor {\n  background: #0d1320 !important;\n  border-color: #27354d !important;\n  color: var(--ink) !important;\n}\nhtml[data-theme=\"dark\"] body.flow-tools label,\nhtml[data-theme=\"dark\"] body.flow-tools label.field,\nhtml[data-theme=\"dark\"] body.flow-tools .flow-reader-placeholder strong {\n  color: #b4c2d8 !important;\n}\nhtml[data-theme=\"dark\"] body.flow-tools th,\nhtml[data-theme=\"dark\"] body.flow-tools.flow-global .flow-global-list thead tr,\nhtml[data-theme=\"dark\"] body.flow-tools .editor-toolbar,\nhtml[data-theme=\"dark\"] body.flow-tools.flow-marketing-task .panel > .toolbar,\nhtml[data-theme=\"dark\"] body.flow-tools .summary,\nhtml[data-theme=\"dark\"] body.flow-tools .code,\nhtml[data-theme=\"dark\"] body.flow-tools .command,\nhtml[data-theme=\"dark\"] body.flow-tools .message-text,\nhtml[data-theme=\"dark\"] body.flow-tools #text-view,\nhtml[data-theme=\"dark\"] body.flow-tools.flow-compose #sender,\nhtml[data-theme=\"dark\"] body.flow-tools .storage-help {\n  background: #151e2f !important;\n  border-color: var(--line) !important;\n  color: var(--ink) !important;\n}\nhtml[data-theme=\"dark\"] body.flow-tools th { color: #94a3b8 !important; }\nhtml[data-theme=\"dark\"] body.flow-tools td,\nhtml[data-theme=\"dark\"] body.flow-tools .modal-head { border-color: var(--line) !important; }\nhtml[data-theme=\"dark\"] body.flow-tools.flow-global .flow-global-list tbody tr {\n  background: #111827 !important;\n  border-bottom-color: var(--line) !important;\n}\nhtml[data-theme=\"dark\"] body.flow-tools.flow-global .flow-global-list tr.unread {\n  background: #141e33 !important;\n}\nhtml[data-theme=\"dark\"] body.flow-tools.flow-global .flow-global-list tr.flow-current-message {\n  background: rgba(91, 138, 245, 0.18) !important;\n  box-shadow: inset 3px 0 #5b8af5 !important;\n}\nhtml[data-theme=\"dark\"] body.flow-tools tbody tr:hover,\nhtml[data-theme=\"dark\"] body.flow-tools tbody tr:hover > td {\n  background: #182338 !important;\n}\nhtml[data-theme=\"dark\"] body.flow-tools button.secondary,\nhtml[data-theme=\"dark\"] body.flow-tools .pager button,\nhtml[data-theme=\"dark\"] body.flow-tools button.close,\nhtml[data-theme=\"dark\"] body.flow-tools button.modal-close,\nhtml[data-theme=\"dark\"] body.flow-tools .modal-head > button,\nhtml[data-theme=\"dark\"] body.flow-tools .filters button:not(.primary),\nhtml[data-theme=\"dark\"] body.flow-tools .modal-tabs button:not(.active),\nhtml[data-theme=\"dark\"] body.flow-tools .tabs button:not(.active),\nhtml[data-theme=\"dark\"] body.flow-tools .editor-toolbar button {\n  background: #182235 !important;\n  border-color: #293852 !important;\n  color: #cbd5e1 !important;\n}\nhtml[data-theme=\"dark\"] body.flow-tools button.danger {\n  background: rgba(240, 106, 115, 0.12) !important;\n  border-color: rgba(240, 106, 115, 0.35) !important;\n  color: #f87171 !important;\n}\nhtml[data-theme=\"dark\"] body.flow-tools td .actions button.danger {\n  background: transparent !important;\n  border: 0 !important;\n}\nhtml[data-theme=\"dark\"] body.flow-tools .tag.gray,\nhtml[data-theme=\"dark\"] body.flow-tools .pill.gray {\n  background: #1e293b !important;\n  color: #94a3b8 !important;\n}\nhtml[data-theme=\"dark\"] body.flow-tools .secret {\n  background: #2b220f !important;\n  border-color: #6b531c !important;\n  color: #fde68a !important;\n}\nhtml[data-theme=\"dark\"] body.flow-tools .progress { background: #1e293b !important; }\nhtml[data-theme=\"dark\"] .flow-insight-bar {\n  background: linear-gradient(90deg, #15223a 0%, #131c2e 100%);\n  border-color: #29416d;\n}\nhtml[data-theme=\"dark\"] body.flow-tools .flow-otp-btn,\nhtml[data-theme=\"dark\"] .flow-otp-btn {\n  background: #0d1526 !important;\n  border-color: #365691 !important;\n  color: #93c5fd !important;\n}\nhtml[data-theme=\"dark\"] .flow-link-btn {\n  background: rgba(91, 138, 245, 0.18);\n  color: #93c5fd !important;\n}\nhtml[data-theme=\"dark\"] body.flow-tools .flow-copy-mini,\nhtml[data-theme=\"dark\"] .flow-copy-mini {\n  border-color: #2e4266 !important;\n  color: #94a3b8 !important;\n}\n"
FLOW_UI_ASSETS['flow-shell.css'] += "\n.flow-server-sidebar .fa-shield-alt:before{content:\"\\f3ed\"}\n.flow-server-sidebar .fa-moon:before{content:\"\\f186\"}\n.flow-server-sidebar .fa-sun:before{content:\"\\f185\"}\n.flow-theme-switch,body.flow-tools #mail-control-side-nav .flow-theme-switch{flex:none;width:28px;height:28px;min-height:28px;padding:0;border:1px solid #dce3ee;border-radius:6px;background:#fff;color:#5c6b82;display:grid;place-items:center;cursor:pointer}\n.flow-theme-switch:hover,body.flow-tools #mail-control-side-nav .flow-theme-switch:hover{color:#3c68cb;border-color:#b9cbed;background:#f3f7fe}\nhtml[data-theme=\"dark\"] :is(body.flow-tools,body[data-flow-surface=\"rspamd\"]) #mail-control-side-nav.flow-server-sidebar{background:#0d1320;color:#e5edf8;border-right-color:#1f2a3d}\nhtml[data-theme=\"dark\"] :is(body.flow-tools,body[data-flow-surface=\"rspamd\"]) .flow-server-sidebar .brand-link{color:#f1f5f9;border-bottom-color:#1f2a3d}\nhtml[data-theme=\"dark\"] :is(body.flow-tools,body[data-flow-surface=\"rspamd\"]) .flow-server-sidebar .user-panel{border-bottom-color:#1f2a3d}\nhtml[data-theme=\"dark\"] .flow-server-sidebar .user-panel .image>div{background:rgba(91,138,245,.16)}\nhtml[data-theme=\"dark\"] .flow-server-sidebar .user-panel .image i{color:#6d98fa}\nhtml[data-theme=\"dark\"] .flow-server-sidebar .user-panel .info a{color:#e5edf8}\nhtml[data-theme=\"dark\"] .flow-server-sidebar .nav-sidebar .nav-header{color:#7c8da6}\nhtml[data-theme=\"dark\"] .flow-server-sidebar .nav-sidebar .nav-link{color:#94a3b8}\nhtml[data-theme=\"dark\"] .flow-server-sidebar .nav-sidebar .nav-link:hover,html[data-theme=\"dark\"] .flow-server-sidebar .nav-sidebar .nav-link:focus-visible{background:#162033;color:#f1f5f9}\nhtml[data-theme=\"dark\"] .flow-server-sidebar .nav-sidebar .nav-link.active{background:rgba(91,138,245,.16);color:#7aa2f7}\nhtml[data-theme=\"dark\"] .flow-server-sidebar .nav-sidebar .nav-link.active:before{background:#5b8af5}\nhtml[data-theme=\"dark\"] .flow-theme-switch,html[data-theme=\"dark\"] body.flow-tools #mail-control-side-nav .flow-theme-switch{background:#151f32;border-color:#26354f;color:#cbd5e1}\nhtml[data-theme=\"dark\"] .flow-theme-switch:hover,html[data-theme=\"dark\"] body.flow-tools #mail-control-side-nav .flow-theme-switch:hover{background:#1d2b44;color:#fff}\nhtml[data-theme=\"dark\"] :is(body.flow-tools,body[data-flow-surface=\"rspamd\"]) #mail-control-nav-toggle{background:#0f1522;color:#cbd5e1;border-bottom-color:#1f2a3d}\n"
FLOW_UI_ASSETS['flow-help.css'] += "\nhtml[data-theme=\"dark\"] .flow-help-card {\n  background: #121b2c;\n  border-color: #22324d;\n  border-left-color: #5b8af5;\n  color: #e2e8f0;\n}\nhtml[data-theme=\"dark\"] .flow-help-title,\nhtml[data-theme=\"dark\"] .flow-help-example strong { color: #7aa2f7; }\nhtml[data-theme=\"dark\"] .flow-help-text,\nhtml[data-theme=\"dark\"] .flow-help-example { color: #94a3b8; }\n"
FLOW_UI_ASSETS['flow-sidebar.css'] += "\n.flow-theme-switch {\n  flex:none; width:28px; height:28px; min-height:28px; padding:0;\n  border:1px solid var(--flow-line); border-radius:6px; background:#fff;\n  color:var(--flow-muted); display:grid; place-items:center; cursor:pointer;\n}\n.flow-theme-switch:hover { color:var(--flow-blue); background:var(--flow-blue-soft); }\nhtml[data-theme=\"dark\"] .flow-sidebar-surface,\n:host([data-theme=\"dark\"]) {\n  --flow-text:#e5edf8; --flow-muted:#94a3b8; --flow-line:#1f2a3d;\n  --flow-blue:#6d98fa; --flow-blue-soft:rgba(91,138,245,.16); --flow-sidebar:#0d1320;\n  color-scheme:dark;\n}\nhtml[data-theme=\"dark\"] .flow-sidebar-surface .nav-sidebar .nav-link:hover,\n:host([data-theme=\"dark\"]) .nav-sidebar .nav-link:hover { background:#162033!important; }\nhtml[data-theme=\"dark\"] .flow-sidebar-surface .user-panel .image>div,\n:host([data-theme=\"dark\"]) .user-panel .image>div { background:rgba(91,138,245,.16)!important; }\nhtml[data-theme=\"dark\"] .flow-sidebar-surface .flow-theme-switch,\n:host([data-theme=\"dark\"]) .flow-theme-switch { background:#151f32; border-color:#26354f; color:#cbd5e1; }\n"
FLOW_UI_ASSETS['flow-admin.css'] += "\nhtml[data-theme=\"dark\"] body.mailu-flow-admin {\n  --flow-text:#e5edf8; --flow-muted:#8b9bb4; --flow-line:#1f2a3d;\n  --flow-blue:#5b8af5; --flow-blue-soft:rgba(91,138,245,.16); --flow-sidebar:#0d1320;\n  --flow-danger:#f06a73; --flow-soft:#151e2f;\n  background:#0b0f17; color:var(--flow-text); color-scheme:dark;\n}\nhtml[data-theme=\"dark\"] .mailu-flow-admin .wrapper,\nhtml[data-theme=\"dark\"] .mailu-flow-admin .content-wrapper { background:#0b0f17!important; }\nhtml[data-theme=\"dark\"] .mailu-flow-admin .main-header,\nhtml[data-theme=\"dark\"] .mailu-flow-admin .main-footer { background:#0f1522!important; border-color:var(--flow-line)!important; }\nhtml[data-theme=\"dark\"] .mailu-flow-admin .card,\nhtml[data-theme=\"dark\"] .mailu-flow-admin .box,\nhtml[data-theme=\"dark\"] .mailu-flow-admin .card-header,\nhtml[data-theme=\"dark\"] .mailu-flow-admin .box-header,\nhtml[data-theme=\"dark\"] .mailu-flow-admin .modal-content { background:#111827!important; border-color:var(--flow-line)!important; color:var(--flow-text)!important; }\nhtml[data-theme=\"dark\"] .mailu-flow-admin .form-control,\nhtml[data-theme=\"dark\"] .mailu-flow-admin .custom-select { background:#0d1320!important; border-color:#27354d!important; color:var(--flow-text)!important; }\nhtml[data-theme=\"dark\"] .mailu-flow-admin .btn-default,\nhtml[data-theme=\"dark\"] .mailu-flow-admin .btn-secondary { background:#182235!important; border-color:#293852!important; color:#cbd5e1!important; }\nhtml[data-theme=\"dark\"] .mailu-flow-admin .table tbody tr:hover { background:#182338!important; }\nhtml[data-theme=\"dark\"] .mailu-flow-admin .dropdown-menu { background:#111827!important; border-color:#1f2a3d!important; }\nhtml[data-theme=\"dark\"] .mailu-flow-admin .dropdown-item { color:#cbd5e1!important; }\nhtml[data-theme=\"dark\"] .mailu-flow-admin .dropdown-item:hover { background:#1e293b!important; color:#fff!important; }\nhtml[data-theme=\"dark\"] .mailu-flow-admin #flow-dns-live-bar { background:#121b2c!important; border-color:#233452!important; color:#cbd5e1!important; }\nhtml[data-theme=\"dark\"] .mailu-flow-admin .flow-live-dns-note { color:#94a3b8!important; }\nhtml[data-theme=\"dark\"] .mailu-flow-admin pre.pre-config { background:#0d1320!important; border-color:#24324a!important; color:#cbd5e1!important; }\n"
FLOW_UI_ASSETS['flow-surfaces.css'] += "\nhtml[data-theme=\"dark\"] body[data-flow-surface=\"rspamd\"] { background:#0b0f17!important; color:#e5edf8!important; color-scheme:dark; }\nhtml[data-theme=\"dark\"] body[data-flow-surface=\"rspamd\"] #navBar { background:#0f1522!important; border-bottom-color:#1f2a3d!important; }\nhtml[data-theme=\"dark\"] body[data-flow-surface=\"rspamd\"] .card,\nhtml[data-theme=\"dark\"] body[data-flow-surface=\"rspamd\"] .modal-content { background:#111827!important; border-color:#1f2a3d!important; color:#e5edf8!important; }\nhtml[data-theme=\"dark\"] body[data-flow-surface=\"rspamd\"] .card-header,\nhtml[data-theme=\"dark\"] body[data-flow-surface=\"rspamd\"] .table thead th { background:#151e2f!important; border-color:#1f2a3d!important; color:#94a3b8!important; }\nhtml[data-theme=\"dark\"] body[data-flow-surface=\"rspamd\"] .table :is(td,th) { border-color:#1f2a3d!important; color:#e5edf8!important; }\n"
FLOW_UI_ASSETS['flow-sso.css'] = "/* Modern Centered SSO Login & Password Change UI (Light + Obsidian Dark) */\n/* NOTE: Never scope to .hold-transition because AdminLTE JS removes it on load! */\n:root {\n  --sso-bg: #f1f5f9;\n  --sso-card: #ffffff;\n  --sso-line: #e2e8f0;\n  --sso-ink: #0f172a;\n  --sso-muted: #64748b;\n  --sso-primary: #3b66d4;\n  --sso-primary-hover: #2d55bd;\n  --sso-input-bg: #f8fafc;\n  --sso-input-focus: #ffffff;\n  --sso-input-line: #cbd5e1;\n  --sso-sec-bg: #ffffff;\n  --sso-sec-hover: #f8fafc;\n  --sso-shadow: 0 24px 60px -15px rgba(15, 23, 42, 0.14), 0 4px 16px rgba(15, 23, 42, 0.05);\n  color-scheme: light;\n}\nhtml[data-theme=\"dark\"] {\n  --sso-bg: #070b14;\n  --sso-card: #111827;\n  --sso-line: #1f2a3d;\n  --sso-ink: #f1f5f9;\n  --sso-muted: #94a3b8;\n  --sso-primary: #5b8af5;\n  --sso-primary-hover: #4676e8;\n  --sso-input-bg: #0b111e;\n  --sso-input-focus: #0d1526;\n  --sso-input-line: #28364f;\n  --sso-sec-bg: #162033;\n  --sso-sec-hover: #1e2c46;\n  --sso-shadow: 0 28px 70px -12px rgba(0, 0, 0, 0.65), 0 0 0 1px rgba(255, 255, 255, 0.04);\n  color-scheme: dark;\n}\nhtml, body {\n  min-height: 100dvh !important;\n  height: auto !important;\n  margin: 0 !important;\n  padding: 0 !important;\n  background-color: var(--sso-bg) !important;\n  background-image:\n    radial-gradient(880px 440px at 50% -8%, rgba(59, 102, 212, 0.16), transparent 68%),\n    radial-gradient(640px 380px at 92% 100%, rgba(14, 165, 233, 0.10), transparent 68%),\n    radial-gradient(rgba(100, 116, 139, 0.14) 1px, transparent 1px) !important;\n  background-size: 100% 100%, 100% 100%, 24px 24px !important;\n  color: var(--sso-ink) !important;\n  font-family: Inter, -apple-system, BlinkMacSystemFont, \"Segoe UI\", \"PingFang SC\", \"Microsoft YaHei\", sans-serif !important;\n  font-size: 14px !important;\n  line-height: 1.55 !important;\n  -webkit-font-smoothing: antialiased;\n}\naside.main-sidebar,\nfooter.main-footer,\nsection.content-header,\n#sidebar-overlay,\nbody > .wrapper > nav.main-header .navbar-nav:not(.ml-auto),\nbody > .wrapper > nav.main-header [data-widget=\"pushmenu\"] {\n  display: none !important;\n}\nbody > .wrapper {\n  min-height: 100dvh !important;\n  display: flex !important;\n  flex-direction: column !important;\n  background: transparent !important;\n  overflow: visible !important;\n}\nbody > .wrapper > nav.main-header {\n  position: fixed !important;\n  top: 0 !important;\n  left: 0 !important;\n  right: 0 !important;\n  margin-left: 0 !important;\n  background: transparent !important;\n  border: 0 !important;\n  box-shadow: none !important;\n  padding: 14px 22px !important;\n  z-index: 30 !important;\n  pointer-events: none;\n}\nbody > .wrapper > nav.main-header .navbar-nav.ml-auto {\n  pointer-events: auto;\n}\nbody > .wrapper > nav.main-header .nav-link {\n  display: inline-flex !important;\n  align-items: center !important;\n  gap: 6px !important;\n  height: 36px !important;\n  padding: 0 12px !important;\n  border-radius: 999px !important;\n  background: var(--sso-card) !important;\n  border: 1px solid var(--sso-line) !important;\n  color: var(--sso-muted) !important;\n  box-shadow: 0 2px 10px rgba(15, 23, 42, 0.06) !important;\n}\nbody > .wrapper > nav.main-header .nav-link:hover {\n  color: var(--sso-ink) !important;\n}\nbody > .wrapper > nav.main-header .navbar-badge {\n  position: static !important;\n  margin: 0 !important;\n  padding: 2px 7px !important;\n  border-radius: 999px !important;\n  font-size: 11px !important;\n  font-weight: 600 !important;\n  background: rgba(59, 102, 212, 0.12) !important;\n  color: var(--sso-primary) !important;\n}\nhtml[data-theme=\"dark\"] .dropdown-menu {\n  background: #111827 !important;\n  border: 1px solid #1f2a3d !important;\n  box-shadow: 0 16px 40px rgba(0, 0, 0, 0.5) !important;\n}\nhtml[data-theme=\"dark\"] .dropdown-item {\n  color: #cbd5e1 !important;\n}\nhtml[data-theme=\"dark\"] .dropdown-item:hover {\n  background: #1e293b !important;\n  color: #ffffff !important;\n}\nbody > .wrapper > .content-wrapper {\n  margin-left: 0 !important;\n  margin-top: 0 !important;\n  flex: 1 0 auto !important;\n  min-height: 100dvh !important;\n  background: transparent !important;\n  display: flex !important;\n  align-items: center !important;\n  justify-content: center !important;\n  padding: 64px 18px 40px !important;\n}\nbody > .wrapper > .content-wrapper > .content {\n  width: 100% !important;\n  max-width: 436px !important;\n  padding: 0 !important;\n  margin: 0 auto !important;\n}\nbody > .wrapper > .content-wrapper > .content > .row,\nbody > .wrapper > .content-wrapper > .content > .row > [class*=\"col\"] {\n  margin: 0 !important;\n  padding: 0 !important;\n  max-width: 100% !important;\n  flex: 0 0 100% !important;\n}\nbody > .wrapper > .content-wrapper .card {\n  background: var(--sso-card) !important;\n  border: 1px solid var(--sso-line) !important;\n  border-top: 1px solid var(--sso-line) !important;\n  border-radius: 16px !important;\n  box-shadow: var(--sso-shadow) !important;\n  margin: 0 !important;\n  overflow: hidden !important;\n}\nbody > .wrapper > .content-wrapper .card-header {\n  background: transparent !important;\n  border-bottom: 0 !important;\n  padding: 30px 30px 6px !important;\n}\nbody > .wrapper > .content-wrapper .card-body {\n  padding: 16px 30px 28px !important;\n  background: transparent !important;\n}\n.flow-sso-brand {\n  display: flex;\n  flex-direction: column;\n  gap: 8px;\n}\n.flow-sso-top {\n  display: flex;\n  align-items: center;\n  justify-content: space-between;\n  gap: 12px;\n}\n.flow-sso-logo-wrap {\n  display: inline-flex;\n  align-items: center;\n  gap: 10px;\n}\n.flow-sso-logo-box {\n  width: 38px;\n  height: 38px;\n  border-radius: 10px;\n  background: linear-gradient(135deg, #3b66d4 0%, #2563eb 100%);\n  display: grid;\n  place-items: center;\n  box-shadow: 0 6px 16px rgba(59, 102, 212, 0.28);\n}\n.flow-sso-logo-box svg {\n  width: 21px;\n  height: 21px;\n  color: #ffffff;\n}\n.flow-sso-host {\n  display: inline-flex;\n  align-items: center;\n  gap: 6px;\n  font-size: 12px;\n  font-weight: 600;\n  padding: 4px 10px;\n  border-radius: 999px;\n  background: rgba(59, 102, 212, 0.10);\n  color: var(--sso-primary);\n}\n.flow-sso-dot {\n  width: 7px;\n  height: 7px;\n  border-radius: 50%;\n  background: #10b981;\n  box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.18);\n}\n.flow-sso-theme-btn {\n  display: inline-flex;\n  align-items: center;\n  justify-content: center;\n  width: 36px;\n  height: 36px;\n  border-radius: 10px;\n  border: 1px solid var(--sso-line);\n  background: var(--sso-sec-bg);\n  color: var(--sso-muted);\n  cursor: pointer;\n  transition: all .15s ease;\n}\n.flow-sso-theme-btn:hover {\n  color: var(--sso-ink);\n  background: var(--sso-sec-hover);\n  border-color: var(--sso-input-line);\n}\n.flow-sso-title {\n  margin: 10px 0 0;\n  font-size: 22px;\n  font-weight: 700;\n  letter-spacing: -0.4px;\n  color: var(--sso-ink);\n}\n.flow-sso-sub {\n  margin: 0;\n  font-size: 13px;\n  color: var(--sso-muted);\n}\nbody .card-body .form-group {\n  margin-bottom: 16px !important;\n}\nbody .card-body .form-group .row,\nbody .card-body .form-group .row > [class*=\"col\"] {\n  margin: 0 !important;\n  padding: 0 !important;\n}\nbody .card-body label {\n  display: block !important;\n  font-size: 13px !important;\n  font-weight: 600 !important;\n  color: var(--sso-ink) !important;\n  margin: 0 0 7px !important;\n}\nbody .card-body input.form-control {\n  height: 44px !important;\n  padding: 10px 14px !important;\n  font-size: 14px !important;\n  border-radius: 10px !important;\n  border: 1px solid var(--sso-input-line) !important;\n  background: var(--sso-input-bg) !important;\n  color: var(--sso-ink) !important;\n  box-shadow: none !important;\n  transition: border-color .15s ease, box-shadow .15s ease, background .15s ease;\n}\nbody .card-body input.form-control::placeholder {\n  color: var(--sso-muted) !important;\n  opacity: 0.72;\n}\nbody .card-body input.form-control:focus {\n  background: var(--sso-input-focus) !important;\n  border-color: var(--sso-primary) !important;\n  box-shadow: 0 0 0 3px rgba(59, 102, 212, 0.18) !important;\n  outline: none !important;\n}\n.flow-pw-wrap {\n  position: relative;\n  display: flex;\n  align-items: center;\n}\n.flow-pw-wrap input.form-control {\n  padding-right: 44px !important;\n}\n.flow-pw-eye {\n  position: absolute;\n  right: 8px;\n  width: 32px;\n  height: 32px;\n  border: 0;\n  border-radius: 7px;\n  background: transparent;\n  color: var(--sso-muted);\n  display: grid;\n  place-items: center;\n  cursor: pointer;\n}\n.flow-pw-eye:hover {\n  color: var(--sso-ink);\n  background: rgba(148, 163, 184, 0.14);\n}\n.flow-sso-actions {\n  display: grid !important;\n  grid-template-columns: 1fr 1fr;\n  gap: 10px;\n  margin-top: 22px;\n}\nbody .card-body form input[type=\"submit\"].btn,\nbody .card-body form button[type=\"submit\"].btn {\n  height: 44px !important;\n  border-radius: 10px !important;\n  font-size: 14px !important;\n  font-weight: 600 !important;\n  padding: 0 14px !important;\n  cursor: pointer !important;\n  width: 100% !important;\n  box-shadow: none !important;\n  transition: all .15s ease !important;\n}\n.flow-sso-actions.single-submit {\n  grid-template-columns: 1fr !important;\n}\nbody .card-body form input[type=\"submit\"].btn:only-of-type,\nbody .card-body form button[type=\"submit\"].btn:only-of-type {\n  grid-column: 1 / -1;\n}\nbody .card-body form input#submitAdmin[type=\"submit\"].btn,\nbody .card-body form input[type=\"submit\"].btn:only-of-type {\n  background: var(--sso-primary) !important;\n  border: 1px solid var(--sso-primary) !important;\n  color: #ffffff !important;\n  box-shadow: 0 6px 16px -4px rgba(59, 102, 212, 0.45) !important;\n}\nbody .card-body form input#submitAdmin[type=\"submit\"].btn:hover,\nbody .card-body form input[type=\"submit\"].btn:only-of-type:hover {\n  background: var(--sso-primary-hover) !important;\n  border-color: var(--sso-primary-hover) !important;\n  transform: translateY(-1px);\n}\nbody .card-body form input#submitWebmail[type=\"submit\"].btn {\n  background: var(--sso-sec-bg) !important;\n  border: 1px solid var(--sso-input-line) !important;\n  color: var(--sso-ink) !important;\n}\nbody .card-body form input#submitWebmail[type=\"submit\"].btn:hover {\n  background: var(--sso-sec-hover) !important;\n  border-color: var(--sso-primary) !important;\n  color: var(--sso-primary) !important;\n}\n.flow-sso-foot {\n  margin-top: 20px;\n  padding-top: 16px;\n  border-top: 1px solid var(--sso-line);\n  display: flex;\n  justify-content: space-between;\n  align-items: center;\n  gap: 10px;\n  font-size: 12px;\n  color: var(--sso-muted);\n}\n.flow-sso-foot a {\n  color: var(--sso-primary) !important;\n  text-decoration: none;\n  font-weight: 500;\n}\n.flow-sso-foot a:hover { text-decoration: underline; }\n@media (max-width: 460px) {\n  body > .wrapper > .content-wrapper .card-header { padding: 24px 20px 6px !important; }\n  body > .wrapper > .content-wrapper .card-body { padding: 14px 20px 24px !important; }\n  .flow-sso-actions { grid-template-columns: 1fr; }\n}\n.flow-sso-notes-btn {\n  grid-column: 1 / -1;\n  height: 44px !important;\n  border-radius: 10px !important;\n  font-size: 14px !important;\n  font-weight: 600 !important;\n  padding: 0 14px !important;\n  cursor: pointer !important;\n  width: 100% !important;\n  display: inline-flex !important;\n  align-items: center !important;\n  justify-content: center !important;\n  gap: 8px !important;\n  background: rgba(79, 110, 247, 0.08) !important;\n  border: 1px solid rgba(79, 110, 247, 0.34) !important;\n  color: var(--sso-primary) !important;\n  box-shadow: none !important;\n  transition: all .15s ease !important;\n}\n.flow-sso-notes-btn:hover:not(:disabled) {\n  background: var(--sso-primary) !important;\n  border-color: var(--sso-primary) !important;\n  color: #ffffff !important;\n  transform: translateY(-1px);\n  box-shadow: 0 6px 16px -4px rgba(59, 102, 212, 0.38) !important;\n}\n.flow-sso-notes-btn:disabled {\n  opacity: 0.62 !important;\n  cursor: wait !important;\n  transform: none !important;\n}\nhtml[data-theme=\"dark\"] .flow-sso-notes-btn {\n  background: rgba(91, 138, 245, 0.14) !important;\n  border-color: rgba(91, 138, 245, 0.38) !important;\n  color: #93b4ff !important;\n}\nhtml[data-theme=\"dark\"] .flow-sso-notes-btn:hover:not(:disabled) {\n  background: var(--sso-primary) !important;\n  color: #ffffff !important;\n}\n.flow-sso-alert {\n  margin: 0 0 14px !important;\n  padding: 10px 13px !important;\n  border-radius: 10px !important;\n  border: 1px solid rgba(225, 29, 72, 0.28) !important;\n  background: rgba(225, 29, 72, 0.08) !important;\n  color: #be123c !important;\n  font-size: 13px !important;\n  line-height: 1.5 !important;\n  display: flex !important;\n  align-items: flex-start !important;\n  gap: 8px !important;\n}\nhtml[data-theme=\"dark\"] .flow-sso-alert {\n  border-color: rgba(251, 113, 133, 0.35) !important;\n  background: rgba(244, 63, 94, 0.15) !important;\n  color: #fda4af !important;\n}\n"
FLOW_UI_ASSETS['flow-sso.js'] = "(function () {\n  'use strict';\n  try {\n    if (localStorage.getItem('flow-theme') === 'dark') {\n      document.documentElement.dataset.theme = 'dark';\n    }\n  } catch (e) {}\n\n  function iconSvg(dark) {\n    return dark\n      ? '<svg width=\"16\" height=\"16\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><circle cx=\"12\" cy=\"12\" r=\"5\"/><path d=\"M12 1v2M12 21v2M4.22 4.22l1.42 1.42M18.36 18.36l1.42 1.42M1 12h2M21 12h2M4.22 19.78l1.42-1.42M18.36 5.64l1.42-1.42\"/></svg>'\n      : '<svg width=\"16\" height=\"16\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z\"/></svg>';\n  }\n\n  function enhance() {\n    var card = document.querySelector('.content .card');\n    if (!card || card.dataset.flowSsoReady) return;\n    card.dataset.flowSsoReady = '1';\n\n    var isPwChange = location.pathname.indexOf('pw_change') >= 0;\n    var header = card.querySelector('.card-header');\n    if (header) {\n      var darkNow = document.documentElement.dataset.theme === 'dark';\n      var safeHost = String(location.hostname || 'Mailu').replace(/[<>&\"']/g, '');\n      header.innerHTML =\n        '<div class=\"flow-sso-brand\">' +\n          '<div class=\"flow-sso-top\">' +\n            '<div class=\"flow-sso-logo-wrap\">' +\n              '<div class=\"flow-sso-logo-box\"><svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.1\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect x=\"2\" y=\"4\" width=\"20\" height=\"16\" rx=\"3\"/><path d=\"m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7\"/></svg></div>' +\n              '<span class=\"flow-sso-host\"><span class=\"flow-sso-dot\"></span>' + safeHost + '</span>' +\n            '</div>' +\n            '<button type=\"button\" class=\"flow-sso-theme-btn\" id=\"flow-sso-theme\" title=\"切换深色 / 浅色外观\" aria-label=\"切换深色或浅色外观\">' + iconSvg(darkNow) + '</button>' +\n          '</div>' +\n          '<h1 class=\"flow-sso-title\">' + (isPwChange ? '修改邮箱密码' : '登录邮局工作台') + '</h1>' +\n          '<p class=\"flow-sso-sub\">' + (isPwChange ? '为了账户安全，请设置新的登录密码' : '使用邮箱账号登录网页收发信、云笔记或管理中心') + '</p>' +\n        '</div>';\n      var themeBtn = document.getElementById('flow-sso-theme');\n      if (themeBtn) {\n        themeBtn.onclick = function () {\n          var nextDark = document.documentElement.dataset.theme !== 'dark';\n          if (nextDark) document.documentElement.dataset.theme = 'dark';\n          else delete document.documentElement.dataset.theme;\n          try { localStorage.setItem('flow-theme', nextDark ? 'dark' : 'light'); } catch (e) {}\n          themeBtn.innerHTML = iconSvg(nextDark);\n        };\n      }\n    }\n\n    var emailLabel = card.querySelector('label[for=\"email\"]');\n    if (emailLabel && /^(e-?mail|电子邮件)$/i.test(emailLabel.textContent.trim())) {\n      emailLabel.textContent = '邮箱账号';\n    }\n    var emailInput = document.getElementById('email');\n    if (emailInput) {\n      emailInput.placeholder = 'name@' + (location.hostname.replace(/^(mail|postal)\\./i, '') || 'example.com');\n      emailInput.autocomplete = 'username';\n    }\n\n    var pwLabel = card.querySelector('label[for=\"pw\"]');\n    if (pwLabel && /^(password|密码)$/i.test(pwLabel.textContent.trim())) {\n      pwLabel.textContent = '登录密码';\n    }\n    card.querySelectorAll('input[type=\"password\"]').forEach(function (pwInput) {\n      if (!pwInput.placeholder) pwInput.placeholder = '请输入密码';\n      if (pwInput.id === 'pw') pwInput.autocomplete = 'current-password';\n      if (pwInput.parentElement && !pwInput.parentElement.classList.contains('flow-pw-wrap')) {\n        var wrap = document.createElement('div');\n        wrap.className = 'flow-pw-wrap';\n        pwInput.parentNode.insertBefore(wrap, pwInput);\n        wrap.appendChild(pwInput);\n        var eye = document.createElement('button');\n        eye.type = 'button';\n        eye.className = 'flow-pw-eye';\n        eye.title = '显示 / 隐藏密码';\n        eye.setAttribute('aria-label', '显示或隐藏密码');\n        eye.innerHTML = '<svg width=\"16\" height=\"16\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\"><path d=\"M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z\"/><circle cx=\"12\" cy=\"12\" r=\"3\"/></svg>';\n        eye.onclick = function () {\n          var show = pwInput.type === 'password';\n          pwInput.type = show ? 'text' : 'password';\n          eye.style.color = show ? 'var(--sso-primary)' : '';\n        };\n        wrap.appendChild(eye);\n      }\n    });\n\n    var btnWebmail = document.getElementById('submitWebmail');\n    var btnAdmin = document.getElementById('submitAdmin');\n    if (btnWebmail && /^(sign in webmail|登录\\s*webmail)$/i.test(btnWebmail.value.trim())) {\n      btnWebmail.value = '进入网页邮箱';\n    }\n    if (btnAdmin && /^(sign in admin|登录\\s*admin)$/i.test(btnAdmin.value.trim())) {\n      btnAdmin.value = '进入管理后台';\n    }\n    if (btnWebmail && btnAdmin && btnWebmail.parentElement === btnAdmin.parentElement) {\n      var container = btnWebmail.parentElement;\n      container.classList.add('flow-sso-actions');\n      container.append(btnWebmail, btnAdmin);\n    }\n\n    var loginForm = card.querySelector('form');\n    if (!isPwChange && loginForm && (btnWebmail || btnAdmin) && !document.getElementById('submitNotes')) {\n      var actContainer = (btnWebmail && btnWebmail.parentElement) || (btnAdmin && btnAdmin.parentElement);\n      if (actContainer) {\n        actContainer.classList.add('flow-sso-actions');\n        if (!(btnWebmail && btnAdmin)) actContainer.classList.add('single-submit');\n        var btnNotes = document.createElement('button');\n        btnNotes.type = 'button';\n        btnNotes.id = 'submitNotes';\n        btnNotes.className = 'btn flow-sso-notes-btn';\n        btnNotes.innerHTML = '<svg width=\"16\" height=\"16\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.1\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M4 19.5A2.5 2.5 0 0 1 6.5 17H20\"/><path d=\"M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z\"/></svg><span>进入云笔记</span>';\n        actContainer.appendChild(btnNotes);\n\n        function showSsoError(msg) {\n          var cardBody = card.querySelector('.card-body');\n          if (!cardBody) return;\n          var old = cardBody.querySelector('.flow-sso-alert');\n          if (old) old.remove();\n          if (!msg) return;\n          var box = document.createElement('div');\n          box.className = 'flow-sso-alert';\n          box.setAttribute('role', 'alert');\n          box.textContent = msg;\n          cardBody.insertBefore(box, loginForm);\n        }\n\n        function setBusy(busy) {\n          btnNotes.disabled = busy;\n          if (btnWebmail) btnWebmail.disabled = busy;\n          if (btnAdmin) btnAdmin.disabled = busy;\n          var sp = btnNotes.querySelector('span');\n          if (sp) sp.textContent = busy ? '正在验证账号与云笔记权限…' : '进入云笔记';\n        }\n\n        btnNotes.onclick = async function () {\n          showSsoError('');\n          var emailEl = document.getElementById('email');\n          var pwEl = document.getElementById('pw');\n          var emailVal = emailEl ? emailEl.value.trim() : '';\n          var pwVal = pwEl ? pwEl.value : '';\n          if (!emailVal) {\n            showSsoError('请输入邮箱账号');\n            if (emailEl) emailEl.focus();\n            return;\n          }\n          if (!pwVal) {\n            showSsoError('请输入登录密码');\n            if (pwEl) pwEl.focus();\n            return;\n          }\n          setBusy(true);\n          try {\n            var fd = new FormData(loginForm);\n            fd.set('email', emailVal);\n            fd.set('pw', pwVal);\n            fd.set('submitWebmail', 'Sign in Webmail');\n            var actionUrl = loginForm.getAttribute('action') || '/sso/login';\n            var res = await fetch(actionUrl, {\n              method: 'POST',\n              body: fd,\n              credentials: 'same-origin',\n              redirect: 'follow'\n            });\n            var finalUrl = String(res.url || '');\n            if (finalUrl.indexOf('pw_change') >= 0) {\n              location.href = finalUrl;\n              return;\n            }\n            var htmlText = await res.text();\n            var stillLogin = finalUrl.indexOf('/sso/login') >= 0 || htmlText.indexOf('id=\"submitWebmail\"') >= 0;\n            if (stillLogin) {\n              var doc = new DOMParser().parseFromString(htmlText, 'text/html');\n              var newCsrf = doc.querySelector('input[name=\"csrf_token\"]');\n              var curCsrf = loginForm.querySelector('input[name=\"csrf_token\"]');\n              if (newCsrf && curCsrf) curCsrf.value = newCsrf.value;\n              var alertEl = doc.querySelector('.alert-danger, .alert-warning, .alert, .invalid-feedback');\n              var rawErr = alertEl ? alertEl.textContent.replace(/\\s+/g, ' ').trim() : '';\n              var msg = '邮箱账号或密码错误，请检查后重试';\n              if (rawErr && !/wrong e-?mail or password/i.test(rawErr)) {\n                msg = rawErr;\n              }\n              showSsoError(msg);\n              setBusy(false);\n              return;\n            }\n            var accRes = await fetch('/notes/api/access', { credentials: 'same-origin', cache: 'no-store' });\n            var acc = await accRes.json().catch(function () { return null; });\n            if (accRes.ok && acc && acc.allowed) {\n              location.href = '/notes/';\n              return;\n            }\n            try { await fetch('/sso/logout', { credentials: 'same-origin', cache: 'no-store' }); } catch (_) {}\n            var denyReason = (acc && acc.reason) ? acc.reason : '当前邮箱未开通云笔记权限，请联系管理员在后台开启';\n            showSsoError('无权登录云笔记：' + denyReason);\n            setBusy(false);\n          } catch (err) {\n            try { await fetch('/sso/logout', { credentials: 'same-origin', cache: 'no-store' }); } catch (_) {}\n            showSsoError('登录验证失败：' + (err && err.message ? err.message : '网络异常，请稍后重试'));\n            setBusy(false);\n          }\n        };\n      }\n    }\n\n    var body = card.querySelector('.card-body');\n    if (body && !body.querySelector('.flow-sso-foot')) {\n      var foot = document.createElement('div');\n      foot.className = 'flow-sso-foot';\n      foot.innerHTML = '<span>TLS 加密连接 · Mailu Workbench</span><a href=\"/admin/client\">客户端 IMAP/SMTP 配置</a>';\n      body.appendChild(foot);\n    }\n    document.title = (isPwChange ? '修改密码' : '登录') + ' · ' + (location.hostname || 'Mailu');\n  }\n\n  if (document.readyState === 'loading') {\n    document.addEventListener('DOMContentLoaded', enhance, { once: true });\n  } else {\n    enhance();\n  }\n})();\n"
FLOW_UI_ASSETS['flow-shell.js'] += "\n(function(){\n  'use strict';\n  try{if(localStorage.getItem('flow-theme')==='dark')document.documentElement.dataset.theme='dark'}catch(e){}\n  var nav=document.getElementById('mail-control-side-nav');\n  if(nav){\n    var ul=nav.querySelector('.nav-sidebar');\n    var gl=ul&&ul.querySelector('a[href=\"/admin/mail-control/global/\"]');\n    if(ul&&gl){\n      var anchor=gl.closest('li');\n      [['/admin/mail-control/deliverability/','投递护航','fa-shield-alt'],['/admin/mail-control/sent/','发送邮件查询','fa-share-square']].forEach(function(it){\n        if(!ul.querySelector('a[href=\"'+it[0]+'\"]')){\n          var li=document.createElement('li');\n          li.className='nav-item';\n          li.innerHTML='<a class=\"nav-link\" href=\"'+it[0]+'\" role=\"menuitem\"><i class=\"nav-icon fas '+it[2]+'\" aria-hidden=\"true\"></i><p>'+it[1]+'</p></a>';\n          anchor.insertAdjacentElement('afterend',li);\n        }\n      });\n    }\n    var up=nav.querySelector('.user-panel');\n    if(up&&!document.getElementById('flow-theme-toggle')){\n      var tb=document.createElement('button');\n      tb.id='flow-theme-toggle';tb.className='flow-theme-switch';tb.type='button';\n      tb.setAttribute('aria-label','切换深色或浅色模式');\n      up.appendChild(tb);\n    }\n  }\n  function syncBtn(btn){\n    if(!btn)return;\n    var dark=document.documentElement.dataset.theme==='dark';\n    btn.innerHTML='<i class=\"fas '+(dark?'fa-sun':'fa-moon')+'\" aria-hidden=\"true\"></i>';\n    btn.title=dark?'切换为浅色模式':'切换为深色模式';\n  }\n  var btn=document.getElementById('flow-theme-toggle');\n  if(btn){\n    syncBtn(btn);\n    btn.addEventListener('click',function(){\n      var next=document.documentElement.dataset.theme!=='dark';\n      if(next)document.documentElement.dataset.theme='dark';\n      else delete document.documentElement.dataset.theme;\n      try{localStorage.setItem('flow-theme',next?'dark':'light')}catch(e){}\n      syncBtn(btn);\n    });\n  }\n})();\n"
FLOW_UI_ASSETS['flow-admin.js'] += "\n(function(){\n  'use strict';\n  function applySaved(){\n    try{\n      if(localStorage.getItem('flow-theme')==='dark')document.documentElement.dataset.theme='dark';\n    }catch(e){}\n  }\n  applySaved();\n  function iconMarkup(dark){\n    return dark\n      ? '<svg width=\"14\" height=\"14\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\"><circle cx=\"12\" cy=\"12\" r=\"5\"/><path d=\"M12 1v2M12 21v2M4.22 4.22l1.42 1.42M18.36 18.36l1.42 1.42M1 12h2M21 12h2M4.22 19.78l1.42-1.42M18.36 5.64l1.42-1.42\"/></svg>'\n      : '<svg width=\"14\" height=\"14\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\"><path d=\"M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z\"/></svg>';\n  }\n  function mountNativeToggle(){\n    var panel=document.querySelector('.main-sidebar .user-panel');\n    if(panel&&!panel.querySelector('.flow-theme-switch')){\n      var btn=document.createElement('button');\n      btn.type='button';\n      btn.className='flow-theme-switch';\n      var sync=function(){\n        var d=document.documentElement.dataset.theme==='dark';\n        btn.innerHTML=iconMarkup(d);\n        btn.title=d?'切换为浅色模式':'切换为深色模式';\n      };\n      sync();\n      btn.onclick=function(){\n        var next=document.documentElement.dataset.theme!=='dark';\n        if(next)document.documentElement.dataset.theme='dark';\n        else delete document.documentElement.dataset.theme;\n        try{localStorage.setItem('flow-theme',next?'dark':'light')}catch(e){}\n        sync();\n      };\n      panel.appendChild(btn);\n    }\n    var host=document.getElementById('mail-control-side-nav');\n    if(host&&host.shadowRoot){\n      if(document.documentElement.dataset.theme==='dark')host.setAttribute('data-theme','dark');\n      else host.removeAttribute('data-theme');\n    }\n  }\n  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',mountNativeToggle,{once:true});\n  else mountNativeToggle();\n  setTimeout(mountNativeToggle,300);\n\n  // Enhance Mailu native /admin/domain/details/<domain> with live DNS checkmarks & synced DMARC records\n  function enhanceDomainDetails(){\n    var m=location.pathname.match(new RegExp('^/admin/domain/details/([^/]+)/?$'));\n    if(!m)return;\n    var dom=decodeURIComponent(m[1]);\n    var dmarcPre=document.getElementById('dns_dmarc');\n    var spfPre=document.getElementById('dns_spf');\n    if(!spfPre&&!dmarcPre)return;\n    if(document.getElementById('flow-dns-live-bar'))return;\n\n    var bar=document.createElement('div');\n    bar.id='flow-dns-live-bar';\n    bar.style.cssText='display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;padding:10px 14px;margin-bottom:14px;border-radius:6px;border:1px solid #d7e3f7;background:#f4f8ff;font-size:13px;';\n    bar.innerHTML='<span id=\"flow-dns-live-msg\">正在实时核验 <b>'+dom.replace(/[<>&\"]/g,'')+'</b> 的公网 MX / SPF / DKIM / DMARC / 跨域授权解析…</span><span style=\"display:inline-flex;gap:8px;align-items:center\"><button type=\"button\" id=\"flow-dns-recheck\" class=\"btn btn-sm btn-outline-primary\">重新检测公网 DNS</button><a href=\"/admin/mail-control/deliverability/\" class=\"btn btn-sm btn-primary\">投递护航与 DMARC 报表 →</a></span>';\n    var card=document.querySelector('.content .card');\n    if(card&&card.parentNode)card.parentNode.insertBefore(bar,card);\n\n    function setRowBadge(preId,ok,label,detail){\n      var pre=document.getElementById(preId);\n      if(!pre)return;\n      var tr=pre.closest('tr');\n      var th=tr&&tr.querySelector('th');\n      if(!th)return;\n      var old=th.querySelector('.flow-live-dns-badge');\n      if(old)old.remove();\n      var sp=document.createElement('span');\n      sp.className='flow-live-dns-badge';\n      sp.style.cssText='display:inline-flex;align-items:center;gap:4px;margin-left:6px;padding:2px 7px;border-radius:4px;font-size:11px;font-weight:600;vertical-align:middle;'+(ok==='ok'?'background:#ecfdf5;color:#059669;border:1px solid #a7f3d0':(ok==='warn'?'background:#fffbeb;color:#b45309;border:1px solid #fde68a':'background:#fef2f2;color:#dc2626;border:1px solid #fecaca'));\n      sp.textContent=(ok==='ok'?'✓ ':'! ')+label;\n      if(detail)sp.title=detail;\n      th.appendChild(sp);\n\n      var td=pre.closest('td');\n      if(td&&detail){\n        var oldNote=td.querySelector('.flow-live-dns-note[data-for=\"'+preId+'\"]');\n        if(oldNote)oldNote.remove();\n        var note=document.createElement('div');\n        note.className='flow-live-dns-note';\n        note.dataset.for=preId;\n        note.style.cssText='margin-top:4px;margin-bottom:8px;font-size:12px;color:#5b6b82;word-break:break-all;';\n        note.textContent='公网实测：'+detail;\n        pre.insertAdjacentElement('afterend',note);\n      }\n    }\n\n    async function runCheck(){\n      var btn=document.getElementById('flow-dns-recheck');\n      var msg=document.getElementById('flow-dns-live-msg');\n      if(btn)btn.disabled=true;\n      if(msg)msg.textContent='正在通过 1.1.1.1 / 8.8.8.8 实时核验 '+dom+' 公网 DNS…';\n      try{\n        var resp=await fetch('/admin/mail-control/api/deliverability/dns-check?domain='+encodeURIComponent(dom),{credentials:'same-origin',cache:'no-store'});\n        var data=await resp.json();\n        if(!resp.ok)throw Error(data.error||resp.statusText);\n        var c=data.domain_check;\n        if(!c)return;\n        // Sync recommended DMARC record box to match Deliverability Guard standard\n        if(dmarcPre&&c.dmarc&&c.dmarc.recommended){\n          dmarcPre.textContent='_dmarc.'+dom+'. 600 IN TXT \"'+c.dmarc.recommended+'\"';\n        }\n        var repPre=document.getElementById('dns_dmarc_report');\n        if(repPre&&c.dmarc){\n          if(c.dmarc.ext_rua_required&&c.dmarc.ext_rua_host){\n            repPre.textContent=c.dmarc.ext_rua_host+'. 600 IN TXT \"v=DMARC1\"';\n          }else{\n            repPre.textContent='（当前域即 DMARC 报表接收主域，无需额外 _report._dmarc 跨域授权记录）';\n          }\n        }\n        setRowBadge('dns_mx',c.mx.status,c.mx.status==='ok'?'公网已生效':'需检查',c.mx.value);\n        setRowBadge('dns_spf',c.spf.status,c.spf.status==='ok'?'公网已生效':'需检查',c.spf.value);\n        setRowBadge('dns_dkim',c.dkim.status,c.dkim.status==='ok'?'公钥匹配':'需检查',c.dkim.matches_local_key?'DNS 公钥与本机私钥完全一致':c.dkim.value);\n        var dmarcLbl=c.dmarc.status==='ok'?('已生效 ('+c.dmarc.policy+')'+(c.dmarc.ext_rua_required&&c.dmarc.ext_rua_status==='ok'?' · 跨域授权 ✓':'')):('需检查 ('+c.dmarc.policy+')');\n        var dmarcDet=c.dmarc.value+(c.dmarc.ext_rua_required?(' | 跨域授权 '+c.dmarc.ext_rua_host+': '+c.dmarc.ext_rua_value):'');\n        setRowBadge('dns_dmarc',c.dmarc.status==='ok'&&c.dmarc.ext_rua_status==='ok'?'ok':'warn',dmarcLbl,dmarcDet);\n        if(c.autoconfig){\n          var acSt=c.autoconfig.status==='ok'?'ok':'warn';\n          var acLbl=c.autoconfig.status==='ok'?'已配置':'可选未配置';\n          var acDet='autoconfig: '+(c.autoconfig.autoconfig||'未配置')+' | autodiscover: '+(c.autoconfig.autodiscover||'未配置');\n          setRowBadge('dns_autoconfig',acSt,acLbl,acDet);\n        }\n        var allCoreOk=c.mx.status==='ok'&&c.spf.status==='ok'&&c.dkim.status==='ok'&&c.dmarc.status==='ok'&&c.dmarc.ext_rua_status==='ok';\n        if(msg)msg.innerHTML=allCoreOk\n          ?'<b style=\"color:#059669\">✓ '+dom+' 核心发信 DNS（MX / SPF / DKIM / DMARC'+(c.dmarc.ext_rua_required?' / 跨域 RUA 授权':'')+'）公网已全部生效！</b>'\n          :'<b style=\"color:#b45309\">! '+dom+' 存在待优化 DNS 项，请查看下方对应绿色/黄色实时检测标记。</b>';\n      }catch(err){\n        if(msg)msg.textContent='实时 DNS 检测暂不可用：'+err.message;\n      }finally{\n        if(btn)btn.disabled=false;\n      }\n    }\n    var rbtn=document.getElementById('flow-dns-recheck');\n    if(rbtn)rbtn.onclick=runCheck;\n    runCheck();\n  }\n  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',enhanceDomainDetails,{once:true});\n  else enhanceDomainDetails();\n})();\n"


"""Server-rendered shell for already-authorized mail-control tool pages."""

def flow_shell_identity(headers):
    trusted = headers.get('X-Mail-Control-Proxy-Secret', '')
    if CONFIG.proxy_secret and trusted and hmac.compare_digest(trusted, CONFIG.proxy_secret):
        return headers.get('X-Remote-User', '').strip().lower()
    value = headers.get('Authorization', '')
    if value.startswith('Basic '):
        try:
            return base64.b64decode(value[6:], validate=True).decode('utf-8').split(':', 1)[0].strip().lower()
        except (ValueError, UnicodeError):
            pass
    return ''


def flow_shell_display_name(username):
    if not username:
        return '管理员'
    # Match Mailu's existing displayed_name where the field is available. A
    # schema/version without that field simply uses the authenticated address.
    try:
        db_uri = 'file:' + urllib.parse.quote(str(CONFIG.db_path), safe='/:') + '?mode=ro'
        db = sqlite3.connect(db_uri, uri=True)
        try:
            columns = {row[1] for row in db.execute('PRAGMA table_info(user)')}
            name_column = next((name for name in ('displayed_name', 'display_name') if name in columns), None)
            if name_column:
                row = db.execute('SELECT "' + name_column + '" FROM user WHERE email = ?', (username,)).fetchone()
                if row and row[0] and str(row[0]).strip():
                    return str(row[0]).strip()
        finally:
            db.close()
    except (OSError, sqlite3.Error, AttributeError):
        pass
    return username


def flow_shell_markup(username, request_path='', request_query=''):
    root = '/admin/mail-control/'
    pathname = request_path or root
    if not pathname.startswith('/admin/'):
        pathname = root + pathname.lstrip('/')
    current = pathname.rstrip('/') or '/'
    query = urllib.parse.parse_qs(request_query)
    groups = (
        ('邮件工作台', (
            ('全局邮件查询', root + 'global/', 'fa-search'),
            ('发送邮件查询', root + 'sent/', 'fa-share-square'),
            ('投递护航', root + 'deliverability/', 'fa-shield-alt'),
            ('邮件控制', root, 'fa-envelope'),
            ('自定义发件', root + 'custom-send/', 'fa-paper-plane'),
            ('附件与存储', root + 'storage/', 'fa-hdd'),
            ('批量邮箱', root + 'accounts/', 'fa-users'),
            ('邮件营销', root + 'marketing/', 'fa-bullhorn'),
            ('发件 API', root + 'marketing/?tab=api', 'fa-code'),
            ('云笔记管理', root + 'notes/', 'fa-book'),
        )),
        ('我的账户', (
            ('设置', '/admin/user/settings', 'fa-wrench'),
            ('更新密码', '/admin/user/password', 'fa-lock'),
            ('自动回复', '/admin/user/reply', 'fa-plane'),
            ('认证令牌', '/admin/token/list', 'fa-ticket-alt'),
            ('客户端设置', '/admin/client', 'fa-laptop'),
        )),
        ('管理', (
            ('公告', '/admin/announcement', 'fa-bullhorn'),
            ('管理员', '/admin/admin/list', 'fa-user'),
            ('中继域', '/admin/relay', 'fa-reply-all'),
            ('反垃圾邮件', '/admin/antispam/', 'fa-trash-alt'),
            ('邮件域', '/admin/domain', 'fa-envelope'),
        )),
        ('转到', (
            ('网页邮箱', '/webmail', 'fa-envelope'),
            ('我的云笔记', '/notes/', 'fa-book-open'),
            ('网站', 'https://mailu.io', 'fa-globe'),
            ('帮助', 'https://mailu.io', 'fa-life-ring'),
            ('登出', '/sso/logout', 'fa-sign-out-alt'),
        )),
    )
    def selected(href):
        target = urllib.parse.urlsplit(href)
        if target.scheme or target.netloc:
            return False
        target_path = target.path.rstrip('/') or '/'
        if target_path == (root + 'marketing').rstrip('/'):
            api = query.get('tab', [''])[0] == 'api'
            return current.startswith(target_path) and (api if target.query else not api)
        return current == target_path
    items = []
    for heading, links in groups:
        items.append('<li class="nav-header" role="none">' + heading + '</li>')
        for label, href, icon in links:
            active = selected(href)
            external = href.startswith('https://')
            attrs = (' aria-current="page"' if active else '') + (' target="_blank" rel="noreferrer noopener"' if external else '')
            items.append('<li class="nav-item" role="none"><a class="nav-link' + (' active' if active else '') + '" href="' + html.escape(href, quote=True) + '" role="menuitem"' + attrs + '><i class="nav-icon fas ' + icon + '" aria-hidden="true"></i><p>' + label + (' <i class="fas fa-external-link-alt text-xs" aria-hidden="true"></i>' if external else '') + '</p></a></li>')
    name = html.escape(flow_shell_display_name(username), quote=True)
    address = html.escape(username, quote=True)
    return ('<aside id="mail-control-side-nav" class="flow-server-sidebar flow-sidebar-surface" aria-label="Mailu 导航">'
            '<a class="brand-link" href="/admin/domain"><img class="brand-image" src="/static/mailu.png" width="25" height="25" alt=""><span class="brand-text">Mailu</span></a>'
            '<button id="flow-shell-close" class="flow-shell-close" type="button" aria-label="关闭导航">×</button>'
            '<div class="sidebar"><div class="user-panel" title="' + address + '"><div class="image"><div><i class="fas fa-user" aria-hidden="true"></i></div></div>'
            '<div class="info"><a href="/admin/user/settings">' + name + '</a></div>'
            '<button id="flow-theme-toggle" class="flow-theme-switch" type="button" title="切换深色 / 浅色模式" aria-label="切换深色或浅色模式"><i class="fas fa-moon" aria-hidden="true"></i></button></div>'
            '<nav><ul class="nav-sidebar" role="menu">' + ''.join(items) + '</ul></nav></div></aside>'
            '<button id="mail-control-nav-toggle" type="button" aria-label="打开导航" aria-controls="mail-control-side-nav" aria-expanded="false"><i class="fas fa-bars" aria-hidden="true"></i><span>Mailu</span></button>'
            '<button id="mail-control-nav-backdrop" type="button" aria-label="关闭导航" tabindex="-1"></button>'
            '<script>' + FLOW_UI_ASSETS['flow-shell.js'] + '</script>')


def html_bytes(template, embedded=False, username="", request_path="", request_query=""):
    if embedded:
        refresh = {
            HTML: "loadMessages()",
            ACCOUNTS_HTML: "loadAccounts()",
            API_HTML: "load()",
            MARKETING_LIST_HTML: "load()",
        }.get(template)
        if refresh:
            template = template.replace(
                "</body>",
                "<script>window.addEventListener('mail-control-activate',()=>{Promise.resolve("
                + refresh + ").catch(()=>{})});</script></body>",
            )
        template = template.replace(
            "<body>",
            '<body class="embedded"><style>body.embedded header{display:none}body.embedded main{max-width:none;margin:0;padding:18px}</style>',
            1,
        )
    template = template.replace("</head>", "<style>" + MESSAGE_VIEWER_CSS + BOUNCE_CLEANER_CSS + "</style></head>", 1)
    template = template.replace("</head>", "<script>" + MESSAGE_VIEWER_JS + "\n" + BOUNCE_CLEANER_JS + "</script></head>", 1)
    if 'id="compose"' in template or 'id="send-form"' in template:
        template = template.replace("</head>", '<script src="/admin/mail-control/ui/flow-upload.js"></script></head>', 1)
    if not embedded:
        template = template.replace(
            "</body>",
            '<script defer src="/admin/mail-control/navigation.js"></script></body>',
            1,
        )
    # Theme the server-rendered body before any content can paint. The page
    # class also applies list/compose/etc. rules before asynchronous data arrives.
    page_class = next((name for marker, name in (
        ('id="notes-admin-root"', 'flow-notes-admin'),
        ('id="deliverability-root"', 'flow-deliverability'), ('id="rows"', 'flow-global'), ('id="compose"', 'flow-compose'),
        ('id="localparts"', 'flow-accounts'), ('id="api-form"', 'flow-api'),
        ('id="sender-domain"', 'flow-marketing-task'), ('id="task-list"', 'flow-marketing-list'),
        ('id="tab-campaigns"', 'flow-marketing-manage'), ('id="message-modal"', 'flow-control'),
        ('id="subject"', 'flow-view')) if marker in template), '')
    classes = 'flow-tools ' + page_class + (' embedded' if embedded else ' mail-control-shell')
    template = template.replace('<body class="embedded">', '<body class="' + classes + '">', 1) if embedded else template.replace('<body>', '<body class="' + classes + '">', 1)
    preload = '<script>if(self!==top)document.documentElement.classList.add("flow-embedded-surface");try{if(localStorage.getItem("flow-theme")==="dark")document.documentElement.dataset.theme="dark"}catch(e){}</script>'
    theme_css = FLOW_UI_ASSETS["flow-tools.css"] + FLOW_UI_ASSETS['flow-help.css'] + ('' if embedded else FLOW_UI_ASSETS['flow-shell.css'])
    template = template.replace("</head>", "<style>" + theme_css + "</style>" + preload + "</head>", 1)
    if not embedded:
        body_start = template.index('>', template.index('<body')) + 1
        template = template[:body_start] + flow_shell_markup(username, request_path, request_query) + template[body_start:]
    # Dialog markup follows main on some pages. Run after it has parsed but
    # before the existing page script starts requests and handlers.
    theme_pos = template.find('<script', template.index('</main>') + len('</main>'))
    theme_script = '<script>' + FLOW_UI_ASSETS['flow-tools.js'] + '</script><script>' + FLOW_UI_ASSETS['flow-help.js'] + '</script>'
    template = template[:theme_pos] + theme_script + template[theme_pos:] if theme_pos >= 0 else template.replace('</body>', theme_script + '</body>', 1)
    template = template.replace('<script defer src="/admin/mail-control/navigation.js"></script>', '', 1)
    template = template.replace("</body>", "<script>" + FLOW_UI_ASSETS["flow-admin.js"] + "</script></body>", 1)
    return template.encode("utf-8")



DELIVERABILITY_HTML = r"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>投递护航与反拉黑中心</title>
<style>
:root{--ink:#2d3544;--muted:#77869b;--line:#e5eaf2;--accent:#3c68cb;--danger:#b84b53;--ok:#2e7d60;--warn:#b45309}
*{box-sizing:border-box}body{margin:0;background:#fff;color:var(--ink);font:14px/1.55 system-ui,-apple-system,"Segoe UI","Microsoft YaHei",sans-serif}
header{padding:20px 24px;border-bottom:1px solid var(--line)}header a{font-size:12px;color:var(--accent);text-decoration:none}h1{font-size:23px;margin:6px 0}header p{color:var(--muted);font-size:12px;margin:5px 0 0}
main{max-width:1600px;margin:auto;padding:22px 24px 36px}
.stats{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px;margin-bottom:16px}
.stat{padding:15px 18px;border:1px solid var(--line);border-radius:6px;background:var(--card,#fff)}
.stat small{display:block;color:var(--muted);font-size:12px;margin-bottom:6px}
.stat strong{font-size:24px;font-weight:650;letter-spacing:-.4px}
.alert-card{padding:14px 18px;border:1px solid #f5d0a9;border-left:3px solid #d97706;border-radius:6px;background:#fffbeb;color:#78350f;margin-bottom:16px;font-size:13px;line-height:1.65}
.alert-card strong{display:block;font-size:14px;margin-bottom:4px;color:#92400e}
.alert-card code{padding:1px 5px;border-radius:4px;background:rgba(217,119,6,.12);font-size:12px}
.dmarc-guide{padding:12px 15px;border:1px solid #dbe6fb;border-left:3px solid var(--accent);border-radius:6px;background:#f5f8ff;margin-bottom:14px;display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;font-size:12.5px}
.dmarc-guide code{padding:3px 7px;border-radius:4px;background:#fff;border:1px solid #cfe0fb;font:12px ui-monospace,Consolas,monospace;color:#1e3a8a;user-select:all}
.dmarc-kpis{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px;margin-bottom:12px}
.dmarc-kpi{padding:12px 14px;border:1px solid var(--line);border-radius:5px;background:var(--card,#fff)}
.dmarc-kpi small{display:block;color:var(--muted);font-size:11.5px;margin-bottom:4px}
.dmarc-kpi strong{font-size:20px;font-weight:650}
.grid-two{display:grid;grid-template-columns:minmax(0,1.08fr) minmax(0,.92fr);gap:16px;align-items:start}
.panel{border:1px solid var(--line);border-radius:6px;padding:18px;margin-bottom:16px;background:var(--card,#fff)}
.panel-head{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:12px}
.panel-head h2{margin:0;font-size:16px}
.badge{display:inline-flex;align-items:center;gap:5px;padding:3px 8px;border-radius:4px;font-size:12px;font-weight:600;white-space:nowrap}
.badge.ok{background:#ecfdf5;color:#059669}
.badge.warn{background:#fffbeb;color:#b45309}
.badge.error{background:#fef2f2;color:#dc2626}
.badge.info{background:#edf2fc;color:#3c68cb}
.field-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px 16px}
.field-grid > div{min-width:0}
.field-grid .full{grid-column:1/-1}
.field-grid label{display:block!important;margin:0 0 6px!important}
.field-grid input,.field-grid select,.field-grid textarea{display:block;width:100%}
.switches{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 16px;margin-bottom:14px;padding-bottom:14px;border-bottom:1px solid var(--line)}
.switches label{display:flex;align-items:flex-start;gap:8px;margin:0;cursor:pointer;color:var(--ink);font-size:13px}
.switches label small{display:block;color:var(--muted);font-size:11px;margin-top:2px}
.table-wrap{overflow:auto;border:1px solid var(--line);border-radius:5px}
table{width:100%;border-collapse:collapse;font-size:13px}
th,td{padding:11px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
.sup-reason{max-width:260px;overflow-wrap:anywhere;word-break:break-word;font-size:12px;color:var(--muted)}
.nowrap{white-space:nowrap!important}
th{background:#f8f9fc;color:#66758a;font-size:12px;font-weight:600;white-space:nowrap}
tbody tr:last-child td{border-bottom:0}
.dns-rec{margin-top:6px;padding:8px 10px;border-radius:4px;background:#f7f9fc;border:1px solid var(--line);font:11px/1.55 ui-monospace,Consolas,monospace;color:var(--muted);word-break:break-all}
.status-bar{min-height:22px;margin:0 0 12px;font-size:13px;color:var(--muted)}
.status-bar.ok{color:var(--ok)}.status-bar.error{color:var(--danger)}
.inline-add{display:grid;grid-template-columns:minmax(180px,1fr) minmax(180px,1.2fr) auto;gap:8px;margin-bottom:12px}
html[data-theme="dark"] .alert-card{background:#261c0d;border-color:#694511;color:#fcd34d}
html[data-theme="dark"] .alert-card strong{color:#fde68a}
html[data-theme="dark"] .dmarc-guide{background:#121b2c;border-color:#233452;border-left-color:#5b8af5;color:#cbd5e1}
html[data-theme="dark"] .dmarc-guide code{background:#0b111e;border-color:#2b3f63;color:#93c5fd}
html[data-theme="dark"] .dmarc-kpi{background:#111827;border-color:#1f2a3d}
html[data-theme="dark"] .dns-rec{background:#0d1320;border-color:#24324a;color:#94a3b8}
html[data-theme="dark"] .badge.ok{background:rgba(16,185,129,.16);color:#34d399}
html[data-theme="dark"] .badge.warn{background:rgba(245,158,11,.16);color:#fbbf24}
html[data-theme="dark"] .badge.error{background:rgba(239,68,68,.18);color:#f87171}
html[data-theme="dark"] .badge.info{background:rgba(91,138,245,.18);color:#7aa2f7}
@media(max-width:1200px){.stats,.dmarc-kpis{grid-template-columns:repeat(3,minmax(0,1fr))}.grid-two{grid-template-columns:1fr}}
@media(max-width:720px){main{padding:14px 12px}.stats,.dmarc-kpis,.field-grid,.switches,.inline-add{grid-template-columns:1fr}}
</style></head>
<body><header><a href="../">← 邮件控制</a><h1>投递护航与反拉黑中心</h1><p>验证码发件身份隔离 · Postfix 分域名平滑限速 · 外部中继 Reply-To 保真与 4xx 兜底 · DMARC 投递率监控 · 多域名 DNS 体检</p></header>
<main id="deliverability-root">
<div id="status" class="status-bar" role="status" aria-live="polite">正在加载投递护航状态…</div>

<section class="stats">
  <div class="stat"><small>今日发信 / 每日配额</small><strong id="st-quota">0 / 500</strong><progress id="st-quota-bar" max="100" value="0" style="width:100%;height:6px;margin-top:6px;accent-color:var(--accent)"></progress></div>
  <div class="stat"><small>近 24 小时已送达 / 延迟</small><strong id="st-sent">0</strong><div class="muted" id="st-deferred-sub" style="margin-top:4px">延迟 0 · 退信 0</div></div>
  <div class="stat"><small>护航拦截死信 / 退订</small><strong id="st-suppressed">0</strong><div class="muted" style="margin-top:4px">本机队列自动熔断</div></div>
  <div class="stat"><small>出站端口 25 / 587 连通性</small><div id="st-ports" style="margin-top:6px;display:flex;gap:6px;flex-wrap:wrap">检测中…</div></div>
  <div class="stat"><small>信誉隔离 / PTR / 兜底状态</small><div id="st-proto" style="margin-top:6px;display:flex;gap:6px;flex-wrap:wrap">检测中…</div></div>
</section>

<div id="provider-bar" class="panel" style="padding:12px 16px;display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap">
  <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap">
    <b style="font-size:13px">今日外发收件大厂分布：</b>
    <span class="badge info" id="pv-qq">QQ / Foxmail：0</span>
    <span class="badge info" id="pv-netease">网易 163/126：0</span>
    <span class="badge info" id="pv-gmail">Gmail：0</span>
    <span class="badge info" id="pv-ms">微软 Outlook/Hotmail：0</span>
    <span class="badge" style="background:#f1f5f9;color:#475569" id="pv-other">其他域名：0</span>
  </div>
  <span id="swift-badge-inline" class="muted" style="font-size:12px"></span>
</div>

<div id="swift-alert" class="alert-card hidden">
  <strong>检测到业务发信携带 <code>@swift.generated</code> 默认 Message-ID（近 7 天 <b id="swift-count">0</b> 封）</strong>
  建议勾选下方「自动修复 <code>@swift.generated</code> 邮件头」，Postfix 会在 Rspamd 执行 DKIM 签名前自动改写为规范的 <code>@qnns.de</code>，无需修改 v2board 代码且保持 DKIM=PASS。
</div>

<section class="panel">
  <div class="panel-head">
    <div>
      <h2>多域名 DNS 与发信信誉实时体检</h2>
      <span id="ptr-summary" class="muted">正在核验服务器出口 IP、PTR 反向解析、MX、SPF、DKIM 本地密钥匹配与 DMARC 策略…</span>
    </div>
    <button id="btn-dns-refresh" type="button" class="secondary">重新检测 DNS</button>
  </div>
  <div class="table-wrap">
    <table>
      <thead><tr><th>发信域名</th><th>MX 记录</th><th>SPF 授权</th><th>DKIM 签名公钥一致性</th><th>DMARC 策略</th><th>修复建议</th></tr></thead>
      <tbody id="dns-rows"><tr><td colspan="6" class="empty">正在并发检测所有托管域名 DNS 记录…</td></tr></tbody>
    </table>
  </div>
</section>

<section class="panel">
  <div class="panel-head">
    <div>
      <h2>DMARC 投递率与大厂认证报表监控（RUA Aggregate Monitor）</h2>
      <span class="muted">自动扫描并去重解析 Google、Microsoft Outlook、Yahoo、腾讯/网易发回的 XML / ZIP / GZ 聚合认证报表</span>
    </div>
    <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap">
      <select id="dmarc-domain" style="min-height:34px;padding:4px 8px">
        <option value="">全部域名</option>
      </select>
      <select id="dmarc-days" style="min-height:34px;padding:4px 8px">
        <option value="7">近 7 天</option>
        <option value="30" selected>近 30 天</option>
        <option value="90">近 90 天</option>
        <option value="365">近 1 年</option>
      </select>
      <button id="btn-dmarc-sync" type="button" class="secondary small">立即扫描新报表</button>
    </div>
  </div>
  <div class="dmarc-guide">
    <div>
      <b>DNS 手动添加指引（主机记录 <code>_dmarc</code>，类型 <code>TXT</code>）：</b>
      <code id="dmarc-rec-txt">v=DMARC1; p=reject; rua=mailto:dmarc@qnns.de; adkim=r; aspf=r</code>
      <span class="muted" style="margin-left:6px">（系统已自动创建 <code>dmarc@qnns.de</code> 别名并同时兼容历史 <code>admin@qnns.de</code> 报表）</span>
    </div>
    <button id="btn-copy-dmarc" type="button" class="secondary small">复制 TXT 记录</button>
  </div>
  <div class="dmarc-kpis">
    <div class="dmarc-kpi"><small>已解析大厂报表</small><strong id="dm-reports">0</strong><div class="muted" id="dm-orgs-sub" style="margin-top:3px">等待加载…</div></div>
    <div class="dmarc-kpi"><small>报表覆盖发信总量</small><strong id="dm-total">0</strong><div class="muted" style="margin-top:3px">各大厂实际接收统计</div></div>
    <div class="dmarc-kpi"><small>DMARC 认证放行率</small><strong id="dm-pass-rate" style="color:var(--ok)">100%</strong><div class="muted" id="dm-pass-sub" style="margin-top:3px">通过 0 封</div></div>
    <div class="dmarc-kpi"><small>DKIM / SPF 对齐率</small><strong id="dm-dkim-spf">100% / 100%</strong><div class="muted" style="margin-top:3px">DKIM 签名 / SPF 源对齐</div></div>
    <div class="dmarc-kpi"><small>异常隔离 / 拦截伪造</small><strong id="dm-blocked">0</strong><div class="muted" id="dm-spoof-sub" style="margin-top:3px">垃圾箱 0 · 拒收 0</div></div>
  </div>
  <div id="dm-org-badges" style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px"></div>
  <div class="table-wrap" style="max-height:360px">
    <table>
      <thead><tr><th>评估结束日期</th><th>报告大厂</th><th>受检域名</th><th>发信源 IP / 身份归属</th><th class="nowrap">邮件数</th><th class="nowrap">DKIM 对齐</th><th class="nowrap">SPF 对齐</th><th class="nowrap">大厂处置结果</th></tr></thead>
      <tbody id="dmarc-rows"><tr><td colspan="8" class="empty">正在解析邮箱中的 DMARC 聚合报表…</td></tr></tbody>
    </table>
  </div>
</section>

<div class="grid-two">
  <section class="panel">
    <div class="panel-head"><h2>Postfix 反拉黑加固、验证码专号转换与分流中继</h2></div>
    <form id="policy-form">
      <div class="switches">
        <label><input id="cfg-ipv4" type="checkbox"><div><b>强制纯 IPv4 出站</b><small>关闭无反向解析的 IPv6 发信，避免 Gmail `550-5.7.1 PTR` 拒信</small></div></label>
        <label><input id="cfg-headers" type="checkbox"><div><b>剥离内部反垃圾评分头</b><small>清理出站 `X-Spamd-Bar` / 内部标记头，保持 DKIM 签名完整</small></div></label>
        <label><input id="cfg-swift" type="checkbox"><div><b>自动修复 `@swift.generated` 邮件头</b><small>在 Rspamd DKIM 签名之前自动改写 v2board 默认 Message-ID，免改业务代码且 DKIM=PASS</small></div></label>
        <label><input id="cfg-ratelimit" type="checkbox"><div><b>启用分域名队列平滑限速</b><small>自动把腾讯/网易与 Gmail/微软分流至慢速/礼貌队列，防止并发脉冲封禁</small></div></label>
        <label style="grid-column:1/-1"><input id="cfg-autosuppress" type="checkbox"><div><b>硬退信与退订自动熔断</b><small>遇到 `550 Mailbox not found` 死信地址自动拉入本地拦截，不再向对方 MX 重试</small></div></label>
      </div>

      <h3 style="margin:4px 0 10px">注册 / 忘记密码 / 验证码智能发件身份转换（免改 v2board 代码，DKIM=PASS）</h3>
      <div class="switches" style="border-bottom:0;padding-bottom:4px;margin-bottom:8px">
        <label style="grid-column:1/-1"><input id="cfg-otp-enabled" type="checkbox"><div><b>启用 `*@指定域` 验证码与账号安全信发件人自动分离</b><small>当业务系统使用 `support@qnns.de` 发送注册/找回密码/验证码邮件时，在 DKIM 签名前自动转换为专用 `auth@qnns.de` 并保留原 `Reply-To`，与到期提醒邮件彻底隔离信誉</small></div></label>
      </div>
      <div class="field-grid" style="margin-bottom:16px;padding-bottom:16px;border-bottom:1px solid var(--line)">
        <div>
          <label for="cfg-otp-domains">触发转换的原发件域名（匹配 `*@域名`）</label>
          <input id="cfg-otp-domains" placeholder="例如 qnns.de">
        </div>
        <div>
          <label for="cfg-otp-sender">转换后的验证码专用发件邮箱</label>
          <input id="cfg-otp-sender" type="email" placeholder="例如 auth@qnns.de">
        </div>
        <div class="full">
          <label for="cfg-otp-keywords">注册 / 忘记密码 / 验证码识别主题词（逗号分隔，命中任一词即走专用发件号）</label>
          <textarea id="cfg-otp-keywords" rows="2" placeholder="验证码, 注册, 忘记密码, 找回密码, 重置密码, 登录验证, verification, reset password, otp"></textarea>
        </div>
      </div>

      <div class="field-grid">
        <div>
          <label for="cfg-swift-domain">Message-ID 替换目标域名</label>
          <input id="cfg-swift-domain" placeholder="例如 qnns.de">
        </div>
        <div>
          <label for="cfg-daily-quota">每日发信参考配额（封/天）</label>
          <input id="cfg-daily-quota" type="number" min="10" max="100000" required>
        </div>
        <div class="full">
          <label for="cfg-turtle-domains">严苛域慢速队列（<code>turtle:</code>，适合腾讯 QQ / Foxmail / 网易 163）</label>
          <textarea id="cfg-turtle-domains" rows="2" placeholder="qq.com, foxmail.com, 163.com, 126.com"></textarea>
        </div>
        <div>
          <label for="cfg-turtle-conc">慢速队列最大并发连接</label>
          <input id="cfg-turtle-conc" type="number" min="1" max="20" required>
        </div>
        <div>
          <label for="cfg-turtle-delay">慢速队列两封最小间隔（秒）</label>
          <input id="cfg-turtle-delay" type="number" min="0" max="300" required>
        </div>
        <div class="full">
          <label for="cfg-polite-domains">主流域礼貌队列（<code>polite:</code>，适合 Gmail / Outlook / Hotmail / Yahoo / iCloud）</label>
          <textarea id="cfg-polite-domains" rows="2" placeholder="gmail.com, outlook.com, hotmail.com, live.com, yahoo.com, icloud.com"></textarea>
        </div>
        <div>
          <label for="cfg-polite-conc">礼貌队列最大并发连接</label>
          <input id="cfg-polite-conc" type="number" min="1" max="50" required>
        </div>
        <div>
          <label for="cfg-polite-delay">礼貌队列两封最小间隔（秒）</label>
          <input id="cfg-polite-delay" type="number" min="0" max="120" required>
        </div>
      </div>

      <h3 style="margin:20px 0 10px;padding-top:14px;border-top:1px solid var(--line)">智能外部 SMTP 分流中继与 4xx 兜底（解决微软 S3150 封锁 & 频控秒级补发）</h3>
      <div class="switches" style="border-bottom:0;padding-bottom:4px;margin-bottom:8px">
        <label style="grid-column:1/-1"><input id="cfg-relay-enabled" type="checkbox"><div><b>启用外部 SMTP 中继分流</b><small>将指定难投递域（如 `outlook.com, hotmail.com, live.com`）交由 Resend / SES 投递，其余域继续本机 25 端口免费直发</small></div></label>
        <label><input id="cfg-relay-replyto" type="checkbox"><div><b>自动保留原发件箱 `Reply-To`</b><small>重写为 `support@qnno.de` 发信时自动注入原邮箱 `Reply-To`，用户点回复仍回到你本机收件箱</small></div></label>
        <label><input id="cfg-relay-fallback" type="checkbox"><div><b>启用本机直发 4xx 临时受阻自动兜底</b><small>当本机 25 端口直发 QQ/Gmail 偶遇 `421/450` 临时限流时自动切走外部中继秒级补发</small></div></label>
      </div>
      <div class="field-grid">
        <div>
          <label for="cfg-relay-mode">分流范围</label>
          <select id="cfg-relay-mode">
            <option value="domains">仅指定收件域名走外部中继（推荐）</option>
            <option value="all">全部外发邮件均走外部中继</option>
          </select>
        </div>
        <div>
          <label for="cfg-relay-domains">走中继的目标域名</label>
          <input id="cfg-relay-domains" placeholder="outlook.com, hotmail.com, live.com, msn.com">
        </div>
        <div>
          <label for="cfg-relay-host">外部 SMTP 主机</label>
          <input id="cfg-relay-host" placeholder="例如 smtp.resend.com">
        </div>
        <div>
          <label for="cfg-relay-port">SMTP 端口（支持 465 SSL 与 587 STARTTLS）</label>
          <input id="cfg-relay-port" type="number" min="1" max="65535" value="465">
        </div>
        <div>
          <label for="cfg-relay-user">SASL 用户名（可选）</label>
          <input id="cfg-relay-user" autocomplete="off" placeholder="例如 resend">
        </div>
        <div>
          <label for="cfg-relay-pw">SASL 密码 / API Key（可选）</label>
          <input id="cfg-relay-pw" type="password" autocomplete="new-password" placeholder="未修改可留原值">
        </div>
        <div>
          <label for="cfg-relay-from">中继发件人重写邮箱（如 <code>support@qnno.de</code>）</label>
          <input id="cfg-relay-from" type="email" placeholder="例如 support@qnno.de">
        </div>
        <div>
          <label for="cfg-relay-allowed-senders">仅允许走中继的发件域名（留空表示不限发件域，隔离群发额度）</label>
          <input id="cfg-relay-allowed-senders" placeholder="例如 qnns.de（留空则全部发件域可走中继）">
        </div>
        <div class="full">
          <label for="cfg-dmarc-rua">DMARC 聚合报表接收邮箱（自动建别名）</label>
          <input id="cfg-dmarc-rua" type="email" placeholder="例如 dmarc@qnns.de">
        </div>
      </div>
      <div class="toolbar" style="margin-top:16px">
        <button id="btn-save-cfg" type="submit">保存并热重载 Postfix</button>
        <button id="btn-test-relay" type="button" class="secondary">测试中继连接</button>
        <span id="relay-test-msg" class="muted"></span>
      </div>
    </form>
  </section>

  <section class="panel">
    <div class="panel-head">
      <div>
        <h2>退信与退订自动熔断名单（Suppression List）</h2>
        <span class="muted">名单内的外部死信/退订邮箱会在本机队列直接静默拦截，绝不触碰对方邮局信誉度评分</span>
      </div>
      <button id="btn-sup-refresh" type="button" class="secondary small">刷新</button>
    </div>
    <form id="sup-add-form" class="inline-add">
      <input id="sup-email" type="email" required placeholder="输入要拦截的外部邮箱">
      <input id="sup-reason" placeholder="拦截备注（可选，例如：用户投诉/空号）">
      <button type="submit">添加拦截</button>
    </form>
    <div class="toolbar" style="margin-top:0">
      <input id="sup-search" placeholder="搜索拦截邮箱或退信原因…" style="flex:1">
    </div>
    <div class="table-wrap" style="max-height:760px">
      <table>
        <thead><tr><th>被拦截收件人 / 来源</th><th>触发原因 / 回执摘要</th><th class="nowrap">更新时间</th><th class="nowrap">操作</th></tr></thead>
        <tbody id="sup-rows"><tr><td colspan="4" class="empty">正在加载熔断名单…</td></tr></tbody>
      </table>
    </div>
  </section>
</div>
</main>
<script>
(function(){
  'use strict';
  const $=s=>document.querySelector(s),esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const base=location.pathname.endsWith('/')?'../':'./';
  async function api(path,options){
    const r=await fetch(base+'api/'+path,Object.assign({credentials:'same-origin',cache:'no-store'},options||{}));
    const j=await r.json().catch(()=>({error:r.statusText}));
    if(!r.ok)throw Error(j.error||r.statusText);
    return j;
  }
  function setStatus(msg,kind=''){const el=$('#status');el.textContent=msg;el.className='status-bar'+(kind?' '+kind:'')}
  function badge(st,okText,warnText,errText){
    if(st==='ok')return `<span class="badge ok">✓ ${esc(okText)}</span>`;
    if(st==='warn')return `<span class="badge warn">! ${esc(warnText)}</span>`;
    return `<span class="badge error">✕ ${esc(errText)}</span>`;
  }
  const srcLabels={auto_bounce:'自动硬退信',unsubscribe:'用户退订',manual:'手动拦截'};

  async function loadHealth(forceRefresh=false){
    $('#btn-dns-refresh').disabled=true;
    try{
      const h=await api('deliverability/dns-check'+(forceRefresh?'?refresh=1':''));
      const tCount=Number(h.today?.count||0),tQuota=Math.max(1,Number(h.today?.quota||500));
      $('#st-quota').textContent=`${tCount.toLocaleString()} / ${tQuota.toLocaleString()}`;
      $('#st-quota-bar').value=Math.min(100,Math.round(tCount*100/tQuota));
      $('#st-sent').textContent=Number(h.stats_24h?.sent||0).toLocaleString();
      $('#st-deferred-sub').textContent=`延迟 ${Number(h.stats_24h?.deferred||0)} · 退信 ${Number(h.stats_24h?.bounced||0)} · 拦截 ${Number(h.stats_24h?.suppressed||0)}`;
      $('#st-suppressed').textContent=Number(h.suppressed_total||0).toLocaleString();
      const p25=h.ports?.['25']||{},p587=h.ports?.['587']||{};
      $('#st-ports').innerHTML=
        (p25.ok?`<span class="badge ok">✓ 25 直发 (${esc(p25.latency_ms)}ms)</span>`:`<span class="badge error">✕ 25 受阻</span>`)+
        (p587.ok?`<span class="badge ok">✓ 587 中继 (${esc(p587.latency_ms)}ms)</span>`:`<span class="badge error">✕ 587 受阻</span>`);
      const protoOk=h.postfix?.ipv4_locked;
      const ptrOk=h.ptr?.status==='ok';
      const swOk=!!h.postfix?.swift_rewrite_active;
      const otpOk=!!h.postfix?.otp_rewrite_active;
      const fbOk=!!h.postfix?.fallback_active;
      $('#st-proto').innerHTML=
        (protoOk?'<span class="badge ok">纯 IPv4</span>':'<span class="badge warn">双栈</span>')+
        (ptrOk?'<span class="badge ok">PTR 正常</span>':'<span class="badge error">PTR 异常</span>')+
        (otpOk?`<span class="badge ok" title="注册与验证码自动转换发件人">验证码专号: ${esc(h.postfix?.otp_sender_email||'auth@qnns.de')}</span>`:'')+
        (fbOk?'<span class="badge info">4xx 兜底已开启</span>':'');
      const pv=h.today?.providers||{};
      $('#pv-qq').textContent=`QQ / Foxmail：${pv.qq||0}`;
      $('#pv-netease').textContent=`网易 163/126：${pv.netease||0}`;
      $('#pv-gmail').textContent=`Gmail：${pv.gmail||0}`;
      $('#pv-ms').textContent=`微软 Outlook/Hotmail：${pv.microsoft||0}`;
      $('#pv-other').textContent=`其他域名：${pv.other||0}`;
      $('#ptr-summary').textContent=`出口 IPv4：${h.ipv4||'未知'} · PTR 反向解析：${(h.ptr?.records||[]).join(', ')||'未配置'}（期望：${h.hostname}）`;
      if(swOk){
        $('#swift-badge-inline').innerHTML='<span class="badge ok">✓ @swift.generated 自动改写 + 验证码专号隔离已生效（DKIM=PASS）</span>';
        $('#swift-alert').classList.add('hidden');
      }else if(Number(h.swift_generated_7d||0)>0){
        $('#swift-badge-inline').innerHTML='';
        $('#swift-count').textContent=h.swift_generated_7d;
        $('#swift-alert').classList.remove('hidden');
      }else{
        $('#swift-badge-inline').innerHTML='';
        $('#swift-alert').classList.add('hidden');
      }
      const doms=h.domains||[];
      $('#dns-rows').innerHTML=doms.length?doms.map(d=>{
        const fixes=[];
        if(d.mx.status!=='ok')fixes.push(`<div><b>MX</b>: <code>${esc(d.mx.recommended)}</code></div>`);
        if(d.spf.status!=='ok')fixes.push(`<div><b>SPF (TXT @)</b>: <code>${esc(d.spf.recommended)}</code></div>`);
        if(d.dkim.status!=='ok')fixes.push(`<div><b>DKIM (TXT ${esc(d.dkim.recommended_host)})</b>: <code>${esc(d.dkim.recommended)}</code></div>`);
        if(d.dmarc.status!=='ok')fixes.push(`<div><b>DMARC (TXT ${esc(d.dmarc.recommended_host)})</b>: <code>${esc(d.dmarc.recommended)}</code>${d.dmarc.duplicate?' <b style="color:var(--danger)">（检测到多条重复 _dmarc TXT 记录，请删除旧记录仅保留 1 条！）</b>':''}</div>`);
        if(d.dmarc.ext_rua_required && d.dmarc.ext_rua_status!=='ok')fixes.push(`<div><b>跨域 DMARC 授权 (TXT ${esc(d.dmarc.ext_rua_host)})</b>: <code>v=DMARC1</code></div>`);
        const extBadge=d.dmarc.ext_rua_required?(d.dmarc.ext_rua_status==='ok'?' <span class="badge ok" title="RFC 7489 跨主域报表授权已生效">跨域授权 ✓</span>':' <span class="badge warn" title="建议补充 _report._dmarc 授权">缺跨域授权</span>'):'';
        return `<tr>
          <td><b>${esc(d.domain)}</b></td>
          <td>${badge(d.mx.status,'已对齐','存在其他 MX','缺失')}<small>${esc(d.mx.value)}</small></td>
          <td>${badge(d.spf.status,'已生效','需检查','缺失或重复')}<small>${esc(d.spf.value)}</small></td>
          <td>${badge(d.dkim.status,'与本机密钥一致','未对齐','缺失或不匹配')}<small>${esc(d.dkim.value)}</small></td>
          <td>${badge(d.dmarc.status,'严格 ('+d.dmarc.policy+')','需优化 ('+d.dmarc.policy+')','未配置')}${extBadge}<small>${esc(d.dmarc.value)}</small></td>
          <td>${fixes.length?'<details><summary style="cursor:pointer;color:var(--accent)">查看推荐解析 ('+fixes.length+')</summary><div class="dns-rec">'+fixes.join('')+'</div></details>':'<span class="muted">全部达标</span>'}</td>
        </tr>`;
      }).join(''):'<tr><td colspan="6" class="empty">暂无托管邮件域</td></tr>';
    }finally{
      $('#btn-dns-refresh').disabled=false;
    }
  }

  async function loadDmarc(force=false){
    $('#btn-dmarc-sync').disabled=true;
    try{
      const days=$('#dmarc-days').value||'30';
      const dom=$('#dmarc-domain').value||'';
      const d=await api(`deliverability/dmarc-reports?days=${encodeURIComponent(days)}&domain=${encodeURIComponent(dom)}&force=${force?'1':'0'}`);
      if(d.recommended_txt)$('#dmarc-rec-txt').textContent=d.recommended_txt;
      const sel=$('#dmarc-domain');
      const curVal=sel.value;
      const opts=['<option value="">全部域名</option>'].concat((d.available_domains||[]).map(x=>`<option value="${esc(x)}"${x===curVal?' selected':''}>${esc(x)}</option>`));
      sel.innerHTML=opts.join('');
      const s=d.summary||{};
      $('#dm-reports').textContent=Number(s.reports||0).toLocaleString();
      $('#dm-orgs-sub').textContent=`覆盖 ${(d.by_org||[]).length} 家接收方邮局`;
      $('#dm-total').textContent=Number(s.total_messages||0).toLocaleString();
      const pr=Number(s.own_pass_rate??s.pass_rate??100);
      $('#dm-pass-rate').textContent=`${pr}%`;
      $('#dm-pass-rate').style.color=pr>=95?'var(--ok)':(pr>=80?'var(--warn)':'var(--danger)');
      $('#dm-pass-sub').textContent=`本机/授权发信 ${Number(s.own_pass??s.pass_messages??0)}/${Number(s.own_total??s.total_messages??0)} 封通过`;
      $('#dm-dkim-spf').textContent=`${s.dkim_pass_rate??100}% / ${s.spf_pass_rate??100}%`;
      const blk=Number(s.quarantined||0)+Number(s.rejected||0);
      $('#dm-blocked').textContent=blk.toLocaleString();
      $('#dm-spoof-sub').textContent=`垃圾箱 ${s.quarantined||0} · 拒收 ${s.rejected||0}${s.spoof_blocked?` (含拦截外部伪造 ${s.spoof_blocked})`:''}`;

      $('#dm-org-badges').innerHTML=(d.by_org||[]).map(o=>
        `<span class="badge ${o.pass_rate>=95?'ok':(o.pass_rate>=80?'warn':'error')}">${esc(o.org_name)}：${o.passed}/${o.total} 封通过 (${o.pass_rate}%) · ${o.reports} 份报表</span>`
      ).join('');

      const recs=d.records||[];
      const dispMap={none:['ok','正常进箱 (none)'],quarantine:['warn','隔离进垃圾箱 (quarantine)'],reject:['error','策略拒收 (reject)']};
      $('#dmarc-rows').innerHTML=recs.length?recs.map(r=>{
        const dt=r.date_end?new Date(r.date_end*1000).toISOString().slice(0,10):'—';
        const dm=dispMap[r.disposition]||['info',r.disposition||'none'];
        return `<tr>
          <td class="nowrap">${esc(dt)}</td>
          <td><b>${esc(r.org_name)}</b></td>
          <td><code>${esc(r.domain)}</code></td>
          <td><code>${esc(r.source_ip)}</code> <span class="badge ${r.is_authorized?'info':'warn'}">${esc(r.source_tag)}</span></td>
          <td class="nowrap"><b>${Number(r.count||0)}</b></td>
          <td class="nowrap"><span class="badge ${r.dkim==='pass'?'ok':'error'}">${esc(r.dkim)}</span>${r.dkim_domain?` <small class="muted">(${esc(r.dkim_domain)})</small>`:''}</td>
          <td class="nowrap"><span class="badge ${r.spf==='pass'?'ok':'error'}">${esc(r.spf)}</span>${r.spf_domain?` <small class="muted">(${esc(r.spf_domain)})</small>`:''}</td>
          <td class="nowrap"><span class="badge ${dm[0]}">${esc(dm[1])}</span></td>
        </tr>`;
      }).join(''):'<tr><td colspan="8" class="empty">所选时间范围内暂无 DMARC 聚合报表（配置 DNS `_dmarc` 的 `rua=` 后大厂每 24 小时会自动投递）</td></tr>';
    }finally{
      $('#btn-dmarc-sync').disabled=false;
    }
  }

  function fillConfig(c){
    $('#cfg-ipv4').checked=!!c.ipv4_only;
    $('#cfg-headers').checked=!!c.strip_internal_headers;
    $('#cfg-swift').checked=c.rewrite_swift_msgid!==false;
    $('#cfg-swift-domain').value=c.swift_msgid_domain||'qnns.de';
    $('#cfg-otp-enabled').checked=c.otp_rewrite_enabled!==false;
    $('#cfg-otp-domains').value=(c.otp_source_domains||['qnns.de']).join(', ');
    $('#cfg-otp-sender').value=c.otp_sender_email||'auth@qnns.de';
    $('#cfg-otp-keywords').value=(c.otp_subject_keywords||[]).join(', ');
    $('#cfg-daily-quota').value=c.daily_quota??500;
    $('#cfg-ratelimit').checked=!!c.rate_limit_enabled;
    $('#cfg-autosuppress').checked=!!c.auto_suppress_bounces;
    $('#cfg-turtle-domains').value=(c.turtle_domains||[]).join(', ');
    $('#cfg-turtle-conc').value=c.turtle_concurrency??1;
    $('#cfg-turtle-delay').value=c.turtle_rate_delay_sec??12;
    $('#cfg-polite-domains').value=(c.polite_domains||[]).join(', ');
    $('#cfg-polite-conc').value=c.polite_concurrency??2;
    $('#cfg-polite-delay').value=c.polite_rate_delay_sec??3;
    $('#cfg-relay-enabled').checked=!!c.relay_enabled;
    $('#cfg-relay-replyto').checked=c.relay_preserve_reply_to!==false;
    $('#cfg-relay-fallback').checked=c.relay_as_fallback!==false;
    $('#cfg-relay-mode').value=c.relay_mode||'domains';
    $('#cfg-relay-domains').value=(c.relay_domains||[]).join(', ');
    $('#cfg-relay-host').value=c.relay_host||'';
    $('#cfg-relay-port').value=c.relay_port||587;
    $('#cfg-relay-user').value=c.relay_user||'';
    $('#cfg-relay-pw').value=c.relay_password||'';
    $('#cfg-relay-from').value=c.relay_from||'';
    $('#cfg-relay-allowed-senders').value=(c.relay_allowed_sender_domains||[]).join(', ');
    $('#cfg-dmarc-rua').value=c.dmarc_rua_email||'dmarc@qnns.de';
  }

  function readConfigForm(){
    return {
      ipv4_only:$('#cfg-ipv4').checked,
      strip_internal_headers:$('#cfg-headers').checked,
      rewrite_swift_msgid:$('#cfg-swift').checked,
      swift_msgid_domain:$('#cfg-swift-domain').value.trim()||'qnns.de',
      otp_rewrite_enabled:$('#cfg-otp-enabled').checked,
      otp_source_domains:$('#cfg-otp-domains').value,
      otp_sender_email:$('#cfg-otp-sender').value.trim()||'auth@qnns.de',
      otp_subject_keywords:$('#cfg-otp-keywords').value,
      daily_quota:Number($('#cfg-daily-quota').value||500),
      rate_limit_enabled:$('#cfg-ratelimit').checked,
      auto_suppress_bounces:$('#cfg-autosuppress').checked,
      turtle_domains:$('#cfg-turtle-domains').value,
      turtle_concurrency:Number($('#cfg-turtle-conc').value||1),
      turtle_rate_delay_sec:Number($('#cfg-turtle-delay').value||0),
      polite_domains:$('#cfg-polite-domains').value,
      polite_concurrency:Number($('#cfg-polite-conc').value||2),
      polite_rate_delay_sec:Number($('#cfg-polite-delay').value||0),
      relay_enabled:$('#cfg-relay-enabled').checked,
      relay_preserve_reply_to:$('#cfg-relay-replyto').checked,
      relay_as_fallback:$('#cfg-relay-fallback').checked,
      relay_mode:$('#cfg-relay-mode').value,
      relay_domains:$('#cfg-relay-domains').value,
      relay_host:$('#cfg-relay-host').value.trim(),
      relay_port:Number($('#cfg-relay-port').value||587),
      relay_user:$('#cfg-relay-user').value.trim(),
      relay_password:$('#cfg-relay-pw').value,
      relay_from:$('#cfg-relay-from').value.trim(),
      relay_allowed_sender_domains:$('#cfg-relay-allowed-senders').value,
      dmarc_rua_email:$('#cfg-dmarc-rua').value.trim()||'dmarc@qnns.de'
    };
  }

  async function loadConfig(){
    const j=await api('deliverability/config');
    fillConfig(j.config||{});
  }

  async function loadSuppressions(){
    const q=$('#sup-search').value.trim();
    const j=await api('deliverability/suppressions?q='+encodeURIComponent(q));
    $('#st-suppressed').textContent=Number(j.total||0).toLocaleString();
    const items=j.items||[];
    $('#sup-rows').innerHTML=items.length?items.map(x=>`<tr>
      <td><b>${esc(x.email)}</b>${x.bounce_count>1?` <small class="muted">(${x.bounce_count}次)</small>`:''}<div style="margin-top:4px"><span class="badge ${x.source==='unsubscribe'?'warn':'info'}">${esc(srcLabels[x.source]||x.source)}</span></div></td>
      <td class="sup-reason">${esc(x.reason||'—')}</td>
      <td class="nowrap"><small>${esc(new Date((x.updated_at||0)*1000).toLocaleString())}</small></td>
      <td class="nowrap"><button type="button" class="danger small nowrap" data-unsuppress="${esc(x.email)}">移出解封</button></td>
    </tr>`).join(''):'<tr><td colspan="4" class="empty">当前没有被拦截的退信或退订地址</td></tr>';
  }

  $('#policy-form').onsubmit=async e=>{
    e.preventDefault();
    $('#btn-save-cfg').disabled=true;
    setStatus('正在写入 Postfix 策略并热重载发信护航引擎…');
    try{
      const j=await api('deliverability/config',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(readConfigForm())});
      fillConfig(j.config||{});
      setStatus('投递护航策略（含验证码发件转换与中继兜底）已生效并完成 Postfix 热更新','ok');
      await Promise.all([loadHealth(),loadDmarc(false)]);
    }catch(err){setStatus(err.message,'error')}
    finally{$('#btn-save-cfg').disabled=false}
  };

  $('#btn-test-relay').onclick=async()=>{
    $('#btn-test-relay').disabled=true;
    $('#relay-test-msg').textContent='正在握手测试…';
    $('#relay-test-msg').className='muted';
    try{
      const j=await api('deliverability/relay-test',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(readConfigForm())});
      $('#relay-test-msg').textContent=`连接成功 (${j.latency_ms} ms · ${j.tls?'TLS已加密':'明文'} · ${j.authenticated?'SASL认证通过':'免认证'})`;
      $('#relay-test-msg').className='ok';
    }catch(err){
      $('#relay-test-msg').textContent=err.message;
      $('#relay-test-msg').className='error';
    }finally{$('#btn-test-relay').disabled=false}
  };

  $('#btn-copy-dmarc').onclick=async()=>{
    const txt=$('#dmarc-rec-txt').textContent.trim();
    try{
      await navigator.clipboard.writeText(txt);
      const b=$('#btn-copy-dmarc');
      const old=b.textContent;
      b.textContent='已复制 ✓';
      setTimeout(()=>{b.textContent=old},1600);
    }catch(_){}
  };
  $('#btn-dmarc-sync').onclick=()=>loadDmarc(true).then(()=>setStatus('DMARC 聚合报表扫描完成','ok')).catch(e=>setStatus(e.message,'error'));
  $('#dmarc-days').onchange=()=>loadDmarc(false).catch(e=>setStatus(e.message,'error'));
  $('#dmarc-domain').onchange=()=>loadDmarc(false).catch(e=>setStatus(e.message,'error'));

  $('#sup-add-form').onsubmit=async e=>{
    e.preventDefault();
    try{
      await api('deliverability/suppressions',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({email:$('#sup-email').value.trim(),reason:$('#sup-reason').value.trim()})});
      $('#sup-email').value='';$('#sup-reason').value='';
      await loadSuppressions();
      setStatus('已加入退信熔断拦截名单并同步至 Postfix','ok');
    }catch(err){setStatus(err.message,'error')}
  };

  let supTimer=null;
  $('#sup-search').oninput=()=>{clearTimeout(supTimer);supTimer=setTimeout(()=>loadSuppressions().catch(()=>{}),220)};
  $('#btn-sup-refresh').onclick=()=>loadSuppressions().catch(e=>setStatus(e.message,'error'));
  $('#btn-dns-refresh').onclick=()=>loadHealth(true).catch(e=>setStatus(e.message,'error'));
  $('#sup-rows').onclick=async e=>{
    const b=e.target.closest('[data-unsuppress]');
    if(!b)return;
    const email=b.dataset.unsuppress;
    if(!confirm(`确定将 ${email} 从退信/退订熔断名单中移出并恢复发信吗？`))return;
    try{
      await api('deliverability/suppressions',{method:'DELETE',headers:{'Content-Type':'application/json'},body:JSON.stringify({emails:[email]})});
      await loadSuppressions();
      setStatus(`已解除对 ${email} 的拦截`,'ok');
    }catch(err){setStatus(err.message,'error')}
  };

  Promise.all([loadConfig(),loadSuppressions(),loadHealth(),loadDmarc(false)])
    .then(()=>setStatus('投递护航与 DMARC 监控引擎运行正常','ok'))
    .catch(err=>setStatus(err.message,'error'));
})();
</script></body></html>
"""


SENT_HTML = r"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>发送邮件查询</title>
<style>
:root{--ink:#17212b;--muted:#637381;--line:#d9e1e8;--accent:#1677a8;--danger:#b42318}*{box-sizing:border-box}body{margin:0;background:#f5f7f9;color:var(--ink);font:14px system-ui,sans-serif}header{padding:18px 24px;background:#27333e;color:#fff}header a{color:#d8edf7;text-decoration:none}h1{font-size:20px;margin:10px 0 0}main{max-width:1500px;margin:24px auto;padding:0 16px}.panel{background:#fff;border:1px solid var(--line);border-radius:6px;padding:18px;margin-bottom:16px}.fields{display:grid;grid-template-columns:repeat(3,minmax(160px,1fr));gap:12px}label{display:block;color:var(--muted);margin-bottom:6px}input,select{width:100%;padding:9px;border:1px solid #b9c7d2;border-radius:4px;font:inherit}button{padding:9px 14px;border:0;border-radius:4px;background:var(--accent);color:#fff;cursor:pointer}button.secondary{background:#64748b}button.danger{background:var(--danger)}button:disabled{opacity:.5;cursor:default}.toolbar{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin-top:16px}.toolbar input{width:auto}.muted{color:var(--muted)}.error{color:var(--danger)}.scroll{overflow:auto}table{width:100%;border-collapse:collapse}th,td{text-align:left;vertical-align:top;border-bottom:1px solid var(--line);padding:10px 8px;overflow-wrap:anywhere}th{white-space:nowrap;color:var(--muted)}td input,th input{width:auto}td button.link{background:none;color:var(--accent);padding:0;text-align:left;font:inherit}td small{display:block;margin-top:5px;color:var(--muted)}.empty{padding:30px;text-align:center;color:var(--muted)}dialog{width:min(1100px,95vw);max-height:92vh;border:1px solid var(--line);border-radius:8px;padding:20px}dialog::backdrop{background:#0006}.modal-head{display:flex;justify-content:space-between;gap:12px}.modal-head h2{margin:0;font-size:18px;overflow-wrap:anywhere}.message-frame{width:100%;height:52vh;border:1px solid var(--line);margin-top:16px}pre{white-space:pre-wrap;overflow-wrap:anywhere;max-height:52vh;overflow:auto;background:#f5f7f9;padding:14px}.hidden{display:none}.meta{overflow-wrap:anywhere;margin:12px 0;color:var(--muted)}@media(max-width:800px){.fields{grid-template-columns:1fr 1fr}main{margin:12px auto;padding:0 10px}}@media(max-width:480px){.fields{grid-template-columns:1fr}}
.keyword-search{display:grid;grid-template-columns:135px minmax(0,1fr);gap:8px}.query-progress{display:flex;align-items:center;gap:9px;flex-wrap:wrap;margin-top:12px;min-height:24px;font-size:12px;color:var(--accent)}.query-progress[hidden]{display:none}.query-progress progress{width:140px;max-width:40%;height:7px;accent-color:var(--accent)}.query-progress small{color:var(--muted)}@media(max-width:480px){.keyword-search{grid-template-columns:1fr}.query-progress progress{width:100px}}
</style></head><body><header><a href="../">← 邮件控制</a><h1>发送邮件查询</h1></header><main>
<section class="panel"><div class="fields"><div><label for="domain">发件域名</label><select id="domain"><option value="">全站所有域名</option></select></div><div><label for="prefix">发件前缀（配合域名）</label><input id="prefix" placeholder="例如 support"></div><div><label for="sender">完整发件邮箱</label><input id="sender" placeholder="例如 support@665321.xyz"></div><div><label for="recipient">收件人</label><input id="recipient" placeholder="输入收件人邮箱关键词"></div><div><label for="status-filter">投递状态</label><select id="status-filter"><option value="all">全部状态</option><option value="sent">已送达</option><option value="archived">已归档</option><option value="deferred">延迟重试</option><option value="bounced">退信失败</option><option value="suppressed">护航拦截</option></select></div><div><label for="query">关键词</label><div class="keyword-search"><select id="search-field" aria-label="关键词匹配范围"><option value="all">全部（含正文）</option><option value="subject">仅主题</option><option value="body">仅正文</option><option value="sender">仅发件人</option><option value="recipient">仅收件人</option></select><input id="query" placeholder="输入主题、正文或收件人关键词"></div></div><div><label for="date-from">开始日期</label><input id="date-from" type="date"></div><div><label for="date-to">结束日期</label><input id="date-to" type="date"></div><div><label for="has-attachments">附件筛选</label><select id="has-attachments"><option value="">全部邮件</option><option value="1">仅含附件</option><option value="0">不含附件</option></select></div></div><div class="toolbar"><button id="search">查询</button><button id="reset" class="secondary">重置</button><button id="refresh" class="secondary">刷新</button><label style="margin:0"><input id="auto" type="checkbox" checked><span id="auto-label">每 5 秒自动刷新</span></label></div><div id="query-progress" class="query-progress" role="status" aria-live="polite" hidden><progress id="query-progress-bar" aria-label="查询进行中"></progress><span id="query-progress-text">正在查询发件记录…</span><small id="query-progress-elapsed"></small></div><p class="muted">统一查看全站发出的所有邮件（含 SMTP、网页邮箱、v2board/外部系统、自定义发件、营销与发件 API），不限于本地 .Sent 文件夹；新发邮件自动完整归档正文与附件，并关联 Postfix 真实投递状态。</p></section>
<section class="panel" id="query-results" aria-busy="false"><div class="toolbar" style="margin-top:0"><button id="delete" class="danger" disabled>删除选中记录</button><span id="selection" class="muted">已选 0 封</span><span id="status" role="status" class="muted">正在加载…</span></div><div class="scroll"><table><thead><tr><th><input id="select-all" type="checkbox" aria-label="选择当前页全部记录"></th><th>发件邮箱</th><th>主题</th><th>收件人</th><th>投递路径 / 回执</th><th>发送时间</th><th>状态</th></tr></thead><tbody id="rows"></tbody></table></div><div class="toolbar"><button id="prev" class="secondary">上一页</button><span id="page"></span><button id="next" class="secondary">下一页</button><label style="margin:0">每页 <select id="limit" style="width:auto"><option>25</option><option selected>50</option><option>100</option></select> 封</label></div></section></main>
<dialog id="detail"><div class="modal-head"><h2 id="subject"></h2><button id="close" class="secondary">关闭</button></div><div id="meta" class="meta"></div><div class="toolbar"><button id="html-tab" class="flow-active-tab">HTML 正文</button><button id="text-tab" class="secondary">纯文本</button><button id="delete-one" class="danger">删除此记录</button></div><iframe id="html-view" class="message-frame" sandbox="allow-same-origin allow-popups allow-popups-to-escape-sandbox" referrerpolicy="no-referrer" title="邮件正文"></iframe><pre id="text-view" class="hidden"></pre><p id="attachments" class="muted"></p></dialog>
<script>
const $=s=>document.querySelector(s),esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const base=location.pathname.endsWith('/')?'../':'./';
let rows=[],offset=0,total=0,loading=false,filters={},current=null,detailVersion=0;
let queryRevision=0,pendingLoad=null,queryPromise=null,activeController=null,activeQueryKey='',refreshTimer=null,progressTimer=null,pageStopped=false;
const statusLabels={sent:'已送达',archived:'已归档',deferred:'延迟重试',bounced:'退信失败',suppressed:'护航拦截'};
async function api(path,options){const r=await fetch(base+'api/'+path,options);const j=await r.json().catch(()=>({error:r.statusText}));if(!r.ok)throw Error(j.error||r.statusText);return j}
function status(text,error=false){$('#status').textContent=text;$('#status').className=error?'error':'muted'}
function selected(){return [...document.querySelectorAll('[data-check]:checked')].map(x=>rows[Number(x.dataset.check)]).filter(Boolean)}
function updateSelection(){const n=selected().length;$('#selection').textContent=`已选 ${n} 封`;$('#delete').disabled=!n||loading;$('#select-all').checked=rows.length>0&&n===rows.length;$('#select-all').indeterminate=n>0&&n<rows.length}
function capture(){filters={domain:$('#domain').value,prefix:$('#prefix').value.trim(),sender:$('#sender').value.trim(),recipient:$('#recipient').value.trim(),status:$('#status-filter').value,q:$('#query').value.trim(),search_field:$('#search-field').value,date_from:$('#date-from').value,date_to:$('#date-to').value,has_attachments:$('#has-attachments').value};offset=0;updateAutoLabel()}
function refreshDelay(){return filters.q?15000:5000}
function updateAutoLabel(){$('#auto-label').textContent=`每 ${refreshDelay()/1000} 秒自动刷新`}
function canAutoRefresh(){return !pageStopped&&!document.hidden&&$('#auto').checked&&!selected().length&&(!$('#detail').open||$('#detail').classList.contains('flow-reader-detail'))}
function scheduleRefresh(){clearTimeout(refreshTimer);refreshTimer=null;if(pageStopped||document.hidden||!$('#auto').checked)return;refreshTimer=setTimeout(()=>{if(canAutoRefresh()&&!loading)load({automatic:true});else scheduleRefresh()},refreshDelay())}
function showQueryProgress(text){$('#query-progress').hidden=false;$('#query-progress-text').textContent=text}
function queryBusy(value){$('#query-results').setAttribute('aria-busy',String(value));$('#query-progress').hidden=!value;$('#search').textContent=value?'更新查询':'查询';$('#refresh').disabled=value;$('#prev').disabled=value||offset===0;$('#next').disabled=value||offset+rows.length>=total;$('#delete-one').disabled=value;updateSelection()}
function renderMessages(j,request){
 total=Number(j.total)||0;offset=request.offset;rows=j.messages||[];
 $('#rows').innerHTML=rows.length?rows.map((m,i)=>`<tr><td><input type="checkbox" data-check="${i}" aria-label="选择 ${esc(m.subject||'无主题')}"></td><td>${esc(m.sender||'—')}<small>${esc(statusLabels[m.delivery_status]||m.delivery_status)}${m.has_attachments?' · 含附件':''}${m.has_body?'':' · 仅回执'}</small></td><td><button class="link" data-view="${i}">${esc(m.subject||'(无主题)')}</button></td><td>${esc(m.recipients||'—')}</td><td>${esc(m.relay||'—')}${m.dsn||m.status_detail?`<small>${esc([m.dsn,m.status_detail].filter(Boolean).join(' · ').slice(0,80))}</small>`:''}</td><td>${esc(new Date(m.sent_at*1000).toLocaleString())}</td><td><span style="font-weight:600;color:${m.delivery_status==='bounced'?'var(--danger)':m.delivery_status==='deferred'?'#d97706':m.delivery_status==='suppressed'?'var(--accent)':'var(--ok,#2e7d60)'}">${esc(statusLabels[m.delivery_status]||m.delivery_status)}</span></td></tr>`).join(''):'<tr><td colspan="7" class="empty">没有符合条件的发件记录</td></tr>';
 $('#page').textContent=`${total?offset+1:0}–${offset+rows.length} / ${total} 封`;
 const ms=j.elapsed_ms!==undefined?` · 耗时 ${j.elapsed_ms} ms`:'';
 status(`共匹配 ${total} 封发件${ms} · 更新于 ${new Date().toLocaleTimeString()}`);
}
function load(options={}){
 if(pageStopped||(options.automatic&&!canAutoRefresh()))return Promise.resolve();
 if(options.automatic&&loading)return queryPromise||Promise.resolve();
 const request={filters:{...filters},offset,limit:Number($('#limit').value)||50,automatic:!!options.automatic};
 request.key=JSON.stringify([request.filters,request.offset,request.limit]);
 if(loading&&((!pendingLoad&&request.key===activeQueryKey)||pendingLoad?.key===request.key))return queryPromise;
 request.revision=++queryRevision;pendingLoad=request;
 if(loading){showQueryProgress('已接收新的筛选条件，当前查询结束后立即更新…');return queryPromise}
 queryPromise=runQueries();return queryPromise;
}
async function runQueries(){
 loading=true;clearTimeout(refreshTimer);queryBusy(true);
 try{
  while(pendingLoad&&!pageStopped){
   const request=pendingLoad;pendingLoad=null;activeQueryKey=request.key;const start=performance.now();
   showQueryProgress(request.automatic?'正在刷新发件记录…':'正在查询发件记录…');
   $('#query-progress-elapsed').textContent='';clearInterval(progressTimer);progressTimer=setInterval(()=>{$('#query-progress-elapsed').textContent=`已用 ${Math.floor((performance.now()-start)/1000)} 秒`},1000);
   activeController=new AbortController();
   try{
    const params=new URLSearchParams({...request.filters,offset:request.offset,limit:request.limit});
    const j=await api('sent/messages?'+params,{signal:activeController.signal,cache:'no-store'});
    if(request.revision!==queryRevision||pageStopped)continue;
    renderMessages(j,request);
   }catch(e){if(request.revision===queryRevision&&!pageStopped)status(`查询失败：${e.message}`,true)}
   finally{clearInterval(progressTimer);progressTimer=null;activeController=null;activeQueryKey=''}
  }
 }finally{loading=false;queryPromise=null;queryBusy(false);scheduleRefresh()}
}
async function remove(items){if(!items.length||loading)return;if(!confirm(`确定删除所选 ${items.length} 条发件归档记录？（仅清理发件查询归档，不会删除用户收件箱邮件）`))return;$('#delete').disabled=true;$('#delete-one').disabled=true;try{const j=await api('sent/messages',{method:'DELETE',headers:{'Content-Type':'application/json'},body:JSON.stringify({ids:items.map(x=>x.id)})});if(current&&j.deleted.includes(current.id))$('#detail').close();await load();status(`已删除 ${j.deleted.length} 条记录`)}catch(e){status(e.message,true)}finally{updateSelection();$('#delete-one').disabled=loading}}
async function view(m){const version=++detailVersion;try{const j=await api('sent/message?id='+encodeURIComponent(m.id));if(version!==detailVersion)return;current=m;const v=j.message;$('#subject').textContent=v.subject||'(无主题)';const stText=statusLabels[j.delivery_status]||j.delivery_status;$('#meta').textContent=`发件人：${v.from||j.sender} | 收件人：${v.to||j.recipients}${v.cc?' | 抄送：'+v.cc:''} | ${v.date} | 状态：${stText}${j.queue_id?' | 队列：'+j.queue_id:''}${j.dsn?' | DSN：'+j.dsn:''}${j.relay?' | 中继：'+j.relay:''}${j.status_detail?' | 回执：'+j.status_detail:''}`;if(j.has_body){MailViewer.show($('#html-view'),v,base+'api/sent/body?id='+encodeURIComponent(m.id));MailViewer.attachments($('#attachments'),v,base+'api/sent/attachment?',{id:m.id});$('#html-view').classList.remove('hidden');$('#text-view').classList.add('hidden');$('#html-tab').classList.add('flow-active-tab');$('#text-tab').classList.remove('flow-active-tab')}else{MailViewer.clear($('#html-view'));$('#attachments').textContent='无附件';$('#html-view').classList.add('hidden');$('#text-view').classList.remove('hidden');$('#text-tab').classList.add('flow-active-tab');$('#html-tab').classList.remove('flow-active-tab')}$('#text-view').textContent=v.text||'(无纯文本正文)';if(!$('#detail').open)$('#detail').showModal()}catch(e){status(e.message,true)}}
$('#rows').onclick=e=>{const b=e.target.closest('[data-view]');if(b)view(rows[Number(b.dataset.view)])};$('#rows').onchange=updateSelection;$('#select-all').onchange=()=>{document.querySelectorAll('[data-check]').forEach(x=>x.checked=$('#select-all').checked);updateSelection()};$('#delete').onclick=()=>remove(selected());$('#delete-one').onclick=()=>remove(current?[current]:[]);$('#close').onclick=()=>{detailVersion++;current=null;$('#detail').close()};$('#detail').addEventListener('cancel',()=>{detailVersion++;current=null});$('#detail').addEventListener('close',()=>{if(!$('#detail').open){detailVersion++;current=null}});$('#html-tab').onclick=()=>{$('#html-view').classList.remove('hidden');$('#text-view').classList.add('hidden');$('#html-tab').classList.add('flow-active-tab');$('#text-tab').classList.remove('flow-active-tab')};$('#text-tab').onclick=()=>{$('#text-view').classList.remove('hidden');$('#html-view').classList.add('hidden');$('#text-tab').classList.add('flow-active-tab');$('#html-tab').classList.remove('flow-active-tab')};
function submitFilters(){capture();return load()}
$('#search').onclick=submitFilters;$('#refresh').onclick=submitFilters;$('#reset').onclick=()=>{['domain','prefix','sender','recipient','query','date-from','date-to','has-attachments'].forEach(id=>$('#'+id).value='');$('#status-filter').value='all';$('#search-field').value='all';submitFilters()};$('#prev').onclick=()=>{offset=Math.max(0,offset-Number($('#limit').value));load()};$('#next').onclick=()=>{offset+=Number($('#limit').value);load()};$('#limit').onchange=()=>{offset=0;load()};['domain','status-filter','search-field','date-from','date-to','has-attachments'].forEach(id=>$('#'+id).onchange=submitFilters);['prefix','sender','recipient','query'].forEach(id=>$('#'+id).onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();submitFilters()}});
$('#auto').onchange=scheduleRefresh;
document.addEventListener('visibilitychange',()=>{clearTimeout(refreshTimer);if(!document.hidden)scheduleRefresh()});
window.addEventListener('pagehide',()=>{pageStopped=true;pendingLoad=null;queryRevision++;clearTimeout(refreshTimer);clearInterval(progressTimer);activeController?.abort()});
capture();load();
api('domains').then(j=>{const domain=$('#domain').value;$('#domain').innerHTML='<option value="">全站所有域名</option>'+j.domains.map(d=>`<option value="${esc(d.name)}">${esc(d.name)}</option>`).join('');$('#domain').value=domain}).catch(()=>{});
</script></body></html>
"""


CUSTOM_SEND_HTML = r"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>自定义发件</title><style>
:root{--ink:#17212b;--muted:#637381;--line:#d9e1e8;--accent:#1677a8;--danger:#b42318}*{box-sizing:border-box}body{margin:0;background:#f5f7f9;color:var(--ink);font:14px system-ui,sans-serif}header{padding:18px 24px;background:#27333e;color:white}header a{color:#d8edf7;text-decoration:none}h1{font-size:20px;margin:10px 0 0}main{max-width:1100px;margin:24px auto;padding:0 16px}.panel{padding:20px;background:white;border:1px solid var(--line);border-radius:6px}.fields{display:grid;grid-template-columns:1fr 1fr;gap:14px}.wide{grid-column:1/-1}label{display:block;color:var(--muted);margin-bottom:6px}input,select,textarea{width:100%;padding:9px;border:1px solid #b9c7d2;border-radius:4px;font:inherit}textarea{resize:vertical;min-height:220px}button{padding:10px 16px;border:0;border-radius:4px;background:var(--accent);color:white;cursor:pointer}button.secondary{background:#64748b}button:disabled{opacity:.5;cursor:default}.toolbar{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin-top:18px}.muted{color:var(--muted)}.error{color:var(--danger)}.ok{color:#087443}.sender{padding:12px;background:#edf6fa;border-radius:4px;overflow-wrap:anywhere;margin:14px 0}.result{white-space:pre-wrap;overflow-wrap:anywhere;padding:12px;background:#f5f7f9;border-radius:4px;display:none}.result.visible{display:block}.hint{margin-top:6px;font-size:12px;color:var(--muted)}@media(max-width:600px){.fields{grid-template-columns:1fr}.wide{grid-column:auto}main{margin:12px auto;padding:0 10px}}
</style></head><body><header><a href="../">← 邮件控制</a><h1>自定义发件</h1></header><main><section class="panel"><p class="muted">填写任意合法邮箱前缀，并选择本站已有域名，无需先创建该发件邮箱。</p><form id="compose"><div class="fields"><div><label for="prefix">发件邮箱前缀</label><input id="prefix" required maxlength="64" placeholder="例如 1、support、notice"></div><div><label for="domain">发件域名</label><select id="domain" required></select></div></div><div id="sender" class="sender">正在加载域名…</div><div class="fields"><div><label for="from-name">发件人显示名称</label><input id="from-name" maxlength="160" placeholder="可选"></div><div><label for="reply-to">回复地址</label><input id="reply-to" type="email" placeholder="可选：填写能收件的邮箱"><div class="hint">未创建的发件地址可能无法接收回复，可指定现有邮箱作为回复地址。</div></div><div class="wide"><label for="to">收件人</label><input id="to" placeholder="多个地址用逗号或分号分隔"></div><div><label for="cc">抄送</label><input id="cc" placeholder="可选"></div><div><label for="bcc">密送</label><input id="bcc" placeholder="可选"></div><div class="wide"><label for="subject">主题</label><input id="subject" maxlength="500"></div><div class="wide"><label for="format">正文格式</label><div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap"><select id="format" style="width:auto"><option value="text">纯文本</option><option value="html">HTML</option></select><span id="html-tools" style="display:none;gap:6px;flex-wrap:wrap"><button id="btn-fmt-html" type="button" class="secondary" style="padding:6px 10px;font-size:12px">✨ 美化 HTML</button><button id="btn-min-html" type="button" class="secondary" style="padding:6px 10px;font-size:12px">🗜 压缩单行</button><button id="btn-pv-html" type="button" class="secondary" style="padding:6px 10px;font-size:12px">👁 实时预览</button></span></div></div><div class="wide"><label for="body">正文</label><textarea id="body" placeholder="填写邮件正文" style="white-space:pre-wrap;overflow-wrap:anywhere"></textarea><iframe id="html-pv-frame" sandbox="" referrerpolicy="no-referrer" style="display:none;width:100%;height:340px;margin-top:10px;border:1px solid #d9e1e8;border-radius:6px;background:#fff" title="HTML 邮件预览"></iframe></div><div class="wide"><label for="files">附件</label><input id="files" type="file" multiple><div id="file-summary" class="hint">正在读取全站附件限制…</div></div></div><div class="toolbar"><button id="send" type="submit" disabled>发送邮件</button><button id="preview" type="button" class="secondary" disabled>检查发送内容</button><button id="clear" type="button" class="secondary">清空内容</button></div></form><p id="status" class="muted" role="status">正在加载…</p><div id="result" class="result"></div></section></main><script>
const $=s=>document.querySelector(s),base=location.pathname.endsWith('/')?'../':'./';let busy=false,ready=false;
async function api(path,options){const r=await fetch(base+'api/'+path,options);const j=await r.json().catch(()=>({error:r.statusText}));if(!r.ok)throw Error(j.error||r.statusText);return j}
function status(s,type='muted'){$('#status').textContent=s;$('#status').className=type}
function updateSender(){$('#sender').textContent=($('#prefix').value.trim()||'前缀')+'@'+($('#domain').value||'域名')}
function busyState(value){busy=value;$('#send').disabled=value||!ready;$('#preview').disabled=value||!ready;$('#clear').disabled=value;document.querySelectorAll('#compose input,#compose select,#compose textarea').forEach(x=>x.disabled=value)}
function attachment(file,report){return new Promise((resolve,reject)=>{const reader=new FileReader();reader.onerror=()=>reject(Error('附件读取失败：'+file.name));reader.onprogress=e=>report(e.loaded);reader.onload=()=>{report(file.size);resolve({filename:file.name,content_type:file.type||'application/octet-stream',data_base64:String(reader.result).split(',')[1]})};reader.readAsDataURL(file)})}
async function payload(dryRun){const prefix=$('#prefix').value.trim(),domain=$('#domain').value;if(!prefix||!domain)throw Error('请填写邮箱前缀并选择域名');if(![$('#to').value,$('#cc').value,$('#bcc').value].some(x=>x.trim()))throw Error('请至少填写一个收件人、抄送人或密送人');const files=[...$('#files').files];await MailUpload.ready;const limits=MailUpload.validate(files),loaded=files.map(()=>0);if(files.length)MailUpload.reading(0,limits.bytes);return {prefix,domain,from_name:$('#from-name').value,reply_to:$('#reply-to').value,to:$('#to').value,cc:$('#cc').value,bcc:$('#bcc').value,subject:$('#subject').value,[$('#format').value]:$('#body').value,dry_run:dryRun,attachments:await Promise.all(files.map((file,index)=>attachment(file,n=>{loaded[index]=n;MailUpload.reading(loaded.reduce((sum,value)=>sum+value,0),limits.bytes)})))}}
async function submit(dryRun){if(busy)return;busyState(true);status('正在准备邮件与本地附件…');try{const data=await payload(dryRun);status(dryRun?'正在上传并检查…':'正在上传邮件…');const j=await MailUpload.send(base+'api/custom-send',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});status(dryRun?'内容检查通过，尚未发送。':'邮件已提交到邮件服务器。','ok');$('#result').classList.add('visible');$('#result').textContent=[`发件人：${j.from}`,`收件人：${j.to.join('、')||'无'}`,`抄送：${j.cc.join('、')||'无'}`,`密送：${j.bcc.join('、')||'无'}`,`主题：${j.subject||'(无主题)'}`,dryRun?`附件：${j.attachments.length} 个`:`附件：${j.attachments} 个`,j.message_id?'邮件编号：'+j.message_id:''].filter(Boolean).join('\n')}catch(e){status(e.message,'error')}finally{busyState(false)}}
$('#compose').onsubmit=e=>{e.preventDefault();submit(false)};$('#preview').onclick=()=>submit(true);$('#prefix').oninput=updateSender;$('#domain').onchange=updateSender;$('#files').onchange=async()=>{const files=[...$('#files').files];if(!files.length){$('#file-summary').textContent=MailUpload.hint();return}try{await MailUpload.ready;MailUpload.validate(files);$('#file-summary').textContent=files.map(f=>`${f.name} (${Math.ceil(f.size/1024)} KB)`).join('、');$('#file-summary').className='hint'}catch(e){$('#file-summary').textContent=e.message;$('#file-summary').className='hint error'}};$('#clear').onclick=()=>{const domain=$('#domain').value;$('#compose').reset();$('#domain').value=domain;$('#result').classList.remove('visible');$('#html-tools').style.display='none';$('#html-pv-frame').style.display='none';$('#file-summary').textContent=MailUpload.hint();MailUpload.reset();updateSender();status('内容已清空')};
function syncHtmlTools(){const isH=$('#format').value==='html';$('#html-tools').style.display=isH?'inline-flex':'none';$('#body').style.fontFamily=isH?'ui-monospace,Consolas,monospace':'';if(!isH)$('#html-pv-frame').style.display='none'}
function prettyHtml(s){const V=new Set(['area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr']);const tks=String(s||'').replace(/\r\n/g,'\n').trim().match(/<!--[\s\S]*?-->|<!DOCTYPE[^>]*>|<\/?[a-zA-Z][^>]*>|[^<]+/g)||[];const out=[];let ind=0;for(let i=0;i<tks.length;i++){const tr=tks[i].trim();if(!tr)continue;if(/^<!DOCTYPE|^<!--/i.test(tr)){out.push('  '.repeat(ind)+tr);continue}if(/^<\//.test(tr)){ind=Math.max(0,ind-1);out.push('  '.repeat(ind)+tr);continue}const om=tr.match(/^<([a-zA-Z0-9:-]+)(?:\s[^>]*)?(\/?)>$/);if(om){const tg=om[1].toLowerCase();if(om[2]||V.has(tg)){out.push('  '.repeat(ind)+tr);continue}const t1=(tks[i+1]||'').trim(),t2=(tks[i+2]||'').trim();if(t1&&!t1.startsWith('<')&&t2.toLowerCase()===`</${tg}>`&&t1.length<=90){out.push('  '.repeat(ind)+tr+t1+t2);i+=2;continue}out.push('  '.repeat(ind)+tr);ind++;continue}out.push('  '.repeat(ind)+tr.replace(/\s+/g,' '))}return out.join('\n')}
$('#format').onchange=syncHtmlTools;
$('#btn-fmt-html').onclick=()=>{$('#body').value=prettyHtml($('#body').value);if($('#html-pv-frame').style.display!=='none')$('#html-pv-frame').srcdoc=$('#body').value;status('HTML 已一键美化缩进','ok')};
$('#btn-min-html').onclick=()=>{$('#body').value=$('#body').value.replace(/<!--[\s\S]*?-->/g,'').replace(/>\s+</g,'><').replace(/\s{2,}/g,' ').trim();if($('#html-pv-frame').style.display!=='none')$('#html-pv-frame').srcdoc=$('#body').value;status('HTML 已压缩为单行','ok')};
$('#btn-pv-html').onclick=()=>{const f=$('#html-pv-frame'),show=f.style.display==='none';f.style.display=show?'block':'none';if(show)f.srcdoc=$('#body').value};
$('#body').addEventListener('input',()=>{if($('#html-pv-frame').style.display!=='none')$('#html-pv-frame').srcdoc=$('#body').value});
MailUpload.ready.then(()=>{$('#file-summary').textContent=MailUpload.hint()}).catch(e=>status(e.message,'error'));
api('domains').then(j=>{$('#domain').replaceChildren(...j.domains.map(d=>new Option(d.name,d.name)));ready=j.domains.length>0;updateSender();busyState(false);status(ready?'可以发送':'本站尚未配置发件域名',ready?'muted':'error');try{const raw=localStorage.getItem('mc_notes_compose_handoff');if(raw){localStorage.removeItem('mc_notes_compose_handoff');const h=JSON.parse(raw);if(h&&h.html){$('#format').value='html';syncHtmlTools();if(h.subject)$('#subject').value=h.subject;$('#body').value=h.html;const f=$('#html-pv-frame');f.style.display='block';f.srcdoc=h.html;status('已从云笔记自动载入 HTML 模板，请填写发件前缀与收件人后发送','ok')}}}catch(_){}}).catch(e=>status(e.message,'error'));
</script></body></html>
"""


GLOBAL_HTML = r"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>全局邮件查询</title>
<style>
:root{--ink:#17212b;--muted:#637381;--line:#d9e1e8;--accent:#1677a8;--danger:#b42318}*{box-sizing:border-box}body{margin:0;background:#f5f7f9;color:var(--ink);font:14px system-ui,sans-serif}header{padding:18px 24px;background:#27333e;color:#fff}header a{color:#d8edf7;text-decoration:none}h1{font-size:20px;margin:10px 0 0}main{max-width:1500px;margin:24px auto;padding:0 16px}.panel{background:#fff;border:1px solid var(--line);border-radius:6px;padding:18px;margin-bottom:16px}.fields{display:grid;grid-template-columns:repeat(3,minmax(160px,1fr));gap:12px}label{display:block;color:var(--muted);margin-bottom:6px}input,select{width:100%;padding:9px;border:1px solid #b9c7d2;border-radius:4px;font:inherit}button{padding:9px 14px;border:0;border-radius:4px;background:var(--accent);color:#fff;cursor:pointer}button.secondary{background:#64748b}button.danger{background:var(--danger)}button:disabled{opacity:.5;cursor:default}.toolbar{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin-top:16px}.toolbar input{width:auto}.muted{color:var(--muted)}.error{color:var(--danger)}.scroll{overflow:auto}table{width:100%;border-collapse:collapse}th,td{text-align:left;vertical-align:top;border-bottom:1px solid var(--line);padding:10px 8px;overflow-wrap:anywhere}th{white-space:nowrap;color:var(--muted)}td input,th input{width:auto}td button.link{background:none;color:var(--accent);padding:0;text-align:left;font:inherit}tr.unread td{background:#f1f8fc}td small{display:block;margin-top:5px;color:var(--muted)}.empty{padding:30px;text-align:center;color:var(--muted)}dialog{width:min(1100px,95vw);max-height:92vh;border:1px solid var(--line);border-radius:8px;padding:20px}dialog::backdrop{background:#0006}.modal-head{display:flex;justify-content:space-between;gap:12px}.modal-head h2{margin:0;font-size:18px;overflow-wrap:anywhere}.message-frame{width:100%;height:52vh;border:1px solid var(--line);margin-top:16px}pre{white-space:pre-wrap;overflow-wrap:anywhere;max-height:52vh;overflow:auto;background:#f5f7f9;padding:14px}.hidden{display:none}.meta{overflow-wrap:anywhere;margin:12px 0;color:var(--muted)}@media(max-width:800px){.fields{grid-template-columns:1fr 1fr}main{margin:12px auto;padding:0 10px}}@media(max-width:480px){.fields{grid-template-columns:1fr}}
.keyword-search{display:grid;grid-template-columns:135px minmax(0,1fr);gap:8px}.query-progress{display:flex;align-items:center;gap:9px;flex-wrap:wrap;margin-top:12px;min-height:24px;font-size:12px;color:var(--accent)}.query-progress[hidden]{display:none}.query-progress progress{width:140px;max-width:40%;height:7px;accent-color:var(--accent)}.query-progress small{color:var(--muted)}@media(max-width:480px){.keyword-search{grid-template-columns:1fr}.query-progress progress{width:100px}}
</style></head><body><header><a href="../">← 邮件控制</a><h1>全局邮件查询</h1></header><main>
<section class="panel"><div class="fields"><div><label for="domain">精确域名</label><select id="domain"><option value="">全站所有域名</option></select></div><div><label for="prefix">精确邮箱前缀（配合域名）</label><input id="prefix" placeholder="例如 support，不会匹配 support1"></div><div><label for="mailbox">完整邮箱地址（精确查询）</label><input id="mailbox" placeholder="例如 support@99765.my.id"></div><div><label for="scope">邮件范围</label><select id="scope"><option value="all">全部邮件</option><option value="unread">仅未读邮件</option></select></div><div><label for="folder">文件夹</label><select id="folder"><option value="">全部文件夹</option></select></div><div><label for="query">关键词</label><div class="keyword-search"><select id="search-field" aria-label="关键词匹配范围"><option value="all">全部（含正文）</option><option value="subject">仅主题</option><option value="body">仅正文</option><option value="from">仅发件人</option><option value="to">仅收件人</option></select><input id="query" placeholder="输入主题或正文关键词"></div></div><div><label for="date-from">开始日期</label><input id="date-from" type="date"></div><div><label for="date-to">结束日期</label><input id="date-to" type="date"></div><div><label for="has-attachments">附件筛选</label><select id="has-attachments"><option value="">全部邮件</option><option value="1">仅含附件</option><option value="0">不含附件</option></select></div></div><div class="toolbar"><button id="search">查询</button><button id="reset" class="secondary">重置</button><button id="refresh" class="secondary">刷新</button><label style="margin:0"><input id="dedup" type="checkbox" checked><span>合并重复邮件</span></label><label style="margin:0"><input id="auto" type="checkbox" checked><span id="auto-label">每 5 秒自动刷新</span></label></div><div id="query-progress" class="query-progress" role="status" aria-live="polite" hidden><progress id="query-progress-bar" aria-label="查询进行中"></progress><span id="query-progress-text">正在查询邮件…</span><small id="query-progress-elapsed"></small></div><p class="muted">统一查看全站已投递的邮件，包含收件箱和其他文件夹。选择域名可查询该域名下所有邮箱；前缀与域名组合可定位一个邮箱。关键词可选择仅主题、仅正文或全部字段；无关键词每 5 秒刷新，关键词查询每 15 秒刷新，后台页暂停。</p></section>
<section class="panel" id="query-results" aria-busy="false"><div class="toolbar" style="margin-top:0"><button id="delete" class="danger" disabled>删除选中邮件</button><button id="clean-bounces" class="danger" type="button">一键清理系统退信</button><span id="selection" class="muted">已选 0 封</span><span id="status" role="status" class="muted">正在加载…</span></div><div class="scroll"><table><thead><tr><th><input id="select-all" type="checkbox" aria-label="选择当前页全部邮件"></th><th>所属邮箱</th><th>主题</th><th>发件人</th><th>收件人</th><th>入站时间</th><th>文件夹</th></tr></thead><tbody id="rows"></tbody></table></div><div class="toolbar"><button id="prev" class="secondary">上一页</button><span id="page"></span><button id="next" class="secondary">下一页</button><label style="margin:0">每页 <select id="limit" style="width:auto"><option>25</option><option selected>50</option><option>100</option></select> 封</label></div></section></main>
<dialog id="detail"><div class="modal-head"><h2 id="subject"></h2><button id="close" class="secondary">关闭</button></div><div id="meta" class="meta"></div><div class="toolbar"><button id="html-tab" class="flow-active-tab">HTML 正文</button><button id="text-tab" class="secondary">纯文本</button><button id="detail-block" class="danger">拉黑发件人</button><button id="detail-allow" class="secondary">加入白名单</button><button id="detail-release" class="secondary hidden">放行到收件箱</button><button id="delete-one" class="danger">删除此邮件</button></div><iframe id="html-view" class="message-frame" sandbox="allow-same-origin allow-popups allow-popups-to-escape-sandbox" referrerpolicy="no-referrer" title="邮件正文"></iframe><pre id="text-view" class="hidden"></pre><p id="attachments" class="muted"></p></dialog>
<script>
const $=s=>document.querySelector(s),esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const base=location.pathname.endsWith('/')?'../':'./';
let rows=[],offset=0,total=0,loading=false,filters={},current=null,detailVersion=0;
let queryRevision=0,pendingLoad=null,queryPromise=null,activeController=null,activeQueryKey='',refreshTimer=null,progressTimer=null,pageStopped=false;
const fieldLabels={all:'全部字段（含正文）',subject:'主题',body:'正文',from:'发件人',to:'收件人'};
async function api(path,options){const r=await fetch(base+'api/'+path,options);const j=await r.json().catch(()=>({error:r.statusText}));if(!r.ok)throw Error(j.error||r.statusText);return j}
function status(text,error=false){$('#status').textContent=text;$('#status').className=error?'error':'muted'}
function selected(){return [...document.querySelectorAll('[data-check]:checked')].map(x=>rows[Number(x.dataset.check)]).filter(Boolean)}
function updateSelection(){const n=selected().length;$('#selection').textContent=`已选 ${n} 封`;$('#delete').disabled=!n||loading;$('#select-all').checked=rows.length>0&&n===rows.length;$('#select-all').indeterminate=n>0&&n<rows.length}
function capture(){filters={domain:$('#domain').value,prefix:$('#prefix').value.trim(),mailbox:$('#mailbox').value.trim(),scope:$('#scope').value,folder:$('#folder').value,q:$('#query').value.trim(),search_field:$('#search-field').value,date_from:$('#date-from').value,date_to:$('#date-to').value,has_attachments:$('#has-attachments').value,dedup:$('#dedup').checked?'1':'0'};offset=0;updateAutoLabel()}
function refreshDelay(){return filters.q?15000:5000}
function updateAutoLabel(){$('#auto-label').textContent=`每 ${refreshDelay()/1000} 秒自动刷新`}
function canAutoRefresh(){return !pageStopped&&!document.hidden&&$('#auto').checked&&!selected().length&&(!$('#detail').open||$('#detail').classList.contains('flow-reader-detail'))}
function scheduleRefresh(){clearTimeout(refreshTimer);refreshTimer=null;if(pageStopped||document.hidden||!$('#auto').checked)return;refreshTimer=setTimeout(()=>{if(canAutoRefresh()&&!loading)load({automatic:true});else scheduleRefresh()},refreshDelay())}
function showQueryProgress(text){$('#query-progress').hidden=false;$('#query-progress-text').textContent=text}
function queryBusy(value){$('#query-results').setAttribute('aria-busy',String(value));$('#query-progress').hidden=!value;$('#search').textContent=value?'更新查询':'查询';$('#search').setAttribute('aria-busy',String(value));$('#refresh').disabled=value;$('#prev').disabled=value||offset===0;$('#next').disabled=value||offset+rows.length>=total;$('#delete-one').disabled=value;updateSelection()}
function renderMessages(j,request){
 total=Number(j.total)||0;offset=request.offset;rows=j.messages||[];
 $('#rows').innerHTML=rows.length?rows.map((m,i)=>`<tr class="${m.unread?'unread':''}"><td><input type="checkbox" data-check="${i}" aria-label="选择 ${esc(m.subject||'无主题')}"></td><td>${esc(m.mailbox)}<small>${m.unread?'未读':'已读'}${m.has_attachments?' · 含附件':''}${m.dup_count>1?` · 含 ${m.dup_count} 份副本`:''}</small></td><td><button class="link" data-view="${i}">${esc(m.subject||'(无主题)')}</button></td><td>${esc(m.from)}</td><td>${esc(m.to)}</td><td>${esc(new Date(m.received_at*1000).toLocaleString())}</td><td>${esc(m.folder)}</td></tr>`).join(''):'<tr><td colspan="7" class="empty">没有符合条件的邮件</td></tr>';
 const folder=$('#folder').value,folders=j.folders||[];$('#folder').innerHTML='<option value="">全部文件夹</option>'+folders.map(f=>`<option value="${esc(f)}">${esc(f)}</option>`).join('');if(folder&&!folders.includes(folder))$('#folder').add(new Option(folder,folder));$('#folder').value=folder;
 $('#page').textContent=`${total?offset+1:0}–${offset+rows.length} / ${total} 封`;
 const ms=j.elapsed_ms!==undefined?` · 耗时 ${j.elapsed_ms} ms`:'';
 status(`已查 ${j.mailboxes} 个邮箱 · 匹配 ${total} 封${ms} · 更新于 ${new Date().toLocaleTimeString()}`);
}
function load(options={}){
 if(pageStopped||(options.automatic&&!canAutoRefresh()))return Promise.resolve();
 if(options.automatic&&loading)return queryPromise||Promise.resolve();
 const request={filters:{...filters},offset,limit:Number($('#limit').value)||50,automatic:!!options.automatic};
 request.key=JSON.stringify([request.filters,request.offset,request.limit]);
 if(loading&&((!pendingLoad&&request.key===activeQueryKey)||pendingLoad?.key===request.key))return queryPromise;
 request.revision=++queryRevision;
 pendingLoad=request;
 if(loading){showQueryProgress('已接收新的筛选条件，当前查询结束后立即更新…');return queryPromise}
 queryPromise=runQueries();return queryPromise;
}
async function runQueries(){
 loading=true;clearTimeout(refreshTimer);queryBusy(true);
 try{
  while(pendingLoad&&!pageStopped){
   const request=pendingLoad;pendingLoad=null;activeQueryKey=request.key;const start=performance.now();
   showQueryProgress(request.automatic?'正在刷新邮件列表…':request.filters.q?`正在按${fieldLabels[request.filters.search_field]||'关键词'}查询邮件…`:'正在查询邮件列表…');
   $('#query-progress-elapsed').textContent='';clearInterval(progressTimer);progressTimer=setInterval(()=>{$('#query-progress-elapsed').textContent=`已用 ${Math.floor((performance.now()-start)/1000)} 秒`},1000);
   activeController=new AbortController();let timedOut=false;
   const timeout=setTimeout(()=>{timedOut=true;activeController?.abort()},90000);
   try{
    const params=new URLSearchParams({...request.filters,offset:request.offset,limit:request.limit});
    const j=await api('global/messages?'+params,{signal:activeController.signal,cache:'no-store'});
    if(request.revision!==queryRevision||pageStopped)continue;
    const count=Number(j.total)||0;
    if(request.offset>=count&&request.offset>0){offset=Math.max(0,Math.floor(Math.max(0,count-1)/request.limit)*request.limit);pendingLoad={...request,offset};continue}
    renderMessages(j,request);
   }catch(e){
    if(request.revision===queryRevision&&!pageStopped)status(timedOut?'查询超时，已保留上次结果；请缩小域名或邮箱范围后重试。':`查询失败，已保留上次结果：${e.message}`,true);
   }finally{clearTimeout(timeout);clearInterval(progressTimer);progressTimer=null;activeController=null;activeQueryKey=''}
  }
 }finally{loading=false;queryPromise=null;queryBusy(false);scheduleRefresh()}
}
function identity(m){return {mailbox:m.mailbox,id:m.id,folder:m.folder}}
function expandCopies(items){if(!$('#dedup').checked)return items.map(identity);const seen=new Set(),out=[];items.forEach(m=>{const list=Array.isArray(m.copies)&&m.copies.length?m.copies:[identity(m)];list.forEach(c=>{const k=`${c.mailbox}\0${c.id}\0${c.folder}`;if(!seen.has(k)){seen.add(k);out.push({mailbox:c.mailbox,id:c.id,folder:c.folder})}})});return out}
async function remove(items){if(!items.length||loading)return;const targets=expandCopies(items);const tip=targets.length>items.length?`确定永久删除所选 ${items.length} 封邮件（共 ${targets.length} 份重复副本）？此操作不可恢复。`:`确定永久删除所选 ${items.length} 封邮件？邮件将从对应邮箱中删除，此操作不可恢复。`;if(!confirm(tip))return;$('#delete').disabled=true;$('#delete-one').disabled=true;try{const j=await api('global/messages',{method:'DELETE',headers:{'Content-Type':'application/json'},body:JSON.stringify({messages:targets})});if(current&&j.deleted.some(x=>x.mailbox===current.mailbox&&x.id===current.id&&x.folder===current.folder))$('#detail').close();await load();status(`已删除 ${j.deleted.length} 份邮件${j.errors.length?'；'+j.errors.map(x=>x.error).join('；'):''}`,!!j.errors.length)}catch(e){status(e.message,true)}finally{updateSelection();$('#delete-one').disabled=loading}}
async function view(m){const version=++detailVersion;try{const j=await api('global/message?'+new URLSearchParams(identity(m)));if(version!==detailVersion)return;current={...m,from_addr:j.message.from};const v=j.message;$('#subject').textContent=v.subject||'(无主题)';const copyText=Array.isArray(m.copies)&&m.copies.length>1?` | 副本(${m.copies.length})：`+m.copies.map(c=>`${c.mailbox}[${c.folder}]`).join('、'):'';$('#meta').textContent=`所属邮箱：${m.mailbox} | 发件人：${v.from} | 收件人：${v.to}${v.cc?' | 抄送：'+v.cc:''} | ${v.date}${copyText}`;MailViewer.show($('#html-view'),v,base+'api/body?'+new URLSearchParams(identity(m)));MailViewer.attachments($('#attachments'),v,base+'api/attachment?',identity(m));$('#text-view').textContent=v.text||'(无纯文本正文)';$('#html-view').classList.remove('hidden');$('#text-view').classList.add('hidden');$('#html-tab').classList.add('flow-active-tab');$('#text-tab').classList.remove('flow-active-tab');const isJunk=/^(?:\.Junk|\.Spam|\.Quarantine|Junk|Spam|Quarantine)$/i.test(m.folder||'');$('#detail-release').classList.toggle('hidden',!isJunk);if(!$('#detail').open)$('#detail').showModal()}catch(e){status(e.message,true)}}
async function addListFromDetail(kind){const addr=(current?.from_addr||'').match(/[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}/i);if(!addr){status('当前邮件没有可识别的发件人地址',true);return}try{await api('lists',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({list:kind,entry:addr[0]})});status(kind==='blacklist'?`已将 ${addr[0]} 加入黑名单`:`已将 ${addr[0]} 加入白名单`)}catch(e){status(e.message,true)}}
async function releaseFromDetail(){if(!current)return;try{let targetPath=current.path||'';if(!targetPath&&Array.isArray(current.copies)){const hit=current.copies.find(c=>c.mailbox===current.mailbox&&c.id===current.id&&c.folder===current.folder);if(hit&&hit.path)targetPath=hit.path}if(!targetPath){const list=await api('messages?mailbox='+encodeURIComponent(current.mailbox)+'&scope=all&folder='+encodeURIComponent(current.folder)+'&limit=100');const hit=(list.messages||[]).find(x=>x.id===current.id);targetPath=hit?.path||''}if(!targetPath){status('未找到对应邮件路径，请刷新列表后重试',true);return}await api('message/release',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({mailbox:current.mailbox,path:targetPath})});$('#detail').close();await load();status('邮件已放行到收件箱')}catch(e){status(e.message,true)}}
$('#clean-bounces').onclick=()=>{if(window.BounceCleaner)window.BounceCleaner.open({domain:$('#domain').value,mailbox:$('#mailbox').value.trim(),onCleaned:()=>load()})};
$('#rows').onclick=e=>{const b=e.target.closest('[data-view]');if(b)view(rows[Number(b.dataset.view)])};$('#rows').onchange=updateSelection;$('#select-all').onchange=()=>{document.querySelectorAll('[data-check]').forEach(x=>x.checked=$('#select-all').checked);updateSelection()};$('#delete').onclick=()=>remove(selected());$('#delete-one').onclick=()=>remove(current?[current]:[]);$('#detail-block').onclick=()=>addListFromDetail('blacklist');$('#detail-allow').onclick=()=>addListFromDetail('whitelist');$('#detail-release').onclick=releaseFromDetail;$('#close').onclick=()=>{detailVersion++;current=null;$('#detail').close()};$('#detail').addEventListener('cancel',()=>{detailVersion++;current=null});$('#detail').addEventListener('close',()=>{if(!$('#detail').open){detailVersion++;current=null}});$('#html-tab').onclick=()=>{$('#html-view').classList.remove('hidden');$('#text-view').classList.add('hidden');$('#html-tab').classList.add('flow-active-tab');$('#text-tab').classList.remove('flow-active-tab')};$('#text-tab').onclick=()=>{$('#text-view').classList.remove('hidden');$('#html-view').classList.add('hidden');$('#text-tab').classList.add('flow-active-tab');$('#html-tab').classList.remove('flow-active-tab')};
function submitFilters(){capture();return load()}
$('#search').onclick=submitFilters;$('#refresh').onclick=submitFilters;$('#reset').onclick=()=>{['domain','prefix','mailbox','query','folder','date-from','date-to','has-attachments'].forEach(id=>$('#'+id).value='');$('#scope').value='all';$('#search-field').value='all';submitFilters()};$('#prev').onclick=()=>{offset=Math.max(0,offset-Number($('#limit').value));load()};$('#next').onclick=()=>{offset+=Number($('#limit').value);load()};$('#limit').onchange=()=>{offset=0;load()};['domain','scope','folder','search-field','date-from','date-to','has-attachments','dedup'].forEach(id=>$('#'+id).onchange=submitFilters);['prefix','mailbox','query'].forEach(id=>$('#'+id).onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();submitFilters()}});
$('#auto').onchange=scheduleRefresh;
document.addEventListener('visibilitychange',()=>{clearTimeout(refreshTimer);if(!document.hidden)scheduleRefresh()});
window.addEventListener('mail-control-activate',()=>load({automatic:true}));
window.addEventListener('pagehide',()=>{pageStopped=true;pendingLoad=null;queryRevision++;clearTimeout(refreshTimer);clearInterval(progressTimer);activeController?.abort()});
window.addEventListener('pageshow',e=>{if(e.persisted){pageStopped=false;if(canAutoRefresh())load({automatic:true});else scheduleRefresh()}});
capture();load();
api('domains').then(j=>{const domain=$('#domain').value;$('#domain').innerHTML='<option value="">全站所有域名</option>'+j.domains.map(d=>`<option value="${esc(d.name)}">${esc(d.name)}</option>`).join('');$('#domain').value=domain}).catch(e=>status('域名列表加载失败，可用完整邮箱查询：'+e.message,true));
</script></body></html>
"""


HTML = r"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Mail Control</title>
<style>
:root{color-scheme:light;--ink:#17212b;--muted:#637381;--line:#d9e1e8;--accent:#1677a8;--danger:#b42318;--bg:#f5f7f9}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:14px system-ui,-apple-system,"Segoe UI",sans-serif}
header{background:#27333e;color:#fff;padding:18px 24px}header h1{font-size:20px;margin:0 0 4px}header p{margin:0;color:#c8d2db}
main{max-width:1180px;margin:24px auto;padding:0 16px}.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}.panel{background:#fff;border:1px solid var(--line);border-radius:6px;padding:18px}.panel h2{font-size:16px;margin:0 0 14px}.wide{grid-column:1/-1}
label{display:block;color:var(--muted);margin:10px 0 6px}input,select,textarea{width:100%;border:1px solid #b9c7d2;border-radius:4px;padding:9px;font:inherit;background:#fff}textarea{min-height:130px;resize:vertical}
button{border:0;border-radius:4px;padding:9px 14px;background:var(--accent);color:#fff;cursor:pointer;margin-top:12px}button.danger{background:var(--danger)}button.secondary{background:#64748b}button.small{padding:5px 8px;margin:0;font-size:12px}
table{width:100%;border-collapse:collapse}th,td{text-align:left;border-bottom:1px solid var(--line);padding:8px;vertical-align:top}th{color:var(--muted);font-weight:600}.toolbar{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:12px 0}.toolbar select,.toolbar input{width:auto;min-width:150px}.list{max-height:180px;overflow:auto;border:1px solid var(--line);padding:6px;margin-top:8px}.entry{display:flex;justify-content:space-between;gap:8px;padding:5px 0}.entry span{overflow-wrap:anywhere}.status{margin:0 0 12px;color:var(--muted)}.ok{color:#087443}.error{color:var(--danger)}pre{white-space:pre-wrap;word-break:break-word;background:#f1f4f6;border:1px solid var(--line);padding:12px;border-radius:4px;max-height:500px;overflow:auto}.hidden{display:none}.editor-toolbar{display:flex;gap:4px;flex-wrap:wrap;padding:6px;background:#f1f4f6;border:1px solid #b9c7d2;border-bottom:0;border-radius:4px 4px 0 0}.editor-toolbar button{margin:0;min-width:34px;padding:6px 9px;background:#fff;color:var(--ink);border:1px solid var(--line)}.editor-toolbar button:hover{background:#e8f2f7}.editor{min-height:180px;border:1px solid #b9c7d2;border-radius:0 0 4px 4px;padding:10px;background:#fff;outline:none;overflow:auto}.editor:empty:before{content:attr(data-placeholder);color:#9aa6b2}.file-list{margin:8px 0 0;color:var(--muted);overflow-wrap:anywhere}.file-list div{padding:3px 0}.send-actions{display:flex;align-items:center;gap:8px;flex-wrap:wrap}.send-actions button{margin-top:12px}.inline-field{display:flex;gap:8px;align-items:end}.inline-field input{flex:1}.view-link{white-space:nowrap}.modal-open{overflow:hidden}.modal{position:fixed;inset:0;z-index:1000;display:flex;align-items:center;justify-content:center;padding:18px;background:rgba(23,33,43,.58)}.modal.hidden{display:none}.modal-dialog{display:flex;flex-direction:column;width:min(980px,100%);height:min(760px,calc(100vh - 36px));background:#fff;border-radius:7px;box-shadow:0 18px 60px rgba(0,0,0,.28);overflow:hidden}.modal-head{display:flex;align-items:flex-start;justify-content:space-between;gap:16px;padding:16px 18px;border-bottom:1px solid var(--line)}.modal-head h3{margin:0 0 6px;font-size:18px;overflow-wrap:anywhere}.modal-head p{margin:0;color:var(--muted);overflow-wrap:anywhere}.modal-close{margin:0;padding:4px 10px;background:#eef2f5;color:var(--ink);font-size:22px;line-height:1}.modal-actions{display:flex;gap:8px;flex-wrap:wrap;padding:12px 18px 0}.modal-actions button{margin:0}.modal-tabs{display:flex;gap:6px;padding:12px 18px 0}.modal-tabs button{margin:0;background:#64748b}.modal-tabs button.active{background:var(--accent)}.modal-content{flex:1;min-height:0;padding:0 18px 18px;overflow:auto}.message-frame{display:block;width:100%;height:100%;min-height:360px;border:1px solid var(--line);border-radius:4px;background:#fff}.message-text{white-space:pre-wrap;word-break:break-word;background:#f1f4f6;border:1px solid var(--line);padding:14px;border-radius:4px;min-height:360px;max-height:100%;overflow:auto}.message-attachments{padding:12px 0 0;color:var(--muted);overflow-wrap:anywhere}@media(max-width:760px){.grid{grid-template-columns:1fr}.wide{grid-column:auto}.toolbar select,.toolbar input{width:100%}.inline-field{display:block}.modal{padding:0}.modal-dialog{width:100%;height:100%;border-radius:0}.modal-head{padding:14px}.modal-actions,.modal-tabs,.modal-content{padding-left:14px;padding-right:14px}.message-frame,.message-text{min-height:300px}}
</style></head><body>
<header><h1>Mail Control</h1><p>Mailu 邮件查询、收发与 Rspamd 名单管理</p></header>
<main><p id="status" class="status">正在加载...</p><div class="grid">
<section class="panel"><h2>黑名单</h2><p class="status">拒绝指定邮箱或域名的来件。</p><form id="black-form"><input name="entry" placeholder="sender@example.com 或 @example.com" required><button class="danger">加入黑名单</button></form><div id="black-list" class="list"></div></section>
<section class="panel"><h2>白名单</h2><p class="status">允许指定邮箱或域名，跳过 Rspamd 垃圾判定。</p><form id="white-form"><input name="entry" placeholder="sender@example.com 或 @example.com" required><button>加入白名单</button></form><div id="white-list" class="list"></div></section>
<section class="panel wide"><h2>邮件查询</h2><label>邮箱</label><select id="mailbox"></select><div class="toolbar"><select id="scope"><option value="all">全部历史邮件</option><option value="new">只看新邮件</option></select><select id="folder"><option value="ALL">全部文件夹</option></select><select id="search-field" style="width:auto"><option value="all">全部（含正文）</option><option value="subject">仅主题</option><option value="body">仅正文</option><option value="from">仅发件人</option><option value="to">仅收件人</option></select><input id="search" placeholder="搜索主题、发件人或正文"><label style="margin:0;display:inline-flex;align-items:center;gap:4px"><input id="dedup" type="checkbox" checked style="width:auto;min-width:auto">合并重复</label><button id="refresh" class="secondary">查询</button><button id="clean-bounces" class="danger" type="button">一键清理系统退信</button><button id="prev" class="secondary small">上一页</button><button id="next" class="secondary small">下一页</button><span id="page-info" class="status"></span></div><div id="messages"></div><p class="status">点击“查看”会在当前页面弹出邮件详情窗口，HTML 邮件会按原样预览。</p><div id="message-modal" class="modal hidden" role="dialog" aria-modal="true" aria-labelledby="message-subject"><div class="modal-dialog"><div class="modal-head"><div><h3 id="message-subject">邮件详情</h3><p id="message-meta"></p></div><button id="close-message" class="modal-close" title="关闭">×</button></div><div class="modal-actions"><button id="modal-block" class="danger">拉黑发件人</button><button id="modal-allow">加入白名单</button><button id="modal-delete" class="danger">删除此邮件</button></div><div class="modal-tabs"><button id="modal-html-tab" class="active">HTML 视图</button><button id="modal-text-tab">纯文本</button></div><div class="modal-content"><iframe id="modal-html" class="message-frame" sandbox="allow-same-origin allow-popups allow-popups-to-escape-sandbox" referrerpolicy="no-referrer" title="HTML 邮件内容"></iframe><pre id="modal-text" class="message-text hidden"></pre><div id="modal-attachments" class="message-attachments"></div></div></div></div></section>
<section class="panel wide"><h2>发送 API 测试</h2><form id="send-form"><label>发件人</label><select id="from"></select><label>收件人</label><input id="to" placeholder="多个地址用逗号分隔" required><label>抄送</label><input id="cc" placeholder="可选，多个地址用逗号分隔"><label>密送</label><input id="bcc" placeholder="可选，多个地址用逗号分隔"><label>主题</label><input id="send-subject"><label>正文</label><div class="editor-toolbar"><button type="button" data-cmd="bold" title="加粗"><b>B</b></button><button type="button" data-cmd="italic" title="斜体"><i>I</i></button><button type="button" data-cmd="underline" title="下划线"><u>U</u></button><button type="button" id="insert-link" title="插入链接">链</button><button type="button" id="insert-image-url" title="插入图片链接">图</button><button type="button" data-cmd="removeFormat" title="清除格式">清</button></div><div id="send-editor" class="editor" contenteditable="true" data-placeholder="输入图文内容，可直接粘贴或插入图片链接"></div><label>插入图片链接</label><div class="inline-field"><input id="image-url" type="url" placeholder="https://example.com/image.png"><button type="button" id="add-image-url" class="secondary">插入</button></div><label>上传图片或附件</label><input id="attachments" type="file" multiple><div id="file-list" class="file-list">尚未选择附件</div><div class="send-actions"><button type="button" id="dry-run" class="secondary">验证</button><button type="submit" id="send-submit">发送</button></div><p id="send-status" class="status" aria-live="polite"></p></form></section>
<section class="panel"><h2>接口说明</h2><p class="status">使用 Mailu 后台的全局管理员邮箱和密码登录。API 路径：<code>/api/mailboxes</code>、<code>/api/messages</code>、<code>/api/message</code>、<code>/api/lists</code>、<code>/api/send</code>。</p><p class="status">查询只读，不会自动标记已读或删除邮件。发送 API 支持纯文本、HTML、抄送、密送、图片链接和 base64 附件。</p></section>
</div></main>
<script>
const $=s=>document.querySelector(s); const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
async function api(path, options){const r=await fetch(path,options);const j=await r.json().catch(()=>({error:r.statusText}));if(!r.ok)throw Error(j.error||r.statusText);return j}
function setStatus(s,good=true){$('#status').textContent=s;$('#status').className='status '+(good?'ok':'error')}
async function loadLists(){const j=await api('api/lists');for(const [id,key] of [['black-list','blacklist'],['white-list','whitelist']]){$('#'+id).innerHTML=j[key].map(x=>`<div class="entry"><span>${esc(x)}</span><button class="small danger" data-list="${key}" data-entry="${esc(x)}">删除</button></div>`).join('')||'<span class="status">暂无</span>'}}
let offset=0; const pageSize=50; let uploaded=[],readingAttachments=false,sendBusy=false;
async function loadMailboxes(){const j=await api('api/mailboxes');for(const id of ['mailbox','from']){$('#'+id).innerHTML=j.mailboxes.map(x=>`<option>${esc(x)}</option>`).join('')};await loadMessages(true)}
function loadFolders(){ $('#folder').innerHTML='<option value="ALL">全部文件夹</option>';return Promise.resolve() }
let messageListRequest=0,messageDetailRequest=0;
async function loadMessages(reset=false){const box=$('#mailbox').value;if(!box)return;if(reset)offset=0;const scope=$('#scope').value;const folder=$('#folder').value;const q=$('#search').value.trim();const request=++messageListRequest;$('#page-info').textContent='正在加载...';const sf=$('#search-field')?.value||'all';const dd=$('#dedup')?.checked?'1':'0';const j=await api('api/messages?mailbox='+encodeURIComponent(box)+'&scope='+scope+'&folder='+encodeURIComponent(folder)+'&q='+encodeURIComponent(q)+'&search_field='+encodeURIComponent(sf)+'&dedup='+dd+'&offset='+offset+'&limit='+pageSize);if(request!==messageListRequest)return;const current=$('#folder').value;$('#folder').innerHTML='<option value="ALL">全部文件夹</option>'+j.folders.map(x=>`<option value="${esc(x)}">${esc(x)}</option>`).join('');if(j.folders.includes(current))$('#folder').value=current;const label=scope==='all'?'历史邮件':'新邮件';$('#page-info').textContent=`${label} ${j.total} 封，第 ${j.total?Math.floor(offset/pageSize)+1:0} 页`;$('#prev').disabled=offset<=0;$('#next').disabled=offset+pageSize>=j.total;$('#messages').innerHTML=j.messages.length?'<table><thead><tr><th>文件夹</th><th>时间</th><th>发件人</th><th>主题</th><th>操作</th></tr></thead><tbody>'+j.messages.map(m=>`<tr><td>${esc(m.folder)}</td><td>${esc(m.date)}</td><td>${esc(m.from)}</td><td>${esc(m.subject)}${m.dup_count>1?` <small class="muted">(${m.dup_count}份)</small>`:''}</td><td><button class="small view-link" data-mailbox="${esc(box)}" data-path="${esc(m.path)}">查看</button></td></tr>`).join('')+'</tbody></table>':'<p class="status">没有匹配邮件</p>'}
let currentMessage=null;
function ensureReleaseButton(){let button=$('#modal-release');if(button)return button;button=document.createElement('button');button.id='modal-release';button.className='secondary hidden';button.textContent='放行到收件箱';button.onclick=()=>releaseCurrent().catch(x=>setStatus(x.message,false));$('#modal-block').parentElement.appendChild(button);return button}
async function releaseCurrent(){if(!currentMessage?.mailbox||!currentMessage?.path)return;await api('api/message/release',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({mailbox:currentMessage.mailbox,path:currentMessage.path})});closeMessage();await loadMessages(true);setStatus('邮件已放行到收件箱')}
async function showMessage(box,path){const request=++messageDetailRequest;currentMessage=null;$('#message-subject').textContent='正在加载邮件...';$('#message-meta').textContent='';MailViewer.clear($('#modal-html')); $('#modal-text').textContent='';$('#modal-attachments').textContent='';ensureReleaseButton().classList.add('hidden');$('#message-modal').classList.remove('hidden');document.body.classList.add('modal-open');const j=await api('api/message?mailbox='+encodeURIComponent(box)+'&path='+encodeURIComponent(path));if(request!==messageDetailRequest)return;currentMessage={...j.message,mailbox:box,path};ensureReleaseButton().classList.toggle('hidden',! /^(?:\.Junk|\.Spam|\.Quarantine|Junk|Spam|Quarantine)\/(?:new|cur)\//.test(path));$('#message-subject').textContent=currentMessage.subject||'(无主题)';$('#message-meta').textContent=[currentMessage.from,currentMessage.to,currentMessage.cc,currentMessage.date].filter(Boolean).join(' | ');MailViewer.show($('#modal-html'),currentMessage,'api/body?'+new URLSearchParams({mailbox:box,path}));MailViewer.attachments($('#modal-attachments'),currentMessage,'api/attachment?',{mailbox:box,path});$('#modal-text').textContent=currentMessage.text||'(无纯文本正文)';$('#modal-html-tab').classList.add('active');$('#modal-text-tab').classList.remove('active');$('#modal-html').classList.remove('hidden');$('#modal-text').classList.add('hidden');$('#message-modal').classList.remove('hidden');document.body.classList.add('modal-open')}

function closeMessage(){ ++messageDetailRequest;$('#message-modal').classList.add('hidden');document.body.classList.remove('modal-open');MailViewer.clear($('#modal-html')); currentMessage=null }
async function addCurrent(kind){const sender=(currentMessage?.from||'').match(/[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}/i);if(!sender)throw Error('当前邮件没有可识别的发件人地址');await api('api/lists',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({list:kind,entry:sender[0]})});await loadLists();setStatus(kind==='blacklist'?'发件人已加入黑名单':'发件人已加入白名单')}
$('#modal-block').onclick=()=>addCurrent('blacklist').catch(x=>setStatus(x.message,false));$('#modal-allow').onclick=()=>addCurrent('whitelist').catch(x=>setStatus(x.message,false));$('#modal-delete').onclick=async()=>{if(!currentMessage?.mailbox)return;if(!confirm('确定永久删除此邮件吗？此操作不可恢复。'))return;try{const id=currentMessage.path.split('/').pop().split(':2,')[0];const folder=(currentMessage.path.includes('/new/')||currentMessage.path.includes('/cur/'))?currentMessage.path.split('/')[0]:'INBOX';await api('api/global/messages',{method:'DELETE',headers:{'content-type':'application/json'},body:JSON.stringify({messages:[{mailbox:currentMessage.mailbox,id,folder}]})});closeMessage();await loadMessages(true);setStatus('邮件已永久删除')}catch(x){setStatus(x.message,false)}};$('#clean-bounces').onclick=()=>{if(window.BounceCleaner)window.BounceCleaner.open({mailbox:$('#mailbox').value,onCleaned:()=>loadMessages(true)})};$('#close-message').onclick=closeMessage;$('#message-modal').onclick=e=>{if(e.target.id==='message-modal')closeMessage()};document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!$('#message-modal').classList.contains('hidden'))closeMessage()});$('#modal-html-tab').onclick=()=>{$('#modal-html-tab').classList.add('active');$('#modal-text-tab').classList.remove('active');$('#modal-html').classList.remove('hidden');$('#modal-text').classList.add('hidden')};$('#modal-text-tab').onclick=()=>{$('#modal-text-tab').classList.add('active');$('#modal-html-tab').classList.remove('active');$('#modal-text').classList.remove('hidden');$('#modal-html').classList.add('hidden')};
document.addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;try{if(b.dataset.list){await api('api/lists',{method:'DELETE',headers:{'content-type':'application/json'},body:JSON.stringify({list:b.dataset.list,entry:b.dataset.entry})});await loadLists();setStatus('名单已更新')}else if(b.dataset.path){await showMessage(b.dataset.mailbox,b.dataset.path)}}catch(x){setStatus(x.message,false)}});
for(const [id,key] of [['black-form','blacklist'],['white-form','whitelist']])$('#'+id).addEventListener('submit',async e=>{e.preventDefault();try{await api('api/lists',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({list:key,entry:e.target.entry.value})});e.target.reset();await loadLists();setStatus('名单已更新')}catch(x){setStatus(x.message,false)}});
$('#refresh').onclick=()=>loadMessages(true).catch(x=>setStatus(x.message,false));$('#mailbox').onchange=()=>loadFolders().then(()=>loadMessages(true)).catch(x=>setStatus(x.message,false));$('#scope').onchange=()=>loadFolders().then(()=>loadMessages(true)).catch(x=>setStatus(x.message,false));$('#folder').onchange=()=>loadMessages(true).catch(x=>setStatus(x.message,false));$('#search-field').onchange=()=>loadMessages(true).catch(x=>setStatus(x.message,false));$('#dedup').onchange=()=>loadMessages(true).catch(x=>setStatus(x.message,false));$('#search').onkeydown=e=>{if(e.key==='Enter')loadMessages(true).catch(x=>setStatus(x.message,false))};$('#prev').onclick=()=>{if(offset>0){offset=Math.max(0,offset-pageSize);loadMessages().catch(x=>setStatus(x.message,false))}};$('#next').onclick=()=>{offset+=pageSize;loadMessages().catch(x=>setStatus(x.message,false))};
function insertEditorHtml(value){const editor=$('#send-editor');editor.focus();document.execCommand('insertHTML',false,value)}
function insertImageUrl(){const input=$('#image-url');const url=input.value.trim();if(!/^https?:\/\//i.test(url)){setStatus('图片链接必须以 http:// 或 https:// 开头',false);return}insertEditorHtml(`<img src="${esc(url)}" alt="图片" style="max-width:100%">`);input.value=''}
document.querySelectorAll('[data-cmd]').forEach(b=>b.onclick=()=>{const editor=$('#send-editor');editor.focus();document.execCommand(b.dataset.cmd,false,null)});$('#add-image-url').onclick=insertImageUrl;$('#insert-image-url').onclick=()=>$('#image-url').focus();$('#insert-link').onclick=()=>{const url=prompt('请输入链接地址');if(url&&/^https?:\/\//i.test(url))document.execCommand('createLink',false,url)};
function renderFiles(){$('#file-list').innerHTML=uploaded.length?uploaded.map((x,i)=>`<div>${esc(x.filename)} (${Math.ceil(x.size/1024)} KB) <button type="button" class="small danger" data-file-index="${i}">移除</button></div>`).join(''):'尚未选择附件'}
document.addEventListener('click',e=>{const b=e.target.closest('[data-file-index]');if(b){uploaded.splice(Number(b.dataset.fileIndex),1);renderFiles()}});
function readFile(file,report){return new Promise((resolve,reject)=>{const reader=new FileReader();reader.onerror=()=>reject(Error('读取 '+file.name+' 失败'));reader.onprogress=e=>report(e.loaded);reader.onload=()=>{report(file.size);const dataUrl=String(reader.result);resolve({filename:file.name,content_type:file.type||'application/octet-stream',size:file.size,data_url:dataUrl,data_base64:dataUrl.split(',')[1]||'',inline:file.type.startsWith('image/')})};reader.readAsDataURL(file)})}
$('#attachments').onchange=async e=>{if(readingAttachments||sendBusy)return;const input=e.target,files=[...input.files];readingAttachments=true;input.disabled=true;$('#dry-run').disabled=true;$('#send-submit').disabled=true;try{await MailUpload.ready;MailUpload.validate([...uploaded,...files]);const total=files.reduce((sum,file)=>sum+file.size,0),loaded=files.map(()=>0);MailUpload.reading(0,total);const items=await Promise.all(files.map((file,index)=>readFile(file,n=>{loaded[index]=n;MailUpload.reading(loaded.reduce((sum,value)=>sum+value,0),total)})));uploaded.push(...items);for(const item of items)if(item.inline)insertEditorHtml(`<img src="${item.data_url}" alt="${esc(item.filename)}" style="max-width:100%">`);renderFiles();MailUpload.reset();setSendStatus('附件已读取，待提交后开始上传')}catch(x){setSendStatus(x.message,false);setStatus(x.message,false)}finally{readingAttachments=false;input.value='';input.disabled=false;$('#dry-run').disabled=false;$('#send-submit').disabled=false}};
function buildPayload(dry){let htmlBody=$('#send-editor').innerHTML.trim();const attachments=uploaded.map((x,i)=>({...x,content_id:x.inline?'mail-control-'+Date.now()+'-'+i:''}));for(const item of attachments)if(item.inline&&item.data_url)htmlBody=htmlBody.split(item.data_url).join('cid:'+item.content_id);return {from:$('#from').value,to:$('#to').value,cc:$('#cc').value,bcc:$('#bcc').value,subject:$('#send-subject').value,text:$('#send-editor').innerText.trim(),html:htmlBody,attachments:attachments.map(x=>({filename:x.filename,content_type:x.content_type,data_url:x.data_url,data_base64:x.data_base64,content_id:x.content_id,inline:x.inline})),dry_run:dry}}
function setSendStatus(message,good=true){$('#send-status').textContent=message;$('#send-status').className='status '+(good?'ok':'error')}
function setSendBusy(busy){sendBusy=busy;$('#attachments').disabled=busy;$('#dry-run').disabled=busy;$('#send-submit').disabled=busy;$('#dry-run').textContent=busy?'处理中...':'验证';$('#send-submit').textContent=busy?'发送中...':'发送'}
async function send(dry){if(sendBusy||readingAttachments)return;setSendBusy(true);setSendStatus(dry?'正在上传并验证请求...':'正在上传邮件，请稍候...');try{await MailUpload.ready;MailUpload.validate(uploaded);const j=await MailUpload.send('api/send',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(buildPayload(dry))});const count=Number(j.attachments||0);const message=dry?'验证通过，未发信':`邮件已提交，邮件服务器已接收${count?`，含 ${count} 个附件`:''}`;setSendStatus(message);setStatus(message);return j}catch(x){setSendStatus(x.message,false);setStatus(x.message,false);throw x}finally{setSendBusy(false)}}
$('#dry-run').onclick=()=>send(true).catch(()=>{});$('#send-form').onsubmit=e=>{e.preventDefault();send(false).catch(()=>{})};
Promise.all([loadLists(),loadMailboxes()]).then(()=>setStatus('已连接')).catch(x=>setStatus(x.message,false));
</script></body></html>"""


VIEW_HTML = r"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>邮件详情</title>
<style>
:root{color-scheme:light;--ink:#17212b;--muted:#637381;--line:#d9e1e8;--accent:#1677a8;--danger:#b42318;--bg:#f5f7f9}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:14px system-ui,-apple-system,"Segoe UI",sans-serif}header{background:#27333e;color:#fff;padding:16px 24px}header a{color:#d8edf7;text-decoration:none}header h1{margin:14px 0 4px;font-size:20px;overflow-wrap:anywhere}main{max-width:1180px;margin:24px auto;padding:0 16px}.panel{background:#fff;border:1px solid var(--line);border-radius:6px;padding:18px}.meta{color:var(--muted);overflow-wrap:anywhere}.actions{display:flex;gap:8px;flex-wrap:wrap;margin:16px 0}button{border:0;border-radius:4px;padding:8px 12px;background:var(--accent);color:#fff;cursor:pointer}.danger{background:var(--danger)}.secondary{background:#64748b}.tabs{display:flex;gap:8px;border-bottom:1px solid var(--line);margin:8px 0 16px}.tabs button{border-radius:4px 4px 0 0}.tabs button.active{background:#0f5c82}.message-frame{width:100%;min-height:560px;border:1px solid var(--line);border-radius:4px;background:#fff}.plain{white-space:pre-wrap;word-break:break-word;background:#f1f4f6;border:1px solid var(--line);padding:14px;border-radius:4px;min-height:240px;max-height:720px;overflow:auto}.attachments{margin:16px 0 0;padding-top:12px;border-top:1px solid var(--line);color:var(--muted)}.hidden{display:none}.error{color:var(--danger)}
</style></head><body><header><a href="./">← 返回邮件查询</a><h1 id="subject">正在加载邮件...</h1><div id="meta" class="meta"></div></header><main><section class="panel"><div class="actions"><button id="block" class="danger">拉黑发件人</button><button id="allow">加入白名单</button><button id="reload" class="secondary">重新加载</button></div><div class="tabs"><button id="html-tab" class="active">HTML 视图</button><button id="text-tab" class="secondary">纯文本</button></div><iframe id="html-view" class="message-frame" sandbox="allow-same-origin allow-popups allow-popups-to-escape-sandbox" referrerpolicy="no-referrer" title="HTML 邮件内容"></iframe><pre id="text-view" class="plain hidden"></pre><div id="attachments" class="attachments"></div><p id="status" class="meta"></p></section></main>
<script>
const $=s=>document.querySelector(s);const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const params=new URLSearchParams(location.search);let current=null;
async function api(path,options){const r=await fetch(path,options);const j=await r.json().catch(()=>({error:r.statusText}));if(!r.ok)throw Error(j.error||r.statusText);return j}
function setStatus(s,error=false){$('#status').textContent=s;$('#status').className='meta '+(error?'error':'')}
function sender(){const m=(current?.from||'').match(/[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}/i);return m?m[0]:''}
async function load(){const mailbox=params.get('mailbox')||'';const path=params.get('path')||'';if(!mailbox||!path)throw Error('邮件参数不完整');const j=await api('api/message?mailbox='+encodeURIComponent(mailbox)+'&path='+encodeURIComponent(path));current=j.message;$('#subject').textContent=current.subject||'(无主题)';$('#meta').textContent=[current.from,current.to,current.cc,current.date].filter(Boolean).join(' | ');MailViewer.show($('#html-view'),current,'api/body?'+new URLSearchParams({mailbox,path}));MailViewer.attachments($('#attachments'),current,'api/attachment?',{mailbox,path});$('#text-view').textContent=current.text||'(无纯文本正文)';setStatus('邮件已加载')}
async function updateList(kind){const value=sender();if(!value)throw Error('当前邮件没有可识别的发件人地址');await api('api/lists',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({list:kind,entry:value})});setStatus(kind==='blacklist'?'发件人已加入黑名单':'发件人已加入白名单')}
$('#block').onclick=()=>updateList('blacklist').catch(x=>setStatus(x.message,true));$('#allow').onclick=()=>updateList('whitelist').catch(x=>setStatus(x.message,true));$('#reload').onclick=()=>load().catch(x=>setStatus(x.message,true));$('#html-tab').onclick=()=>{$('#html-tab').classList.add('active');$('#text-tab').classList.remove('active');$('#html-view').classList.remove('hidden');$('#text-view').classList.add('hidden')};$('#text-tab').onclick=()=>{$('#text-tab').classList.add('active');$('#html-tab').classList.remove('active');$('#text-view').classList.remove('hidden');$('#html-view').classList.add('hidden')};load().catch(x=>setStatus(x.message,true));
</script></body></html>"""


ACCOUNTS_HTML = r"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>批量邮箱管理</title>
<style>
:root{color-scheme:light;--ink:#17212b;--muted:#637381;--line:#d9e1e8;--accent:#1677a8;--danger:#b42318;--bg:#f5f7f9;--ok:#087443}*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:14px system-ui,-apple-system,"Segoe UI",sans-serif}header{background:#27333e;color:#fff;padding:18px 24px}header h1{font-size:20px;margin:0 0 4px}header p{margin:0;color:#c8d2db}header a{color:#d8edf7;text-decoration:none;display:inline-block;margin-bottom:10px}main{max-width:1180px;margin:24px auto;padding:0 16px}.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}.panel{background:#fff;border:1px solid var(--line);border-radius:6px;padding:18px}.wide{grid-column:1/-1}.panel h2{font-size:16px;margin:0 0 14px}label{display:block;color:var(--muted);margin:10px 0 6px}input,select,textarea{width:100%;border:1px solid #b9c7d2;border-radius:4px;padding:9px;font:inherit;background:#fff}textarea{resize:vertical;min-height:160px}.check{display:flex;align-items:center;gap:8px}.check input{width:auto}.toolbar{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:12px 0}button{border:0;border-radius:4px;padding:9px 14px;background:var(--accent);color:#fff;cursor:pointer;margin-top:12px}button.secondary{background:#64748b}button.danger{background:var(--danger)}button:disabled{opacity:.55;cursor:not-allowed}.status{color:var(--muted);margin:8px 0}.ok{color:var(--ok)}.error{color:var(--danger)}.summary{padding:10px;background:#f1f4f6;border:1px solid var(--line);border-radius:4px;margin-top:10px}.result{margin-top:12px;border-top:1px solid var(--line);padding-top:10px;overflow-wrap:anywhere}table{width:100%;border-collapse:collapse}th,td{text-align:left;border-bottom:1px solid var(--line);padding:8px;vertical-align:top}th{color:var(--muted);font-weight:600}.email{overflow-wrap:anywhere}.password{font-family:ui-monospace,monospace;word-break:break-all}.protected{color:var(--muted)}@media(max-width:760px){.grid{grid-template-columns:1fr}.wide{grid-column:auto}main{margin:12px auto;padding:0 10px}th,td{padding:6px 4px;font-size:12px}}
</style></head><body><header><a href="../">← 返回邮件控制</a><h1>批量邮箱管理</h1><p>按域名批量创建、查看和删除邮箱账户</p></header><main><p id="status" class="status">正在加载...</p><section class="panel"><h2>选择域名</h2><select id="domain"></select><div id="domain-summary" class="summary"></div></section><div class="grid"><section class="panel"><h2>批量新增</h2><label>邮箱前缀</label><textarea id="localparts" placeholder="每行一个，也支持完整邮箱地址&#10;例如：&#10;user01&#10;user02&#10;team@665321.xyz"></textarea><label>初始密码</label><input id="password" type="password" autocomplete="new-password" placeholder="可设置任意非空密码"><label class="check"><input id="generate-password" type="checkbox">为每个邮箱自动生成随机密码</label><label class="check"><input id="change-password" type="checkbox">首次登录强制修改密码</label><label>单邮箱配额（GB，可留空使用默认值）</label><input id="quota" type="number" min="0.1" step="0.1" placeholder="默认 1 GB"><button id="create" type="button">批量创建</button><div id="create-result" class="result"></div></section><section class="panel"><h2>删除邮箱</h2><p class="status">全局管理员账号不可批量删除。勾选后删除会同时清理对应邮箱数据目录。</p><div class="toolbar"><input id="account-filter" placeholder="搜索邮箱前缀或地址" style="max-width:220px"><button id="select-all" type="button" class="secondary small">全选可删除邮箱</button><button id="clear-all" type="button" class="secondary small">清空选择</button><button id="delete" type="button" class="danger">删除选中邮箱</button></div><div id="account-list"></div></section></div></main><script>
const $=s=>document.querySelector(s);const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));const apiRoot='../';let domains=[],accounts=[];
async function api(path,options){const r=await fetch(apiRoot+path,options);const j=await r.json().catch(()=>({error:r.statusText}));if(!r.ok)throw Error(j.error||r.statusText);return j}
function status(message,good=true){$('#status').textContent=message;$('#status').className='status '+(good?'ok':'error')}
function selectedDomain(){return $('#domain').value}
function updateSummary(){const d=domains.find(x=>x.name===selectedDomain());if(!d){$('#domain-summary').textContent='';return}$('#domain-summary').textContent=`当前邮箱 ${d.used} / ${d.max_users===-1?'∞':d.max_users}，剩余 ${d.remaining===null?'∞':d.remaining} 个名额`}
async function loadDomains(){const prev=selectedDomain();const j=await api('api/domains');domains=j.domains;$('#domain').innerHTML=domains.map(x=>`<option value="${esc(x.name)}">${esc(x.name)}</option>`).join('');if(prev&&domains.some(x=>x.name===prev))$('#domain').value=prev;updateSummary();await loadAccounts()}
function renderAccounts(){const q=($('#account-filter')?.value||'').trim().toLowerCase();const rows=accounts.filter(x=>!q||x.email.toLowerCase().includes(q));$('#account-list').innerHTML=rows.length?'<table><thead><tr><th></th><th>邮箱</th><th>状态</th><th>创建时间</th><th>配额</th></tr></thead><tbody>'+rows.map(x=>`<tr><td>${x.global_admin?'<span class="protected">管理员</span>':`<input type="checkbox" data-email="${esc(x.email)}">`}</td><td class="email">${esc(x.email)}</td><td>${x.enabled?'启用':'停用'}</td><td>${esc(x.created_at||'-')}</td><td>${x.quota_bytes?Math.round(x.quota_bytes/1073741824*10)/10+' GB':'-'}</td></tr>`).join('')+'</tbody></table>':'<p class="status">没有匹配的邮箱</p>';}
async function loadAccounts(){const domain=selectedDomain();if(!domain)return;const j=await api('api/accounts?domain='+encodeURIComponent(domain));accounts=j.accounts||[];renderAccounts();updateSummary()}
let lastCredentials=[];
function renderCreateResult(j){lastCredentials=j.credentials||[];let html=`创建成功 ${j.created.length} 个`;if(j.skipped.length)html+=`，已存在 ${j.skipped.length} 个`;if(lastCredentials.length)html+=' <div class="toolbar"><button type="button" id="copy-creds" class="secondary small">一键复制全部密码</button><button type="button" id="export-creds" class="secondary small">导出 CSV</button></div><b>请立即保存以下自动生成的密码：</b><table><thead><tr><th>邮箱</th><th>密码</th></tr></thead><tbody>'+lastCredentials.map(x=>`<tr><td>${esc(x.email)}</td><td class="password">${esc(x.password)}</td></tr>`).join('')+'</tbody></table>';$('#create-result').innerHTML=html;const copyBtn=$('#copy-creds');if(copyBtn)copyBtn.onclick=async()=>{await navigator.clipboard.writeText(lastCredentials.map(x=>`${x.email}	${x.password}`).join('\n'));status('账号密码已复制到剪贴板')};const expBtn=$('#export-creds');if(expBtn)expBtn.onclick=()=>{const csv='email,password\n'+lastCredentials.map(x=>`"${x.email.replace(/"/g,'""')}","${x.password.replace(/"/g,'""')}"`).join('\n');const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([csv],{type:'text/csv;charset=utf-8'}));a.download='mail-accounts-'+(selectedDomain()||'export')+'.csv';a.click()}}
$('#domain').onchange=()=>loadAccounts().catch(x=>status(x.message,false));$('#account-filter').oninput=renderAccounts;$('#generate-password').onchange=()=>{$('#password').disabled=$('#generate-password').checked;$('#password').required=!$('#generate-password').checked};$('#select-all').onclick=()=>document.querySelectorAll('[data-email]').forEach(x=>x.checked=true);$('#clear-all').onclick=()=>document.querySelectorAll('[data-email]').forEach(x=>x.checked=false);
$('#create').onclick=async()=>{try{const names=$('#localparts').value.trim();if(!names)throw Error('请填写邮箱前缀');const quota=Number($('#quota').value);const payload={domain:selectedDomain(),localparts:names,password:$('#password').value,generate_password:$('#generate-password').checked,change_pw_next_login:$('#change-password').checked};if(quota)payload.quota_bytes=Math.round(quota*1073741824);$('#create').disabled=true;const j=await api('api/accounts/batch-create',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(payload)});renderCreateResult(j);$('#localparts').value='';await loadDomains();status(`批量创建完成：成功 ${j.created.length} 个`)}catch(x){status(x.message,false);$('#create-result').textContent=x.message}finally{$('#create').disabled=false}};
$('#delete').onclick=async()=>{const emails=[...document.querySelectorAll('[data-email]:checked')].map(x=>x.dataset.email);if(!emails.length){status('请先勾选要删除的邮箱',false);return}if(!confirm(`确定删除 ${emails.length} 个邮箱及其邮箱数据吗？此操作不可恢复。`))return;try{$('#delete').disabled=true;const j=await api('api/accounts/batch-delete',{method:'DELETE',headers:{'content-type':'application/json'},body:JSON.stringify({domain:selectedDomain(),emails,purge_data:true})});await loadDomains();status(`删除完成：已删除 ${j.deleted.length} 个${j.protected.length?'，管理员账号已保护':''}`);$('#create-result').textContent=j.data_errors.length?'数据清理异常：'+j.data_errors.join('；'):''}catch(x){status(x.message,false)}finally{$('#delete').disabled=false}};
loadDomains().then(()=>status('已连接')).catch(x=>status(x.message,false));
</script></body></html>"""


MARKETING_HTML = r"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>邮件营销与发件 API</title>
<style>
:root{color-scheme:light;--ink:#17212b;--muted:#637381;--line:#d9e1e8;--accent:#159447;--accent-dark:#0c7135;--danger:#b42318;--bg:#f2f5f7;--card:#fff}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:14px system-ui,-apple-system,"Segoe UI",sans-serif}header{background:#fff;border-bottom:1px solid var(--line);padding:18px 24px}header h1{margin:0 0 5px;font-size:22px}header p{margin:0;color:var(--muted)}main{max-width:1500px;margin:0 auto;padding:18px 22px 40px}.nav{display:flex;gap:8px;flex-wrap:wrap;padding:14px 0}.nav button{border:1px solid var(--line);background:#fff;color:var(--ink);border-radius:4px;padding:9px 15px;cursor:pointer}.nav button.active{background:var(--accent);border-color:var(--accent);color:#fff}.tab{display:none}.tab.active{display:block}.grid{display:grid;grid-template-columns:minmax(420px,1fr) minmax(360px,1fr);gap:16px}.panel{background:var(--card);border:1px solid var(--line);border-radius:6px;padding:18px;margin-bottom:16px}.panel h2{font-size:16px;margin:0 0 14px}.panel h3{font-size:14px;margin:18px 0 8px}.wide{grid-column:1/-1}.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-bottom:16px}.stat{background:#fff;border:1px solid var(--line);border-radius:6px;padding:15px}.stat small{display:block;color:var(--muted);margin-bottom:6px}.stat strong{font-size:25px;font-weight:650}.status{min-height:20px;margin:8px 0;color:var(--muted)}.ok{color:#087443}.error{color:var(--danger)}label{display:block;color:var(--muted);margin:10px 0 6px}input,select,textarea{width:100%;border:1px solid #b9c7d2;border-radius:4px;padding:9px;font:inherit;background:#fff}textarea{min-height:125px;resize:vertical}.row{display:grid;grid-template-columns:1fr 1fr;gap:10px}.row.three{grid-template-columns:1fr 1fr 1fr}.check-row{display:flex;gap:16px;flex-wrap:wrap;margin:12px 0}.check-row label{display:flex;align-items:center;gap:6px;margin:0;color:var(--ink)}.check-row input{width:auto}.actions{display:flex;gap:8px;flex-wrap:wrap;align-items:center}.actions button,button.primary,button.secondary,button.danger{border:0;border-radius:4px;padding:9px 14px;background:var(--accent);color:#fff;cursor:pointer}.actions button:hover,button.primary:hover{background:var(--accent-dark)}button.secondary{background:#64748b}button.danger{background:var(--danger)}button.small{padding:5px 9px;margin:0;font-size:12px}button:disabled{opacity:.55;cursor:not-allowed}.editor-toolbar{display:flex;gap:5px;flex-wrap:wrap;padding:6px;background:#f1f4f6;border:1px solid #b9c7d2;border-bottom:0;border-radius:4px 4px 0 0}.editor-toolbar button{margin:0;padding:6px 10px;border:1px solid var(--line);background:#fff;color:var(--ink);border-radius:3px;cursor:pointer}.editor{min-height:220px;border:1px solid #b9c7d2;border-radius:0 0 4px 4px;padding:11px;background:#fff;outline:none;overflow:auto}.editor:empty:before{content:attr(data-placeholder);color:#9aa6b2}.preview{width:100%;height:520px;border:1px solid var(--line);border-radius:4px;background:#fff}.table-wrap{overflow:auto}table{width:100%;border-collapse:collapse;min-width:700px}th,td{text-align:left;border-bottom:1px solid var(--line);padding:9px 8px;vertical-align:top}th{color:var(--muted);font-weight:600;white-space:nowrap}.pill{display:inline-block;border-radius:12px;padding:3px 8px;background:#e8f5ed;color:#087443;font-size:12px}.pill.gray{background:#edf0f2;color:#637381}.pill.red{background:#fdeceb;color:var(--danger)}.secret{word-break:break-all;background:#fff8df;border:1px solid #ead38a;border-radius:4px;padding:12px;margin:12px 0}.code{white-space:pre-wrap;word-break:break-word;background:#17212b;color:#e8f2f7;border-radius:4px;padding:13px;overflow:auto}.muted{color:var(--muted)}.empty{padding:18px;color:var(--muted);text-align:center}.modal{position:fixed;inset:0;background:rgba(23,33,43,.58);display:flex;align-items:center;justify-content:center;padding:18px;z-index:10}.modal.hidden{display:none}.modal-box{background:#fff;border-radius:7px;width:min(980px,100%);max-height:calc(100vh - 36px);overflow:auto;padding:18px}.modal-head{display:flex;justify-content:space-between;gap:12px;align-items:center}.modal-head button{border:0;background:#eef2f5;border-radius:4px;padding:5px 10px;font-size:20px;cursor:pointer}@media(max-width:900px){.grid{grid-template-columns:1fr}.stats{grid-template-columns:repeat(2,1fr)}.wide{grid-column:auto}}@media(max-width:560px){main{padding:12px}.row,.row.three{grid-template-columns:1fr}.stats{grid-template-columns:1fr}.panel{padding:14px}}
</style></head><body><header><h1>邮件营销与发件 API</h1><p>基于当前 Mailu 邮箱发送，支持联系人分组、模板、定时任务、限速和发送统计。</p></header><main>
<nav class="nav"><button type="button" onclick="location.href='./'">← 任务列表</button><button class="active" data-tab="campaigns">高级营销</button><button data-tab="templates">模板</button><button data-tab="contacts">联系人</button><button data-tab="api">发件 API</button></nav>
<div id="status" class="status" aria-live="polite"></div>
<section id="tab-campaigns" class="tab active"><div class="stats"><div class="stat"><small>营销任务</small><strong id="stat-campaigns">0</strong></div><div class="stat"><small>有效联系人</small><strong id="stat-contacts">0</strong></div><div class="stat"><small>已提交邮件</small><strong id="stat-sent">0</strong></div><div class="stat"><small>打开率 / 点击率</small><strong id="stat-rates">0% / 0%</strong></div></div>
<div class="grid"><section class="panel"><h2>添加营销任务</h2><div class="row"><div><label>任务名称</label><input id="campaign-name" placeholder="例如：新品通知"></div><div><label>发件人</label><select id="campaign-from"></select></div></div><div class="row"><div><label>显示名称</label><input id="campaign-sender-name" placeholder="品牌名称"></div><div><label>邮件主题</label><input id="campaign-subject" placeholder="请输入邮件主题"></div></div><div class="row"><div><label>收件人分组</label><select id="campaign-group"><option value="">不使用分组</option></select></div><div><label>邮件模板</label><select id="campaign-template"><option value="">手动编辑正文</option></select></div></div><label>补充收件人</label><textarea id="campaign-recipients" placeholder="每行一个邮箱，也支持：邮箱,姓名"></textarea><label>邮件正文</label><div class="editor-toolbar"><button type="button" data-cmd="bold"><b>B</b></button><button type="button" data-cmd="italic"><i>I</i></button><button type="button" data-cmd="underline"><u>U</u></button><button type="button" id="campaign-link">插入链接</button><button type="button" id="campaign-image">插入图片</button></div><div id="campaign-editor" class="editor" contenteditable="true" data-placeholder="输入图文内容，可使用 {{name}} 和 {{email}} 变量"></div><div class="row three"><div><label>发送时间</label><input id="campaign-send-at" type="datetime-local"></div><div><label>每分钟最多发送</label><input id="campaign-rate" type="number" min="0" max="6000" value="0" placeholder="0 表示不限速"></div><div><label>跟踪地址</label><input id="campaign-public-url" placeholder="留空使用服务器设置"></div></div><div class="check-row"><label><input id="track-open" type="checkbox" checked>跟踪打开</label><label><input id="track-click" type="checkbox" checked>跟踪点击</label></div><label>备注</label><input id="campaign-note" placeholder="可选"><div class="actions"><button id="save-campaign" class="primary">保存任务</button><button id="send-campaign" class="primary">保存并立即发送</button><button id="reset-campaign" class="secondary">清空</button></div></section><section class="panel"><h2>邮件预览</h2><iframe id="campaign-preview" class="preview" sandbox="allow-popups"></iframe><p class="muted">发送前可先保存为任务；模板变量会在发送时按联系人资料替换。</p></section><section class="panel wide"><div class="actions"><h2 style="margin:0;flex:1">营销任务</h2><button id="refresh-campaigns" class="secondary small">刷新</button></div><div class="table-wrap"><table><thead><tr><th>任务</th><th>发件人</th><th>收件人</th><th>进度</th><th>发送时间</th><th>状态</th><th>操作</th></tr></thead><tbody id="campaign-list"></tbody></table></div></section></div></section>
<section id="tab-templates" class="tab"><div class="grid"><section class="panel"><h2>模板编辑</h2><input id="template-id" type="hidden"><label>模板名称</label><input id="template-name" placeholder="例如：产品月报"><label>主题</label><input id="template-subject"><label>纯文本正文</label><textarea id="template-text" placeholder="HTML 不支持时显示"></textarea><label>HTML 正文</label><div id="template-html" class="editor" contenteditable="true" data-placeholder="请输入 HTML 邮件内容"></div><div class="actions"><button id="save-template" class="primary">保存模板</button><button id="clear-template" class="secondary">清空</button></div></section><section class="panel"><h2>模板列表</h2><div class="table-wrap"><table><thead><tr><th>名称</th><th>主题</th><th>更新时间</th><th>操作</th></tr></thead><tbody id="template-list"></tbody></table></div></section></div></section>
<section id="tab-contacts" class="tab"><div class="grid"><section class="panel"><h2>联系人分组</h2><div class="row"><div><label>分组名称</label><input id="group-name" placeholder="例如：订阅用户"></div><div><label>说明</label><input id="group-description" placeholder="可选"></div></div><button id="create-group" class="primary">创建分组</button><h3>导入联系人</h3><label>目标分组</label><select id="contact-group"></select><label>联系人</label><textarea id="contact-input" placeholder="每行：email 或 email,姓名"></textarea><button id="import-contacts" class="primary">导入联系人</button></section><section class="panel"><h2>分组概览</h2><div class="table-wrap"><table><thead><tr><th>分组</th><th>有效</th><th>总数</th><th>创建时间</th></tr></thead><tbody id="group-list"></tbody></table></div></section><section class="panel wide"><div class="actions"><h2 style="margin:0;flex:1">联系人</h2><div><select id="contact-filter"><option value="all">全部分组</option></select> <button id="refresh-contacts" class="secondary small">刷新</button> <button id="delete-contacts" class="danger small">删除选中</button></div></div><div class="table-wrap"><table><thead><tr><th><input id="select-contacts" type="checkbox"></th><th>邮箱</th><th>姓名</th><th>分组</th><th>状态</th><th>创建时间</th></tr></thead><tbody id="contact-list"></tbody></table></div></section></div></section>
<section id="tab-api" class="tab"><div class="grid"><section class="panel"><h2>创建发件 API</h2><label>名称</label><input id="api-name" placeholder="例如：网站通知"><label>默认发件人</label><select id="api-sender"></select><p class="muted">密钥只在创建成功时显示一次，请妥善保存。</p><button id="create-api-key" class="primary">生成 API 密钥</button><div id="new-api-key"></div></section><section class="panel"><h2>调用示例</h2><p class="muted">支持 `X-API-Key` 或 `Authorization: Bearer`，可发送纯文本、HTML、CC/BCC 和 base64 附件。</p><pre class="code">POST /mail-control/api/v1/send
Content-Type: application/json
X-API-Key: mc_live_xxx

{
  "from": "sender@example.com",
  "to": "user@example.net",
  "subject": "通知",
  "text": "纯文本内容",
  "html": "&lt;p&gt;&lt;b&gt;图文内容&lt;/b&gt;&lt;/p&gt;"
}</pre><p class="muted">批量发送使用 `/api/v1/batch-send`，将 `to` 换成 `recipients` 数组即可。</p></section><section class="panel wide"><div class="actions"><h2 style="margin:0;flex:1">API 密钥</h2><button id="refresh-api-keys" class="secondary small">刷新</button></div><div class="table-wrap"><table><thead><tr><th>名称</th><th>密钥前缀</th><th>默认发件人</th><th>创建时间</th><th>最后使用</th><th>状态</th><th>操作</th></tr></thead><tbody id="api-key-list"></tbody></table></div></section></div></section>
<div id="logs-modal" class="modal hidden"><div class="modal-box"><div class="modal-head"><h2 id="logs-title">任务记录</h2><button id="close-logs">×</button></div><div class="table-wrap"><table><thead><tr><th>收件人</th><th>状态</th><th>发送时间</th><th>打开</th><th>点击</th><th>错误</th></tr></thead><tbody id="logs-list"></tbody></table></div></div></div>
</main><script>
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)], esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const apiRoot=location.pathname.replace(/\/marketing(?:\/manage)?\/?$/,'/');async function api(path,options){const r=await fetch(apiRoot+path,options);const j=await r.json().catch(()=>({error:r.statusText}));if(!r.ok)throw Error(j.error||r.statusText);return j}
function status(message,good=true){$('#status').textContent=message;$('#status').className='status '+(good?'ok':'error')}
function publicBase(){return $('#campaign-public-url').value.trim()||location.origin+location.pathname.replace(/\/marketing(?:\/manage)?\/?$/,'')}
let groups=[],templates=[],campaigns=[];
function setOptions(id,items,empty){const el=$(id);el.innerHTML=empty||'';items.forEach(x=>{const o=document.createElement('option');o.value=x.id;o.textContent=x.name+(x.active!==undefined?` (${x.active})`:'');el.appendChild(o)})}
async function loadMailboxes(){const j=await api('api/mailboxes');['#campaign-from','#api-sender'].forEach(id=>{$(id).innerHTML=j.mailboxes.map(x=>`<option value="${esc(x)}">${esc(x)}</option>`).join('')});}
async function loadGroups(){const j=await api('api/marketing/groups');groups=j.groups;setOptions('#campaign-group',groups,'<option value="">不使用分组</option>');setOptions('#contact-group',groups,groups.length?'':'<option value="">请先创建分组</option>');$('#contact-filter').innerHTML='<option value="all">全部分组</option>'+groups.map(x=>`<option value="${x.id}">${esc(x.name)}</option>`).join('');$('#group-list').innerHTML=groups.length?groups.map(x=>`<tr><td>${esc(x.name)}</td><td>${x.active}</td><td>${x.total}</td><td>${esc(x.created_at)}</td></tr>`).join(''):'<tr><td colspan="4" class="empty">暂无联系人分组</td></tr>'}
async function loadTemplates(){const j=await api('api/marketing/templates');templates=j.templates;$('#campaign-template').innerHTML='<option value="">手动编辑正文</option>'+templates.map(x=>`<option value="${x.id}">${esc(x.name)}</option>`).join('');$('#template-list').innerHTML=templates.length?templates.map(x=>`<tr><td>${esc(x.name)}</td><td>${esc(x.subject)}</td><td>${esc(x.updated_at)}</td><td><button class="secondary small" data-template-edit="${x.id}">编辑</button> <button class="danger small" data-template-delete="${x.id}">删除</button></td></tr>`).join(''):'<tr><td colspan="4" class="empty">暂无模板</td></tr>'}
function campaignStatus(x){const labels={draft:'草稿',scheduled:'待发送',sending:'发送中',paused:'已暂停',completed:'已完成',canceled:'已取消'};return `<span class="pill ${x.status==='failed'?'red':x.status==='draft'?'gray':''}">${labels[x.status]||x.status}</span>`}
async function loadCampaigns(){const j=await api('api/marketing/campaigns');campaigns=j.campaigns;$('#campaign-list').innerHTML=campaigns.length?campaigns.map(x=>`<tr><td><b>${esc(x.name)}</b><br><span class="muted">${esc(x.subject)}</span></td><td>${esc(x.sender)}${x.sender_name?`<br>${esc(x.sender_name)}`:''}</td><td>${x.total}</td><td>${x.sent}/${x.total}<br><span class="muted">失败 ${x.failed}</span></td><td>${esc(x.send_at)}</td><td>${campaignStatus(x)}</td><td><button class="secondary small" data-campaign-logs="${x.id}">记录</button> ${['draft','scheduled','paused'].includes(x.status)?`<button class="primary small" data-campaign-action="start" data-campaign-id="${x.id}">发送</button>`:''}${x.status==='sending'?`<button class="secondary small" data-campaign-action="pause" data-campaign-id="${x.id}">暂停</button>`:''}${x.status==='paused'?`<button class="primary small" data-campaign-action="resume" data-campaign-id="${x.id}">继续</button>`:''}${!['sending','completed'].includes(x.status)?`<button class="danger small" data-campaign-delete="${x.id}">删除</button>`:''}</td></tr>`).join(''):'<tr><td colspan="7" class="empty">暂无营销任务</td></tr>'}
async function loadContacts(){const group=$('#contact-filter').value;const j=await api('api/marketing/contacts?group_id='+encodeURIComponent(group));$('#contact-list').innerHTML=j.contacts.length?j.contacts.map(x=>`<tr><td><input type="checkbox" data-contact-email="${esc(x.email)}"></td><td>${esc(x.email)}</td><td>${esc(x.name||'-')}</td><td>${esc(x.group_name)}</td><td>${x.active?'有效':'已停用'}</td><td>${esc(x.created_at)}</td></tr>`).join(''):'<tr><td colspan="6" class="empty">暂无联系人</td></tr>'}
async function loadApiKeys(){const j=await api('api/marketing/api-keys');$('#api-key-list').innerHTML=j.api_keys.length?j.api_keys.map(x=>`<tr><td>${esc(x.name)}</td><td><code>${esc(x.api_key||x.key_prefix||'')}</code></td><td>${esc(x.sender||'-')}</td><td>${esc(x.created_at)}</td><td>${esc(x.last_used_at||'-')}</td><td>${x.active?'<span class="pill">可用</span>':'<span class="pill gray">已停用</span>'}</td><td>${x.active?`<button class="danger small" data-api-delete="${x.id}">停用</button>`:''}</td></tr>`).join(''):'<tr><td colspan="7" class="empty">暂无 API 密钥</td></tr>'}
async function loadSummary(){const x=await api('api/marketing/summary');$('#stat-campaigns').textContent=x.campaigns;$('#stat-contacts').textContent=x.contacts;$('#stat-sent').textContent=x.sent;$('#stat-rates').textContent=`${x.open_rate}% / ${x.click_rate}%`}
function updatePreview(){const value=$('#campaign-editor').innerHTML.trim();MailViewer.preview($('#campaign-preview'),value)}
function resetCampaign(){$('#campaign-name').value='';$('#campaign-sender-name').value='';$('#campaign-subject').value='';$('#campaign-recipients').value='';$('#campaign-editor').innerHTML='';$('#campaign-send-at').value='';$('#campaign-rate').value='0';$('#campaign-note').value='';$('#campaign-template').value='';updatePreview()}
async function saveCampaign(immediate){const recipients=$('#campaign-recipients').value.trim();const group=$('#campaign-group').value;const sendAt=$('#campaign-send-at').value;const payload={name:$('#campaign-name').value,from:$('#campaign-from').value,sender_name:$('#campaign-sender-name').value,subject:$('#campaign-subject').value,html:$('#campaign-editor').innerHTML,text:$('#campaign-editor').innerText,recipients,group_id:group||null,template_id:$('#campaign-template').value||null,send_at:sendAt?new Date(sendAt).toISOString():'',rate_per_minute:Number($('#campaign-rate').value||0),track_open:$('#track-open').checked,track_click:$('#track-click').checked,public_url:publicBase(),note:$('#campaign-note').value};const j=await api('api/marketing/campaigns',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(payload)});if(immediate)await api('api/marketing/campaigns/'+j.id+'/action',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({action:'start'})});return j}
$$('[data-tab]').forEach(b=>b.onclick=()=>{if(b.dataset.tab==='api'){location.href='./?tab=api';return}$('[data-tab]');$$('[data-tab]').forEach(x=>x.classList.toggle('active',x===b));$$('.tab').forEach(x=>x.classList.toggle('active',x.id==='tab-'+b.dataset.tab));history.replaceState({},'',location.pathname+'?tab='+b.dataset.tab)})
const tab=new URLSearchParams(location.search).get('tab');if(tab&&$(`[data-tab="${tab}"]`))$(`[data-tab="${tab}"]`).click();
$('#campaign-editor').oninput=updatePreview;['#campaign-subject','#campaign-sender-name'].forEach(id=>$(id).oninput=updatePreview);document.querySelectorAll('[data-cmd]').forEach(b=>b.onclick=()=>{document.execCommand(b.dataset.cmd,false,null);updatePreview()});$('#campaign-link').onclick=()=>{const u=prompt('请输入 https:// 链接');if(u&&/^https?:\/\//i.test(u))document.execCommand('createLink',false,u);updatePreview()};$('#campaign-image').onclick=()=>{const u=prompt('请输入图片链接');if(u&&/^https?:\/\//i.test(u))document.execCommand('insertHTML',false,`<img src="${esc(u)}" style="max-width:100%" alt="">`);updatePreview()};$('#campaign-template').onchange=()=>{const x=templates.find(t=>String(t.id)===$('#campaign-template').value);if(x){$('#campaign-subject').value=x.subject;$('#campaign-editor').innerHTML=x.html_body||`<pre>${esc(x.text_body)}</pre>`;updatePreview()}};
$('#save-campaign').onclick=async()=>{try{const j=await saveCampaign(false);status(`任务已保存，共 ${j.total} 位收件人`);resetCampaign();await Promise.all([loadCampaigns(),loadSummary()])}catch(x){status(x.message,false)}};$('#send-campaign').onclick=async()=>{try{const j=await saveCampaign(true);status(`任务已开始发送，共 ${j.total} 位收件人`);resetCampaign();await Promise.all([loadCampaigns(),loadSummary()])}catch(x){status(x.message,false)}};$('#reset-campaign').onclick=resetCampaign;$('#refresh-campaigns').onclick=()=>Promise.all([loadCampaigns(),loadSummary()]).catch(x=>status(x.message,false));
$('#create-group').onclick=async()=>{try{await api('api/marketing/groups',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({name:$('#group-name').value,description:$('#group-description').value})});$('#group-name').value='';$('#group-description').value='';await loadGroups();status('联系人分组已创建')}catch(x){status(x.message,false)}};$('#import-contacts').onclick=async()=>{try{await api('api/marketing/contacts/import',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({group_id:$('#contact-group').value||null,contacts:$('#contact-input').value})});$('#contact-input').value='';await Promise.all([loadGroups(),loadContacts(),loadSummary()]);status('联系人导入完成')}catch(x){status(x.message,false)}};$('#contact-filter').onchange=()=>loadContacts().catch(x=>status(x.message,false));$('#refresh-contacts').onclick=()=>loadContacts().catch(x=>status(x.message,false));$('#select-contacts').onchange=e=>$$('[data-contact-email]').forEach(x=>x.checked=e.target.checked);$('#delete-contacts').onclick=async()=>{const emails=$$('[data-contact-email]:checked').map(x=>x.dataset.contactEmail);if(!emails.length){status('请先选择联系人',false);return}if(!confirm(`确定删除 ${emails.length} 个联系人吗？`))return;try{await api('api/marketing/contacts',{method:'DELETE',headers:{'content-type':'application/json'},body:JSON.stringify({emails})});await Promise.all([loadGroups(),loadContacts(),loadSummary()]);status('联系人已删除')}catch(x){status(x.message,false)}};
$('#save-template').onclick=async()=>{try{await api('api/marketing/templates',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({id:$('#template-id').value||null,name:$('#template-name').value,subject:$('#template-subject').value,text:$('#template-text').value,html:$('#template-html').innerHTML})});clearTemplate();await loadTemplates();status('模板已保存')}catch(x){status(x.message,false)}};function clearTemplate(){$('#template-id').value='';$('#template-name').value='';$('#template-subject').value='';$('#template-text').value='';$('#template-html').innerHTML=''}$('#clear-template').onclick=clearTemplate;
$('#create-api-key').onclick=async()=>{try{const j=await api('api/marketing/api-keys',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({name:$('#api-name').value,sender:$('#api-sender').value})});$('#api-name').value='';$('#new-api-key').innerHTML=`<div class="secret"><b>请立即保存 API 密钥：</b><br><code>${esc(j.key)}</code></div>`;await loadApiKeys();status('API 密钥已创建')}catch(x){status(x.message,false)}};$('#refresh-api-keys').onclick=()=>loadApiKeys().catch(x=>status(x.message,false));
document.addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;try{if(b.dataset.templateEdit){const x=templates.find(t=>String(t.id)===b.dataset.templateEdit);if(x){$('#template-id').value=x.id;$('#template-name').value=x.name;$('#template-subject').value=x.subject;$('#template-text').value=x.text_body;$('#template-html').innerHTML=x.html_body;document.querySelector('[data-tab="templates"]').click()}}else if(b.dataset.templateDelete){if(!confirm('确定删除此模板吗？'))return;await api('api/marketing/templates/'+b.dataset.templateDelete,{method:'DELETE'});await loadTemplates();status('模板已删除')}else if(b.dataset.campaignAction){await api('api/marketing/campaigns/'+b.dataset.campaignId+'/action',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({action:b.dataset.campaignAction})});await loadCampaigns();status('任务状态已更新')}else if(b.dataset.campaignDelete){if(!confirm('确定删除此任务吗？'))return;await api('api/marketing/campaigns/'+b.dataset.campaignDelete,{method:'DELETE'});await loadCampaigns();status('任务已删除')}else if(b.dataset.campaignLogs){const j=await api('api/marketing/campaigns/'+b.dataset.campaignLogs+'/logs');const c=campaigns.find(x=>String(x.id)===b.dataset.campaignLogs);$('#logs-title').textContent=c?`任务记录：${c.name}`:'任务记录';$('#logs-list').innerHTML=j.logs.length?j.logs.map(x=>`<tr><td>${esc(x.email)}</td><td>${x.status==='sent'?'<span class="pill">成功</span>':x.status==='pending'?'<span class="pill gray">待发送</span>':'<span class="pill red">失败</span>'}</td><td>${esc(x.sent_at||'-')}</td><td>${esc(x.opened_at||'-')}</td><td>${esc(x.clicked_at||'-')}</td><td>${esc(x.error||'-')}</td></tr>`).join(''):'<tr><td colspan="6" class="empty">暂无记录</td></tr>';$('#logs-modal').classList.remove('hidden')}else if(b.dataset.apiDelete){if(!confirm('停用此 API 密钥吗？'))return;await api('api/marketing/api-keys/'+b.dataset.apiDelete,{method:'DELETE'});await loadApiKeys();status('API 密钥已停用')}}catch(x){status(x.message,false)}});$('#close-logs').onclick=()=>$('#logs-modal').classList.add('hidden');$('#logs-modal').onclick=e=>{if(e.target.id==='logs-modal')$('#logs-modal').classList.add('hidden')};
Promise.all([loadMailboxes(),loadGroups(),loadTemplates(),loadCampaigns(),loadContacts(),loadApiKeys(),loadSummary()]).then(()=>{status('已连接');updatePreview()}).catch(x=>status(x.message,false));
</script></body></html>"""


API_HTML = r"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>发件 API</title>
<style>
:root{color-scheme:light;--ink:#24303a;--muted:#768590;--line:#e1e7eb;--green:#18a34a;--green-dark:#0f873d;--green-soft:#e7f6ec;--danger:#d93636;--bg:#f3f6f8;--card:#fff}*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:14px system-ui,-apple-system,"Segoe UI",sans-serif}header{padding:18px 24px 12px;background:#fff;border-bottom:1px solid var(--line)}header h1{margin:0;font-size:22px}.crumb{margin:0 0 12px;color:var(--muted)}main{max-width:1800px;margin:0 auto;padding:18px 20px 32px}.filters{display:flex;align-items:center;gap:10px;flex-wrap:wrap;background:#fff;border:1px solid var(--line);border-radius:6px;padding:14px;margin-bottom:18px}.filters label{color:var(--muted);white-space:nowrap}.filters select,.filters input{height:36px;border:1px solid #cbd6dc;border-radius:4px;background:#fff;padding:0 10px;font:inherit}.filters select{min-width:112px}.filters input{width:142px}.filters input.search{width:210px}.filters button,.toolbar button,.modal-actions button{height:36px;border:1px solid var(--green);border-radius:4px;background:#fff;color:var(--green);padding:0 15px;cursor:pointer;font:inherit}.filters button.primary,.toolbar button.primary,.modal-actions button.primary{background:var(--green);color:#fff}.filters button:hover,.toolbar button:hover,.modal-actions button:hover{border-color:var(--green-dark);background:var(--green-soft)}.filters button.primary:hover,.toolbar button.primary:hover,.modal-actions button.primary:hover{background:var(--green-dark);color:#fff}.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-bottom:18px}.stat{background:var(--card);border:1px solid var(--line);border-radius:6px;padding:18px 20px}.stat-title{color:var(--muted);margin-bottom:9px}.stat-title span{margin-left:6px}.stat-value{font-size:28px;font-weight:650}.toolbar{display:flex;align-items:center;gap:10px;margin-bottom:12px}.toolbar .help{color:var(--muted);text-decoration:none}.table-wrap{overflow:auto;background:#fff;border:1px solid var(--line);border-radius:6px}table{width:100%;min-width:1160px;border-collapse:collapse}th,td{text-align:left;padding:12px 10px;border-bottom:1px solid #edf1f3;vertical-align:middle;white-space:nowrap}th{color:#52616d;background:#fafbfc;font-weight:600}tbody tr:last-child td{border-bottom:0}.api-key{display:inline-flex;align-items:center;gap:7px;max-width:350px}.api-key code{display:inline-block;max-width:300px;overflow:hidden;text-overflow:ellipsis;vertical-align:middle;color:#52616d}.copy{border:0;background:transparent;color:var(--green);cursor:pointer;padding:2px}.metric{font-variant-numeric:tabular-nums}.tag{display:inline-block;padding:4px 9px;border-radius:4px;background:var(--green-soft);color:#12813c;font-size:12px}.tag.gray{background:#f0f3f5;color:#697781}.actions{display:flex;align-items:center;gap:10px}.actions button,button.actions-link{border:0!important;background:transparent!important;color:var(--accent,var(--green))!important;padding:0!important;min-height:0!important;cursor:pointer;font:inherit;font-weight:600;text-align:left}button.actions-link:hover{text-decoration:underline}.actions button.danger{color:var(--danger)}.empty{padding:34px!important;text-align:center;color:var(--muted)}.pager{display:flex;justify-content:flex-end;align-items:center;gap:10px;padding:12px 0;color:var(--muted)}.pager button{border:1px solid var(--line);background:#fff;border-radius:4px;padding:6px 10px;cursor:pointer}.pager button:disabled{opacity:.45;cursor:not-allowed}.status{min-height:20px;margin:4px 0 10px;color:var(--muted)}.status.error{color:var(--danger)}.status.ok{color:#087443}.modal{position:fixed;inset:0;z-index:20;display:flex;align-items:center;justify-content:center;padding:18px;background:rgba(20,30,38,.52)}.modal.hidden{display:none}.modal-box{width:min(760px,100%);max-height:calc(100vh - 36px);overflow:auto;background:#fff;border-radius:7px;padding:20px;box-shadow:0 18px 60px rgba(0,0,0,.25)}.modal-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px}.modal-head h2{margin:0;font-size:18px}.close{border:0;background:#eef2f4;border-radius:4px;padding:4px 10px;font-size:20px;cursor:pointer}.form-grid{display:grid;grid-template-columns:1fr 1fr;gap:0 14px}.form-grid .full{grid-column:1/-1}label.field{display:block;color:#52616d;margin:11px 0 6px}input.field,select.field{width:100%;height:38px;border:1px solid #cbd6dc;border-radius:4px;padding:0 10px;background:#fff;font:inherit}.switch-row{display:flex;align-items:center;gap:16px;flex-wrap:wrap;margin-top:12px}.switch-row label{display:flex;align-items:center;gap:6px}.switch-row input{width:auto}.advanced{margin-top:14px;border-top:1px solid var(--line);padding-top:12px}.advanced summary{cursor:pointer;color:var(--green);font-weight:600}.modal-actions{display:flex;justify-content:flex-end;gap:9px;margin-top:18px}.modal-actions button.secondary{border-color:var(--line);color:#52616d}.secret{margin-top:12px;padding:12px;background:#fff8df;border:1px solid #ead38a;border-radius:4px;word-break:break-all}.command{white-space:pre-wrap;word-break:break-word;background:#17212b;color:#e9f2f6;border-radius:4px;padding:13px;min-height:120px}.test-result{min-height:22px;margin-top:10px}.test-result.error{color:var(--danger)}.test-result.ok{color:#087443}@media(max-width:950px){.stats{grid-template-columns:repeat(2,1fr)}}@media(max-width:620px){main{padding:12px}.stats{grid-template-columns:1fr}.filters{align-items:stretch}.filters>*{width:100%!important}.form-grid{grid-template-columns:1fr}.form-grid .full{grid-column:auto}.modal{padding:0}.modal-box{height:100%;max-height:none;border-radius:0}.toolbar{align-items:stretch;flex-wrap:wrap}.toolbar button{flex:1}}
</style></head><body><header><p class="crumb">中控菜单　/　发件 API</p><h1>发件 API</h1></header><main><div id="status" class="status"></div><section class="filters"><label>时间范围：</label><select id="time-range"><option value="7">近7天</option><option value="30">近30天</option><option value="all">全部</option><option value="custom">自定义</option></select><input id="start-date" type="date"><span>至</span><input id="end-date" type="date"><label>状态：</label><select id="active-filter"><option value="-1">全部</option><option value="1">可用</option><option value="0">停用</option></select><label>搜索：</label><input id="keyword" class="search" placeholder="请输入 API 名称"><button id="search">查询</button><button id="refresh-data">刷新数据</button></section><section class="stats"><div class="stat"><div class="stat-title">✈<span>发送总量</span></div><div id="stat-total" class="stat-value">0</div></div><div class="stat"><div class="stat-title">✉<span>平均打开率</span></div><div id="stat-open" class="stat-value">0%</div></div><div class="stat"><div class="stat-title">↗<span>平均点击率</span></div><div id="stat-click" class="stat-value">0%</div></div><div class="stat"><div class="stat-title">⊘<span>平均退信率</span></div><div id="stat-bounce" class="stat-value">0%</div></div></section><div class="toolbar"><button id="new-api" class="primary">新建 API</button><span class="help" title="发信：POST /mail-control/api/v1/send · 查信：GET /mail-control/api/v1/mails · 提取验证码：GET /mail-control/api/v1/code（请求头 X-API-Key）">接口：POST /api/v1/send · GET /api/v1/mails · GET /api/v1/code</span></div><div class="table-wrap"><table><thead><tr><th>API 名称</th><th>API 密钥</th><th>发送量</th><th>打开率</th><th>点击率</th><th>退信率</th><th>状态</th><th>操作</th></tr></thead><tbody id="api-list"></tbody></table></div><div class="pager"><button id="prev-page">‹</button><span id="page-info">1 / 1</span><button id="next-page">›</button><select id="page-size"><option value="10">10 / 页</option><option value="20">20 / 页</option><option value="50">50 / 页</option></select><span id="total-info">Total 0</span></div></main><div id="api-modal" class="modal hidden"><div class="modal-box"><div class="modal-head"><h2 id="api-modal-title">新建 API</h2><button class="close" data-close="api-modal">×</button></div><form id="api-form"><input id="api-id" type="hidden"><div class="form-grid"><div><label class="field">API 名称</label><input id="api-name" class="field" required placeholder="例如：Welcome"></div><div><label class="field">发件人</label><select id="api-sender" class="field" required></select></div><div><label class="field">显示名称</label><input id="api-sender-name" class="field" placeholder="例如：品牌名称"></div><div><label class="field">主题</label><input id="api-subject" class="field" placeholder="请输入邮件主题"></div><div><label class="field">邮件模板</label><select id="api-template" class="field"><option value="0">请选择邮件模板</option></select></div><div><label class="field">联系人分组</label><select id="api-group" class="field"><option value="0">不使用分组</option></select></div></div><div class="switch-row"><label><input id="api-active" type="checkbox" checked>启用 API</label><label><input id="api-can-read" type="checkbox">允许查信与提取验证码（GET /api/v1/mails、/api/v1/code）</label></div><div id="read-scope-row" class="hidden"><label class="field">允许读取的邮箱范围（留空仅限上方发件人邮箱；填 <code>*</code> 允许全站；支持 <code>*@域名</code> 或多个邮箱逗号分隔）</label><input id="api-read-mailboxes" class="field" placeholder="例如：* 或 *@qnns.de, support@665321.xyz"></div><details class="advanced"><summary>高级功能</summary><div class="form-grid"><div><label class="field">IP 白名单</label><input id="api-ip" class="field" placeholder="例如：203.0.113.10, 203.0.113.0/24"></div><div><label class="field">过期时间</label><input id="api-expires" class="field" type="datetime-local"></div></div><div class="switch-row"><label><input id="api-unsubscribe" type="checkbox" checked>退订链接</label><label><input id="api-track-open" type="checkbox" checked>打开统计</label><label><input id="api-track-click" type="checkbox" checked>点击统计</label></div><div id="reset-key-row" class="switch-row hidden"><label><input id="api-reset-key" type="checkbox">保存时重置 API 密钥</label></div></details><div class="modal-actions"><button type="button" class="secondary" data-close="api-modal">取消</button><button type="submit" class="primary">保存</button></div></form><div id="new-secret" class="secret hidden"></div></div></div><div id="test-modal" class="modal hidden"><div class="modal-box"><div class="modal-head"><h2>Test API</h2><button class="close" data-close="test-modal">×</button></div><label class="field">测试邮件</label><input id="test-recipient" class="field" type="email" placeholder="请输入测试邮箱"><label class="field">Command</label><pre id="test-command" class="command"></pre><div class="modal-actions"><button id="copy-command" type="button" class="secondary">复制命令</button><button id="send-test" type="button" class="primary">发送测试邮件</button></div><div id="test-result" class="test-result"></div></div></div><script>
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])),apiRoot=location.pathname.replace(/\/marketing(?:\/manage)?\/?$/,'/');let rows=[],groups=[],templates=[],rawKeys={},activeTest=null,state={page:1,pageSize:10,total:0};
async function api(path,options){const r=await fetch(apiRoot+path,options);const j=await r.json().catch(()=>({error:r.statusText}));if(!r.ok)throw Error(j.error||r.statusText);return j}
function status(message,kind=''){const el=$('#status');el.textContent=message;el.className='status '+kind}
function localDate(value){const d=value?new Date(value):new Date();return new Date(d.getTime()-d.getTimezoneOffset()*60000).toISOString().slice(0,10)}
function setDateRange(){const type=$('#time-range').value;const end=new Date();const start=new Date();if(type==='7')start.setDate(end.getDate()-6);if(type==='30')start.setDate(end.getDate()-29);$('#start-date').disabled=type!=='custom';$('#end-date').disabled=type!=='custom';if(type==='all'){$('#start-date').value='';$('#end-date').value=''}else if(type!=='custom'){$('#start-date').value=localDate(start);$('#end-date').value=localDate(end)}}
function rangeParams(){return new URLSearchParams({start_time:$('#start-date').value,end_time:$('#end-date').value})}
function percent(value){return `${Number(value||0).toFixed(2).replace(/\.00$/,'')}%`}
function renderStats(x){$('#stat-total').textContent=Number(x.total_send||0).toLocaleString();$('#stat-open').textContent=percent(x.avg_open_rate);$('#stat-click').textContent=percent(x.avg_click_rate);$('#stat-bounce').textContent=percent(x.avg_bounce_rate)}
function renderRows(){const body=$('#api-list');if(!rows.length){body.innerHTML='<tr><td colspan="8" class="empty">暂无发件 API</td></tr>';return}body.innerHTML=rows.map(x=>{const key=rawKeys[x.id]||x.api_key||'未保存完整密钥';return `<tr><td><button class="actions-link" data-edit="${x.id}">${esc(x.api_name)}</button></td><td><span class="api-key"><code>${esc(key)}</code><button class="copy" data-copy-key="${x.id}" title="复制 API 密钥">▢</button></span></td><td class="metric">${Number(x.send_count||0).toLocaleString()}</td><td class="metric">${percent(x.open_rate)}</td><td class="metric">${percent(x.click_rate)}</td><td class="metric">${percent(x.bounce_rate)}</td><td><span class="tag ${x.active?'':'gray'}">${x.active?'可用':'停用'}</span> ${x.can_read?'<span class="tag" title="支持查信与验证码提取: '+esc(x.read_mailboxes||x.addresser)+'">查信+发信</span>':''}</td><td><div class="actions"><button data-test="${x.id}">测试</button><button data-edit="${x.id}">编辑</button><button class="danger" data-delete="${x.id}">删除</button></div></td></tr>`}).join('')}
function renderPager(){const pages=Math.max(1,Math.ceil(state.total/state.pageSize));$('#page-info').textContent=`${state.page} / ${pages}`;$('#total-info').textContent=`Total ${state.total}`;$('#prev-page').disabled=state.page<=1;$('#next-page').disabled=state.page>=pages}
async function load(){try{status('正在加载...');const range=rangeParams();const common=`${range.toString()}&keyword=${encodeURIComponent($('#keyword').value.trim())}&active=${encodeURIComponent($('#active-filter').value)}&page=${state.page}&page_size=${state.pageSize}`;const [overview,list]=await Promise.all([api('api/marketing/api-overview?'+range.toString()),api('api/marketing/api-keys?'+common)]);renderStats(overview);rows=list.api_keys||list.list||[];state.total=Number(list.total||0);renderRows();renderPager();status(`已更新 ${new Date().toLocaleTimeString()}`,'ok')}catch(e){status(e.message,'error')}}
async function loadOptions(){const [m,g,t]=await Promise.all([api('api/mailboxes'),api('api/marketing/groups'),api('api/marketing/templates')]);$('#api-sender').innerHTML=m.mailboxes.map(x=>`<option value="${esc(x)}">${esc(x)}</option>`).join('');groups=g.groups||[];templates=t.templates||[];$('#api-group').innerHTML='<option value="0">不使用分组</option>'+groups.map(x=>`<option value="${x.id}">${esc(x.name)}（${x.active}）</option>`).join('');$('#api-template').innerHTML='<option value="0">请选择邮件模板</option>'+templates.map(x=>`<option value="${x.id}">${esc(x.name)}</option>`).join('')}
function syncReadRow(){$('#read-scope-row').classList.toggle('hidden',!$('#api-can-read').checked)}
function resetForm(){['#api-id','#api-name','#api-sender-name','#api-subject','#api-ip','#api-expires','#api-read-mailboxes'].forEach(id=>$(id).value='');$('#api-group').value='0';$('#api-template').value='0';$('#api-active').checked=true;$('#api-can-read').checked=false;syncReadRow();$('#api-unsubscribe').checked=true;$('#api-track-open').checked=true;$('#api-track-click').checked=true;$('#api-reset-key').checked=false;$('#new-secret').classList.add('hidden');$('#reset-key-row').classList.add('hidden');$('#api-modal-title').textContent='新建 API'}
function openForm(row){resetForm();if(row){$('#api-modal-title').textContent='编辑 API';$('#api-id').value=row.id;$('#api-name').value=row.api_name||'';$('#api-sender').value=row.addresser||'';$('#api-sender-name').value=row.full_name||'';$('#api-subject').value=row.subject||'';$('#api-template').value=String(row.template_id||0);$('#api-group').value=String(row.group_id||0);$('#api-active').checked=!!row.active;$('#api-can-read').checked=!!row.can_read;$('#api-read-mailboxes').value=row.read_mailboxes||'';syncReadRow();$('#api-unsubscribe').checked=!!row.unsubscribe;$('#api-track-open').checked=!!row.track_open;$('#api-track-click').checked=!!row.track_click;$('#api-ip').value=(row.ip_whitelist||[]).join(', ');$('#api-expires').value=(()=>{if(!row.expires_at)return '';const d=new Date(row.expires_at);if(isNaN(d.getTime()))return '';return new Date(d.getTime()-d.getTimezoneOffset()*60000).toISOString().slice(0,16)})();$('#reset-key-row').classList.remove('hidden')}$('#api-modal').classList.remove('hidden')}
function commandText(){const recipient=$('#test-recipient').value.trim()||'$email';const key=rawKeys[activeTest?.id]||activeTest?.api_key||'<创建时保存的完整密钥>';const basePub=location.origin+'/mail-control/api/v1';let cmd=`# 1. 发送邮件 API\ncurl -k -X POST '${basePub}/send' \\\n  -H 'X-API-Key: ${key}' \\\n  -H 'Content-Type: application/json' \\\n  -d '{"recipient": "${recipient}"}'`;if(activeTest?.can_read){const box=$('#test-recipient').value.trim()||activeTest?.addresser||'user@example.com';cmd+=`\n\n# 2. 自动提取最新验证码 / 验证链接 API\ncurl -k '${basePub}/code?mailbox=${encodeURIComponent(box)}' \\\n  -H 'X-API-Key: ${key}'`}return cmd}
function openTest(row){activeTest=row;$('#test-recipient').value='';$('#test-result').textContent='';$('#test-result').className='test-result';$('#test-command').textContent=commandText();$('#test-modal').classList.remove('hidden')}
$('#time-range').onchange=()=>{setDateRange();state.page=1;load()};$('#search').onclick=()=>{state.page=1;load()};$('#refresh-data').onclick=()=>load();$('#keyword').onkeydown=e=>{if(e.key==='Enter'){$('#search').click()}};$('#start-date').onchange=()=>{$('#time-range').value='custom';state.page=1;load()};$('#end-date').onchange=()=>{$('#time-range').value='custom';state.page=1;load()};$('#page-size').onchange=e=>{state.pageSize=Number(e.target.value);state.page=1;load()};$('#prev-page').onclick=()=>{if(state.page>1){state.page--;load()}};$('#next-page').onclick=()=>{if(state.page<Math.ceil(state.total/state.pageSize)){state.page++;load()}};$('#api-can-read').onchange=syncReadRow;$('#new-api').onclick=()=>openForm(null);$('#test-recipient').oninput=()=>$('#test-command').textContent=commandText();
$('#api-template').onchange=()=>{const x=templates.find(t=>String(t.id)===$('#api-template').value);if(x){if(!$('#api-subject').value)$('#api-subject').value=x.subject||''}};
$('#api-form').onsubmit=async e=>{e.preventDefault();const templateId=Number($('#api-template').value||0);if(!$('#api-can-read').checked&&!templateId&&!$('#api-subject').value.trim()){status('请选择邮件模板或填写主题（或勾选查信权限）','error');return}const payload={name:$('#api-name').value,sender:$('#api-sender').value,sender_name:$('#api-sender-name').value,subject:$('#api-subject').value,template_id:templateId,group_id:Number($('#api-group').value||0),active:$('#api-active').checked,can_read:$('#api-can-read').checked,read_mailboxes:$('#api-read-mailboxes').value.trim(),unsubscribe:$('#api-unsubscribe').checked,track_open:$('#api-track-open').checked,track_click:$('#api-track-click').checked,ip_whitelist:$('#api-ip').value,expires_at:$('#api-expires').value?new Date($('#api-expires').value).toISOString():'',reset_key:$('#api-reset-key').checked};try{const id=$('#api-id').value;const j=await api(id?'api/marketing/api-keys/'+id:'api/marketing/api-keys',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(payload)});if(j.key){rawKeys[j.id||id]=j.key;$('#new-secret').textContent='请立即保存新的 API 密钥：'+j.key;$('#new-secret').classList.remove('hidden')}await load();if(!j.key)$('#api-modal').classList.add('hidden');else status('API 已保存，请先保存密钥','ok')}catch(x){status(x.message,'error')}};
document.addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;try{if(b.dataset.close){const modal=document.getElementById(b.dataset.close);if(modal)modal.classList.add('hidden')}else if(b.dataset.edit){openForm(rows.find(x=>String(x.id)===b.dataset.edit))}else if(b.dataset.test){openTest(rows.find(x=>String(x.id)===b.dataset.test))}else if(b.dataset.delete){if(!confirm('确定停用此 API 吗？'))return;await api('api/marketing/api-keys/'+b.dataset.delete,{method:'DELETE'});await load()}else if(b.dataset.copyKey){const key=rawKeys[b.dataset.copyKey];if(!key){status('完整密钥仅在创建或重置时显示，请使用已保存的密钥','error');return}await navigator.clipboard.writeText(key);status('API 密钥已复制','ok')}else if(b.id==='copy-command'){await navigator.clipboard.writeText($('#test-command').textContent);$('#test-result').textContent='命令已复制'}else if(b.id==='send-test'){const to=$('#test-recipient').value.trim();if(!to){$('#test-result').textContent='请输入测试邮箱';$('#test-result').className='test-result error';return}const j=await api('api/marketing/api-keys/'+activeTest.id+'/test',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({recipient:to})});$('#test-result').textContent=j.sent?'测试邮件已发送':'测试邮件已提交';$('#test-result').className='test-result ok';await load()}}catch(x){if(b.id==='send-test'){$('#test-result').textContent=x.message;$('#test-result').className='test-result error'}else status(x.message,'error')}});
document.querySelectorAll('.modal').forEach(modal=>modal.addEventListener('click',e=>{if(e.target===modal)modal.classList.add('hidden')}));document.addEventListener('keydown',e=>{if(e.key==='Escape')document.querySelectorAll('.modal:not(.hidden)').forEach(modal=>modal.classList.add('hidden'))});setDateRange();Promise.all([loadOptions(),load()]).catch(e=>status(e.message,'error'));
</script></body></html>"""


MARKETING_LIST_HTML = r"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>邮件营销</title>
<style>
:root{color-scheme:light;--ink:#1e2933;--muted:#70808c;--line:#e3e9ed;--green:#18a34a;--green-soft:#e7f6ec;--danger:#db3d3d;--bg:#fff}*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:14px system-ui,-apple-system,"Segoe UI",sans-serif}header{padding:18px 24px 12px;border-bottom:1px solid var(--line)}header h1{font-size:20px;margin:0}.crumb{color:var(--muted);margin:0 0 15px}.tabs{height:42px;padding:0 24px;border-bottom:1px solid var(--line)}.tabs a{display:inline-block;height:42px;padding:12px 2px 10px;color:var(--green);border-bottom:2px solid var(--green);text-decoration:none;font-weight:600}main{padding:14px 24px 30px}.toolbar{display:flex;gap:10px;align-items:center;justify-content:space-between;margin-bottom:12px}.toolbar-left,.toolbar-right{display:flex;gap:8px;align-items:center}.toolbar button{border:0;border-radius:4px;padding:8px 15px;background:var(--green);color:#fff;cursor:pointer}.toolbar button.secondary{background:#fff;color:var(--green);border:1px solid var(--green)}.toolbar input{width:240px;border:1px solid var(--line);border-radius:4px;padding:8px 10px}.table-wrap{overflow:auto}table{width:100%;border-collapse:collapse;min-width:1120px}th,td{text-align:left;padding:11px 8px;border-bottom:1px solid #eef1f3;vertical-align:middle;white-space:nowrap}th{background:#fafbfc;color:#52616d;font-weight:600;font-size:13px}.muted{color:var(--muted)}.success{color:var(--green)}.failure{color:var(--danger)}.status{display:inline-block;padding:3px 8px;border-radius:3px;background:var(--green-soft);color:#11823b;font-size:12px}.status.gray{background:#f1f3f5;color:#677581}.progress{width:126px;height:12px;background:#e8edf0;border-radius:8px;overflow:hidden}.progress span{display:block;height:100%;background:var(--green);text-align:center;color:#fff;font-size:9px;line-height:12px}.actions{display:flex;gap:8px}.actions button{border:0;background:transparent;color:var(--green);padding:0;cursor:pointer}.actions button.danger{color:var(--danger)}.empty{text-align:center;color:var(--muted);padding:35px}.modal{position:fixed;inset:0;background:rgba(20,30,38,.5);display:flex;align-items:center;justify-content:center;padding:16px}.modal.hidden{display:none}.modal-box{background:#fff;width:min(950px,100%);max-height:calc(100vh - 32px);overflow:auto;padding:18px;border-radius:6px}.modal-head{display:flex;justify-content:space-between;align-items:center}.modal-head button{border:0;background:#eef2f4;padding:4px 10px;border-radius:4px;font-size:20px}.error{color:var(--danger)}@media(max-width:800px){main{padding:12px}.toolbar{align-items:stretch;flex-direction:column}.toolbar-right,.toolbar input{width:100%}.toolbar input{flex:1}}
</style></head><body><header><p class="crumb">邮件营销</p><h1>邮件营销</h1></header><div class="tabs"><a href="./">任务</a> <a href="./?tab=templates" style="color:var(--muted);border-bottom-color:transparent;margin-left:18px;font-weight:400">模板管理</a> <a href="./?tab=contacts" style="color:var(--muted);border-bottom-color:transparent;margin-left:18px;font-weight:400">联系人管理</a></div><main><div id="status" class="muted"></div><div class="toolbar"><div class="toolbar-left"><button id="add-task">添加任务</button></div><div class="toolbar-right"><input id="search" placeholder="搜索邮件主题"><button id="refresh" class="secondary">刷新</button></div></div><div class="table-wrap"><table><thead><tr><th>时间</th><th>邮件主题</th><th>发件人</th><th>收件人</th><th>成功</th><th>失败</th><th>状态</th><th>备注</th><th>预计完成时间</th><th>进度</th><th>操作</th></tr></thead><tbody id="task-list"></tbody></table></div></main><div id="logs-modal" class="modal hidden"><div class="modal-box"><div class="modal-head"><h2 id="logs-title">任务记录</h2><button id="close-logs">×</button></div><div class="table-wrap"><table><thead><tr><th>收件人</th><th>状态</th><th>发送时间</th><th>打开</th><th>点击</th><th>错误</th></tr></thead><tbody id="logs-list"></tbody></table></div></div></div><script>
const $=s=>document.querySelector(s),esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])),apiRoot=location.pathname.replace(/\/marketing(?:\/manage)?\/?$/,'/');let tasks=[];
async function api(path,options){const r=await fetch(apiRoot+path,options);const j=await r.json().catch(()=>({error:r.statusText}));if(!r.ok)throw Error(j.error||r.statusText);return j}
const labels={draft:'草稿',scheduled:'待发送',sending:'发送中',paused:'已暂停',completed:'已完成',canceled:'已取消'};
function time(value){return value?String(value).replace('T',' ').replace('+00:00',''):'--'}
function render(){const q=$('#search').value.trim().toLowerCase();const rows=tasks.filter(x=>!q||[x.name,x.subject,x.sender,x.note].some(v=>String(v||'').toLowerCase().includes(q)));$('#task-list').innerHTML=rows.length?rows.map(x=>{const done=Number(x.sent||0)+Number(x.failed||0),pct=x.total?Math.min(100,Math.floor(done/x.total*100)):0;const finish=x.rate_per_minute&&x.total>done?new Date(Date.now()+Math.ceil((x.total-done)/x.rate_per_minute)*60000).toISOString():x.status==='completed'?x.finished_at:x.send_at;return `<tr><td>${esc(time(x.created_at))}</td><td>${esc(x.subject)}</td><td>${esc(x.sender_name||x.sender)}</td><td>${x.total}</td><td class="success">${x.sent||0}</td><td class="failure">${x.failed||0}</td><td><span class="status ${x.status==='draft'||x.status==='canceled'?'gray':''}">${labels[x.status]||x.status}</span></td><td class="muted">${esc(x.note||'--')}</td><td>${esc(time(finish))}</td><td><div class="progress"><span style="width:${pct}%">${pct}%</span></div></td><td><div class="actions"><button data-logs="${x.id}">分析</button>${['draft','scheduled','paused'].includes(x.status)?`<button data-start="${x.id}">${x.status==='paused'?'继续':'发送'}</button>`:''}${x.status==='sending'?`<button data-pause="${x.id}">暂停</button>`:''}<button data-copy="${x.id}">复制</button><button data-delete="${x.id}" class="danger">删除</button></div></td></tr>`}).join(''):'<tr><td colspan="11" class="empty">暂无营销任务</td></tr>'}
async function load(){const j=await api('api/marketing/campaigns');tasks=j.campaigns;render();$('#status').textContent=`共 ${tasks.length} 个任务`}
$('#add-task').onclick=()=>{location.href=location.pathname.replace(/\/?$/,'/task/')};$('#refresh').onclick=()=>load().catch(e=>{$('#status').textContent=e.message;$('#status').className='error'});$('#search').oninput=render;$('#close-logs').onclick=()=>$('#logs-modal').classList.add('hidden');$('#logs-modal').onclick=e=>{if(e.target.id==='logs-modal')$('#logs-modal').classList.add('hidden')};document.addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;try{if(b.dataset.logs){const j=await api('api/marketing/campaigns/'+b.dataset.logs+'/logs');const x=tasks.find(t=>String(t.id)===b.dataset.logs);$('#logs-title').textContent=x?'任务记录：'+x.name:'任务记录';$('#logs-list').innerHTML=j.logs.length?j.logs.map(r=>`<tr><td>${esc(r.email)}</td><td>${r.status==='sent'?'<span class="success">成功</span>':r.status==='pending'?'<span class="muted">待发送</span>':'<span class="failure">失败</span>'}</td><td>${esc(time(r.sent_at))}</td><td>${esc(time(r.opened_at))}</td><td>${esc(time(r.clicked_at))}</td><td>${esc(r.error||'--')}</td></tr>`).join(''):'<tr><td colspan="6" class="empty">暂无记录</td></tr>';$('#logs-modal').classList.remove('hidden')}else if(b.dataset.start||b.dataset.pause){await api('api/marketing/campaigns/'+(b.dataset.start||b.dataset.pause)+'/action',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({action:b.dataset.start?'start':'pause'})});await load()}else if(b.dataset.copy){location.href=location.pathname.replace(/\/?$/,'/task/')+'?copy='+b.dataset.copy}else if(b.dataset.delete){if(!confirm('确定删除此任务吗？'))return;await api('api/marketing/campaigns/'+b.dataset.delete,{method:'DELETE'});await load()}}catch(x){$('#status').textContent=x.message;$('#status').className='error'}});load().catch(e=>{$('#status').textContent=e.message;$('#status').className='error'});
</script></body></html>"""


MARKETING_TASK_HTML = r"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>添加任务</title>
<style>
:root{color-scheme:light;--ink:#1e2933;--muted:#70808c;--line:#e3e9ed;--green:#18a34a;--green-dark:#0f863c;--bg:#f3f6f8}*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:14px system-ui,-apple-system,"Segoe UI",sans-serif}header{padding:16px 22px 12px;background:#fff;border-bottom:1px solid var(--line)}header h1{font-size:20px;margin:0 0 6px}.crumb{color:var(--muted);margin:0}.back{float:right;color:var(--green);text-decoration:none;margin-top:-24px}main{max-width:1500px;margin:0 auto;padding:18px 20px 30px}.grid{display:grid;grid-template-columns:minmax(530px,1.05fr) minmax(430px,.95fr);gap:18px}.panel{background:#fff;border:1px solid var(--line);border-radius:6px;padding:18px;margin-bottom:16px}.panel h2{font-size:16px;margin:0 0 15px}.panel h3{font-size:14px;margin:17px 0 8px}.row{display:grid;grid-template-columns:1fr 1fr;gap:10px}.sender{display:grid;grid-template-columns:1fr 1fr;gap:10px}label{display:block;color:#52616d;margin:10px 0 6px}input,select,textarea{width:100%;border:1px solid #cad5db;border-radius:4px;padding:9px;font:inherit;background:#fff}textarea{min-height:100px;resize:vertical}.inline{display:flex;gap:8px;align-items:center}.inline select{flex:1}.inline button{white-space:nowrap}.toolbar{display:flex;gap:5px;flex-wrap:wrap;padding:6px;background:#f1f4f6;border:1px solid #cad5db;border-bottom:0;border-radius:4px 4px 0 0}.toolbar button{border:1px solid var(--line);background:#fff;color:var(--ink);border-radius:3px;padding:6px 10px;cursor:pointer}.editor{min-height:250px;border:1px solid #cad5db;border-radius:0 0 4px 4px;padding:11px;background:#fff;outline:none;overflow:auto}.editor:empty:before{content:attr(data-placeholder);color:#9aa6b2}.check-row{display:flex;gap:16px;flex-wrap:wrap;margin:12px 0}.check-row label,.radio-row label{display:flex;align-items:center;gap:6px;margin:0;color:var(--ink)}.check-row input,.radio-row input{width:auto}.radio-row{display:flex;gap:18px;flex-wrap:wrap;padding:8px 0}.custom-time{display:none}.custom-time.show{display:block}.preview-box{background:#f5f6f7;min-height:620px;padding:16px}.preview-meta{text-align:center;color:var(--muted);line-height:1.7;min-height:70px}.preview{width:100%;height:510px;border:1px solid var(--line);background:#fff;border-radius:4px}.actions{display:flex;gap:10px;justify-content:flex-end;flex-wrap:wrap}.actions button,.primary{border:0;border-radius:4px;padding:9px 18px;background:var(--green);color:#fff;cursor:pointer}.actions button:hover,.primary:hover{background:var(--green-dark)}.secondary{background:#eef2f4!important;color:#52616d!important}.status{min-height:20px;color:var(--muted)}.ok{color:#087443}.error{color:#c43131}.test-row{display:grid;grid-template-columns:1fr auto;gap:8px}.test-row button{border:1px solid var(--line);background:#fff;border-radius:4px;padding:8px 13px;cursor:pointer;white-space:nowrap}.hint{color:var(--muted);font-size:12px;margin:6px 0}.hidden{display:none}@media(max-width:950px){.grid{grid-template-columns:1fr}.preview-box{min-height:0}.row,.sender{grid-template-columns:1fr}}@media(max-width:560px){main{padding:10px}.panel{padding:13px}.back{float:none;display:block;margin:7px 0 0}}
</style></head><body><header><p class="crumb">任务　/　添加任务</p><h1>添加任务</h1><a class="back" href="../">返回任务列表</a></header><main><div id="status" class="status"></div><div class="grid"><div><section class="panel"><h2>任务设置</h2><label>发件人</label><div class="sender"><select id="sender-domain"></select><select id="sender-box"></select></div><div class="row"><div><label>显示名称</label><input id="sender-name" placeholder="请输入显示名称"></div><div><label>主题</label><input id="subject" placeholder="请输入邮件主题"></div></div><label>收件人</label><div class="inline"><select id="group"><option value="">请选择收件人分组</option></select><button type="button" id="new-group" class="secondary">创建</button></div><div id="recipient-count" class="hint">发送邮件（0 收件人）</div><label>邮件模板</label><div class="inline"><select id="template"><option value="">请选择邮件模板</option></select><button type="button" id="new-template" class="secondary">创建</button></div><div class="check-row"><label><input id="warmup" type="checkbox">关联 IP 预热系统</label><label><input id="unsubscribe" type="checkbox" checked>退订链接</label><label><input id="track-open" type="checkbox" checked>打开统计</label><label><input id="track-click" type="checkbox" checked>点击统计</label></div><h3>线程数</h3><div class="radio-row"><label><input type="radio" name="threads" value="0" checked>自动</label><label><input type="radio" name="threads" value="5">自定义</label><input id="rate" type="number" min="0" max="6000" value="0" placeholder="每分钟上限，0不限速" style="max-width:180px"></div><label>邮件内容</label><div class="toolbar"><button type="button" data-cmd="bold"><b>B</b></button><button type="button" data-cmd="italic"><i>I</i></button><button type="button" data-cmd="underline"><u>U</u></button><button type="button" id="insert-link">插入链接</button><button type="button" id="insert-image">插入图片</button></div><div id="editor" class="editor" contenteditable="true" data-placeholder="请输入邮件正文"></div></section><section class="panel"><h2>发送设置</h2><h3>发送时间</h3><div class="radio-row"><label><input type="radio" name="send-time" value="now" checked>立即发送</label><label><input type="radio" name="send-time" value="later">选择日期时间</label></div><div id="custom-time" class="custom-time"><input id="send-at" type="datetime-local"></div><label>备注</label><input id="note" placeholder="请输入备注"><h3>测试邮件</h3><div class="test-row"><input id="test-email" type="email" placeholder="请输入测试邮箱"><button id="send-test" type="button">发送测试邮件</button></div><div id="test-status" class="hint"></div><div class="actions" style="margin-top:18px"><button id="cancel" type="button" class="secondary">返回</button><button id="confirm" type="button" class="primary">确认</button></div></section></div><section class="panel preview-box"><div class="preview-meta"><div>发件人：<span id="preview-from">--</span></div><div>收件人：<span id="preview-to">--</span></div><div>主题：<span id="preview-subject">--</span></div></div><iframe id="preview" class="preview" sandbox="allow-popups"></iframe></section></div></main><script>
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])),apiRoot=location.pathname.replace(/\/marketing\/task\/?$/,'/');let boxes=[],groups=[],templates=[];
async function api(path,options){const r=await fetch(apiRoot+path,options);const j=await r.json().catch(()=>({error:r.statusText}));if(!r.ok)throw Error(j.error||r.statusText);return j}
function selectedSender(){return $('#sender-box').value||''}function selectedThreads(){return Number(($('input[name="threads"]:checked')||{}).value||0)}function updatePreview(){const sender=selectedSender(),body=$('#editor').innerHTML.trim();$('#preview-from').textContent=$('#sender-name').value?$('#sender-name').value+' <'+sender+'>':sender||'--';$('#preview-to').textContent=$('#group').selectedOptions[0]?.textContent||'--';$('#preview-subject').textContent=$('#subject').value||'--';MailViewer.preview($('#preview'),body)}
function populateSenders(){const domains=[...new Set(boxes.map(x=>x.split('@').slice(-1)[0]))].sort();$('#sender-domain').innerHTML=domains.map(x=>`<option value="${esc(x)}">${esc(x)}</option>`).join('');function change(){const d=$('#sender-domain').value;const filtered=boxes.filter(x=>x.endsWith('@'+d));$('#sender-box').innerHTML=filtered.map(x=>`<option value="${esc(x)}">${esc(x.split('@')[0])}</option>`).join('');updatePreview()}$('#sender-domain').onchange=change;$('#sender-box').onchange=updatePreview;change()}
async function loadData(){const [m,g,t]=await Promise.all([api('api/mailboxes'),api('api/marketing/groups'),api('api/marketing/templates')]);boxes=m.mailboxes;groups=g.groups;templates=t.templates;populateSenders();$('#group').innerHTML='<option value="">请选择收件人分组</option>'+groups.map(x=>`<option value="${x.id}">${esc(x.name)}（${x.active}）</option>`).join('');$('#template').innerHTML='<option value="">请选择邮件模板</option>'+templates.map(x=>`<option value="${x.id}">${esc(x.name)}</option>`).join('');$('#group').onchange=async()=>{const x=groups.find(v=>String(v.id)===$('#group').value);$('#recipient-count').textContent=x?`发送邮件（${x.active} 收件人）`:'发送邮件（0 收件人）';updatePreview()};$('#template').onchange=()=>{const x=templates.find(v=>String(v.id)===$('#template').value);if(x){$('#subject').value=x.subject;$('#editor').innerHTML=x.html_body||`<pre>${esc(x.text_body)}</pre>`;updatePreview()}}}
async function loadCopy(){const id=new URLSearchParams(location.search).get('copy');if(!id)return;const x=(await api('api/marketing/campaigns')).campaigns.find(v=>String(v.id)===id);if(!x)return;$('#sender-domain').value=x.sender.split('@').slice(-1)[0];$('#sender-domain').dispatchEvent(new Event('change'));$('#sender-box').value=x.sender;$('#sender-name').value=x.sender_name||'';$('#subject').value=x.subject;$('#group').value=x.group_id||'';$('#rate').value=x.rate_per_minute||0;$('#warmup').checked=!!x.warmup;const tr=document.querySelector(`input[name="threads"][value="${x.threads?5:0}"]`);if(tr)tr.checked=true;$('#unsubscribe').checked=!!x.unsubscribe;$('#track-open').checked=!!x.track_open;$('#track-click').checked=!!x.track_click;$('#editor').innerHTML=x.html_body||`<pre>${esc(x.text_body)}</pre>`;$('#note').value=x.note||'';$('#recipient-count').textContent=x.total?`发送邮件（${x.total} 收件人）`:'发送邮件（0 收件人）';updatePreview()}
function payload(){const later=$('input[name="send-time"]:checked').value==='later';return {name:$('#subject').value||'营销任务',from:selectedSender(),sender_name:$('#sender-name').value,subject:$('#subject').value,group_id:$('#group').value||null,template_id:$('#template').value||null,html:$('#editor').innerHTML,text:$('#editor').innerText,unsubscribe:$('#unsubscribe').checked,warmup:$('#warmup').checked,track_open:$('#track-open').checked,track_click:$('#track-click').checked,threads:selectedThreads(),rate_per_minute:Number($('#rate').value||0),send_at:later&&$('#send-at').value?new Date($('#send-at').value).toISOString():'',public_url:location.origin+location.pathname.replace(/\/marketing\/task\/?$/,''),note:$('#note').value}}
$('#editor').oninput=updatePreview;['#sender-name','#subject'].forEach(id=>$(id).oninput=updatePreview);$$('[data-cmd]').forEach(b=>b.onclick=()=>{document.execCommand(b.dataset.cmd,false,null);updatePreview()});$('#insert-link').onclick=()=>{const u=prompt('请输入 https:// 链接');if(u&&/^https?:\/\//i.test(u))document.execCommand('createLink',false,u);updatePreview()};$('#insert-image').onclick=()=>{const u=prompt('请输入图片链接');if(u&&/^https?:\/\//i.test(u))document.execCommand('insertHTML',false,`<img src="${esc(u)}" alt="" style="max-width:100%">`);updatePreview()};$$('input[name="send-time"]').forEach(x=>x.onchange=()=>$('#custom-time').classList.toggle('show',x.value==='later'&&x.checked));
$('#new-group').onclick=async()=>{const name=prompt('请输入分组名称');if(!name)return;try{const j=await api('api/marketing/groups',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({name})});await loadData();$('#group').value=j.id;$('#group').dispatchEvent(new Event('change'));}catch(e){$('#status').textContent=e.message;$('#status').className='error'}};$('#new-template').onclick=async()=>{const name=prompt('请输入模板名称');if(!name)return;try{const j=await api('api/marketing/templates',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({name,subject:$('#subject').value,html:$('#editor').innerHTML,text:$('#editor').innerText})});await loadData();$('#template').value=j.id;$('#template').dispatchEvent(new Event('change'));}catch(e){$('#status').textContent=e.message;$('#status').className='error'}};
$('#send-test').onclick=async()=>{const to=$('#test-email').value.trim();if(!to){$('#test-status').textContent='请输入测试邮箱';return}try{const p=payload();p.to=to;p.group_id=null;p.template_id=null;const j=await api('api/send',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(p)});$('#test-status').textContent=j.sent?'测试邮件已发送':'测试邮件已提交';$('#test-status').className='hint ok'}catch(e){$('#test-status').textContent=e.message;$('#test-status').className='hint error'}};$('#cancel').onclick=()=>location.href='../';$('#confirm').onclick=async()=>{const b=$('#confirm');b.disabled=true;$('#status').textContent='正在保存任务...';try{const j=await api('api/marketing/campaigns',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(payload())});if($('input[name="send-time"]:checked').value==='now')await api('api/marketing/campaigns/'+j.id+'/action',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({action:'start'})});location.href='../'}catch(e){$('#status').textContent=e.message;$('#status').className='error';b.disabled=false}};loadData().then(loadCopy).then(()=>{updatePreview();$('#status').textContent='已连接'}).catch(e=>{$('#status').textContent=e.message;$('#status').className='error'});
</script></body></html>"""


def parse_multipart_payload(content_type, body):
    envelope = (
        b"Content-Type: " + content_type.encode("utf-8", "replace")
        + b"\r\nMIME-Version: 1.0\r\n\r\n" + body
    )
    message = BytesParser(policy=email.policy.default).parsebytes(envelope)
    if not message.is_multipart():
        raise ValueError("multipart 请求格式无效")
    payload = {}
    attachments = []
    for part in message.iter_parts():
        disposition = part.get("Content-Disposition", "")
        name = part.get_param("name", header="content-disposition")
        filename = part.get_filename()
        if not name:
            continue
        if filename:
            raw = part.get_payload(decode=True) or b""
            attachments.append({
                "filename": decode_value(filename),
                "content_type": part.get_content_type(),
                "data_base64": base64.b64encode(raw).decode("ascii"),
            })
        else:
            value = part.get_content()
            if name in payload:
                payload[name] = f"{payload[name]},{value}"
            else:
                payload[name] = value
    if attachments:
        payload["attachments"] = attachments
    return payload


class Handler(BaseHTTPRequestHandler):
    server_version = "MailControl/1.0"

    def log_message(self, fmt, *args):
        return

    def authenticated_user(self):
        """Return any enabled Mailu mailbox authenticated via trusted Nginx SSO proxy (or Basic auth)."""
        trusted_user = self.headers.get("X-Remote-User", "").strip().lower()
        trusted_secret = self.headers.get("X-Mail-Control-Proxy-Secret", "")
        if (
            CONFIG.proxy_secret
            and trusted_secret
            and hmac.compare_digest(trusted_secret, CONFIG.proxy_secret)
            and EMAIL_RE.fullmatch(trusted_user)
        ):
            if CONFIG.db_path.exists():
                try:
                    with sqlite3.connect(CONFIG.db_path) as db:
                        row = db.execute("SELECT 1 FROM user WHERE email = ? AND enabled = 1", (trusted_user,)).fetchone()
                    if row:
                        return trusted_user
                except sqlite3.Error:
                    return ""
        value = self.headers.get("Authorization", "")
        if value.startswith("Basic "):
            try:
                decoded = base64.b64decode(value[6:]).decode("utf-8")
                username, password = decoded.split(":", 1)
                username = username.strip().lower()
                with sqlite3.connect(CONFIG.db_path) as db:
                    row = db.execute("SELECT password FROM user WHERE email = ? AND enabled = 1", (username,)).fetchone()
                if row and verify_bcrypt_sha256(password, row[0]):
                    return username
            except (ValueError, UnicodeError, sqlite3.Error):
                return ""
        return ""

    def _read_multipart_single_file(self):
        ctype = self.headers.get("Content-Type", "")
        raw_body = self.read_body()
        envelope = b"Content-Type: " + ctype.encode("utf-8", "replace") + b"\r\nMIME-Version: 1.0\r\n\r\n" + raw_body
        msg = BytesParser(policy=email.policy.default).parsebytes(envelope)
        if not msg.is_multipart():
            raise ValueError("multipart 请求格式无效")
        fields = {}
        file_info = None
        for part in msg.iter_parts():
            name = part.get_param("name", header="content-disposition")
            fname = part.get_filename()
            if fname:
                file_info = (decode_value(fname), part.get_payload(decode=True) or b"", part.get_content_type())
            elif name:
                fields[name] = part.get_content()
        if not file_info:
            raise ValueError("未找到上传的文件")
        return file_info, fields

    def _send_binary_file(self, data, content_type, filename, inline=False):
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", content_type)
        disp = "inline" if inline else "attachment"
        self.send_header("Content-Disposition", f"{disp}; filename*=UTF-8''" + urllib.parse.quote(filename, safe=""))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cache-Control", "no-store")
        if inline:
            self.send_header("Content-Security-Policy", "default-src 'none'; img-src 'self' data:; style-src 'unsafe-inline'; sandbox")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        try:
            self.wfile.write(data)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def _handle_user_notes(self, method, parsed, query):
        user = self.authenticated_user()
        if not user:
            self.send_json({"error": "请先登录邮局账号"}, HTTPStatus.UNAUTHORIZED)
            return
        sub = parsed.path[len("/user-notes"):] or "/"
        try:
            if method == "GET":
                if sub in {"", "/"}:
                    csp = (
                        "default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; "
                        "img-src 'self' data: blob: https:; frame-src 'self' data: blob:; connect-src 'self'"
                    )
                    self.send_content(notes_ui.NOTES_APP_HTML.encode("utf-8"), "text/html; charset=utf-8", csp=csp)
                    return
                if sub == "/api/access":
                    self.send_json(mail_notes.resolve_user_access(user))
                    return
                if sub == "/api/bootstrap":
                    self.send_json(mail_notes.user_bootstrap(user))
                    return
                if sub == "/api/notes":
                    self.send_json(mail_notes.list_user_notes(
                        user,
                        q=query.get("q", [""])[0],
                        notebook_id=query.get("notebook_id", [None])[0],
                        doc_type=query.get("doc_type", [""])[0],
                        tag=query.get("tag", [""])[0],
                        trashed=query.get("trashed", ["0"])[0] == "1",
                    ))
                    return
                if sub.startswith("/api/notes/") and sub.endswith("/revisions"):
                    nid = int(sub.split("/")[-2])
                    self.send_json(mail_notes.list_note_revisions(user, nid))
                    return
                if sub.startswith("/api/notes/") and sub.count("/") == 3:
                    nid = int(sub.split("/")[-1])
                    self.send_json(mail_notes.get_note(user, nid))
                    return
                if sub == "/api/files":
                    self.send_json(mail_notes.list_user_files(user, q=query.get("q", [""])[0], note_id=query.get("note_id", [None])[0]))
                    return
                if sub.startswith("/api/files/") and sub.endswith("/raw"):
                    fid = int(sub.split("/")[-2])
                    meta, blob = mail_notes.read_user_file(user, fid)
                    dl = query.get("download", ["0"])[0] == "1"
                    inline = (not dl) and (meta["content_type"] in mail_notes.SAFE_INLINE_MIMES)
                    self._send_binary_file(blob, meta["content_type"] if inline else "application/octet-stream", meta["filename"], inline=inline)
                    return
                if sub == "/api/export":
                    acc = mail_notes.resolve_user_access(user)
                    if not acc["allowed"]:
                        raise PermissionError(acc["reason"])
                    fd, tmp_name = tempfile.mkstemp(prefix="mailu-notes-user-exp-", suffix=".zip")
                    os.close(fd)
                    tmp_path = Path(tmp_name)
                    try:
                        mail_notes.build_portable_zip(tmp_path, owner=user, include_files=True)
                        blob = tmp_path.read_bytes()
                    finally:
                        tmp_path.unlink(missing_ok=True)
                    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d")
                    self._send_binary_file(blob, "application/zip", f"mailu-notes-{user.split('@')[0]}-{stamp}.zip", inline=False)
                    return
                self.send_json({"error": "Not found"}, HTTPStatus.NOT_FOUND)
                return

            if method == "POST":
                if sub == "/api/files":
                    (fname, raw, ctype), fields = self._read_multipart_single_file()
                    self.send_json(mail_notes.upload_user_file(user, fname, raw, ctype, note_id=fields.get("note_id")), HTTPStatus.CREATED)
                    return
                if sub == "/api/import":
                    acc = mail_notes.resolve_user_access(user)
                    if not acc["allowed"]:
                        raise PermissionError(acc["reason"])
                    (fname, raw, _), _ = self._read_multipart_single_file()
                    fd, tmp_name = tempfile.mkstemp(prefix="mailu-notes-user-imp-", suffix=".zip")
                    os.close(fd)
                    tmp_path = Path(tmp_name)
                    try:
                        tmp_path.write_bytes(raw)
                        res = mail_notes.import_portable_zip(tmp_path, force_owner=user)
                    finally:
                        tmp_path.unlink(missing_ok=True)
                    self.send_json(res)
                    return
                payload = self.read_payload() if int(self.headers.get("Content-Length", "0") or 0) > 0 else {}
                if sub == "/api/save-marketing-template":
                    acc = mail_notes.resolve_user_access(user)
                    if not acc["allowed"] or not acc.get("is_admin"):
                        raise PermissionError("仅邮局管理员可将云笔记 HTML 块直接存为邮件营销模板")
                    self.send_json({"ok": True, "template": save_marketing_template(payload)}, HTTPStatus.CREATED)
                    return
                if sub == "/api/notebooks":
                    self.send_json(mail_notes.create_notebook(user, payload), HTTPStatus.CREATED)
                    return
                if sub.startswith("/api/notebooks/") and sub.count("/") == 3:
                    nb_id = int(sub.split("/")[-1])
                    self.send_json(mail_notes.update_notebook(user, nb_id, payload))
                    return
                if sub == "/api/notes":
                    self.send_json(mail_notes.create_note(user, payload), HTTPStatus.CREATED)
                    return
                if sub == "/api/daily":
                    self.send_json(mail_notes.get_or_create_daily_note(user, payload.get("date", "")))
                    return
                if sub == "/api/notes/batch-delete":
                    self.send_json(mail_notes.mutate_notes_trash_or_delete(user, payload.get("ids") or [], payload.get("action") or "trash"))
                    return
                if sub == "/api/trash/empty":
                    self.send_json(mail_notes.empty_user_trash(user))
                    return
                if sub == "/api/files/batch-delete":
                    self.send_json(mail_notes.delete_user_files(user, payload.get("ids") or []))
                    return
                if sub.startswith("/api/notes/") and "/revisions/" in sub and sub.endswith("/restore"):
                    parts = sub.strip("/").split("/")
                    self.send_json(mail_notes.restore_note_revision(user, int(parts[2]), int(parts[4])))
                    return
                if sub.startswith("/api/notes/") and sub.count("/") == 3:
                    nid = int(sub.split("/")[-1])
                    self.send_json(mail_notes.update_note(user, nid, payload))
                    return
                self.send_json({"error": "Not found"}, HTTPStatus.NOT_FOUND)
                return

            if method == "DELETE":
                if sub.startswith("/api/notebooks/") and sub.count("/") == 3:
                    self.send_json(mail_notes.delete_notebook(user, int(sub.split("/")[-1])))
                    return
                if sub.startswith("/api/notes/") and sub.count("/") == 3:
                    self.send_json(mail_notes.mutate_notes_trash_or_delete(user, [int(sub.split("/")[-1])], action="trash"))
                    return
                if sub.startswith("/api/files/") and sub.count("/") == 3:
                    self.send_json(mail_notes.delete_user_files(user, [int(sub.split("/")[-1])]))
                    return
                self.send_json({"error": "Not found"}, HTTPStatus.NOT_FOUND)
                return
        except PermissionError as exc:
            self.send_json({"error": str(exc)}, HTTPStatus.FORBIDDEN)
        except (BrokenPipeError, ConnectionResetError):
            return
        except (ValueError, OSError, sqlite3.Error, zipfile.BadZipFile, json.JSONDecodeError) as exc:
            self.send_json({"error": str(exc)}, HTTPStatus.BAD_REQUEST)

    def authorized(self):
        trusted_user = self.headers.get("X-Remote-User", "").strip().lower()
        trusted_secret = self.headers.get("X-Mail-Control-Proxy-Secret", "")
        if (
            CONFIG.proxy_secret
            and trusted_secret
            and hmac.compare_digest(trusted_secret, CONFIG.proxy_secret)
        ):
            return is_global_admin(trusted_user)
        value = self.headers.get("Authorization", "")
        if not value.startswith("Basic "):
            return False
        try:
            decoded = base64.b64decode(value[6:]).decode("utf-8")
            username, password = decoded.split(":", 1)
        except (ValueError, UnicodeError):
            return False
        return verify_mailu_admin(username, password)

    def require_auth(self):
        if self.authorized():
            return True
        self.send_response(HTTPStatus.UNAUTHORIZED)
        self.send_header("WWW-Authenticate", 'Basic realm="Mail Control"')
        self.send_header("Content-Length", "0")
        self.end_headers()
        return False

    def require_api_key(self):
        value = self.headers.get("X-API-Key", "") or self.headers.get("Authorization", "")
        key = find_marketing_api_key(value)
        if key:
            return key
        self.send_json({"error": "API 密钥无效、已停用或已过期"}, HTTPStatus.UNAUTHORIZED)
        return None

    def public_url(self):
        if CONFIG.public_url:
            return CONFIG.public_url
        proto = self.headers.get("X-Forwarded-Proto", "http").split(",", 1)[0].strip() or "http"
        fwd_host = self.headers.get("X-Forwarded-Host", "").split(",", 1)[0].strip()
        host = self.headers.get("Host", "127.0.0.1").strip()
        if fwd_host and re.fullmatch(r"(?:[a-zA-Z0-9-]+\.)*qnns\.de(?::\d+)?", fwd_host):
            host = fwd_host
        prefix = self.headers.get("X-Forwarded-Prefix", "/mail-control").strip().rstrip("/") or "/mail-control"
        return f"{proto}://{host}{prefix}"

    def send_json(self, value, status=HTTPStatus.OK):
        self.send_content(json_bytes(value), "application/json; charset=utf-8", status)

    def send_content(self, body, content_type, status=HTTPStatus.OK, csp=None):
        compressed = False
        for item in self.headers.get("Accept-Encoding", "").lower().split(","):
            coding, *parameters = item.strip().split(";")
            if coding != "gzip":
                continue
            quality = next((p.strip()[2:] for p in parameters if p.strip().startswith("q=")), "1")
            try:
                if float(quality) > 0 and len(body) >= 1024:
                    body = gzip.compress(body, compresslevel=1)
                    compressed = True
            except ValueError:
                pass
            break
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Vary", "Accept-Encoding")
        if compressed:
            self.send_header("Content-Encoding", "gzip")
        if csp:
            self.send_header("Content-Security-Policy", csp)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        try:
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def read_body(self):
        length = int(self.headers.get("Content-Length", "0"))
        if length <= 0 or length > MAX_REQUEST:
            raise ValueError("请求体无效或过大")
        upload_id = getattr(self, "upload_event_id", None)
        chunks, received = [], 0
        while received < length:
            chunk = self.rfile.read(min(256 * 1024, length - received))
            if not chunk:
                raise ValueError("上传连接已中断，请重新上传")
            chunks.append(chunk)
            received += len(chunk)
            if upload_id:
                upload_request_progress(upload_id, received)
        return b"".join(chunks)

    def read_payload(self):
        content_type = self.headers.get("Content-Type", "application/json")
        body = self.read_body()
        if content_type.lower().startswith("application/json"):
            return json.loads(body.decode("utf-8"))
        if content_type.lower().startswith("multipart/form-data"):
            return parse_multipart_payload(content_type, body)
        raise ValueError("仅支持 application/json 或 multipart/form-data")

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/healthz":
            self.send_json({"ok": True, "service": "mail-control"})
            return
        query = urllib.parse.parse_qs(parsed.query)
        if parsed.path == "/track/open":
            try:
                if query.get("l", [""])[0]:
                    track_api_open(query.get("l", [""])[0])
                else:
                    track_open(query.get("c", [""])[0], query.get("r", [""])[0])
            except (ValueError, OSError, sqlite3.Error):
                pass
            pixel = base64.b64decode("R0lGODlhAQABAIAAAAAAAP///ywAAAAAAQABAAACAUwAOw==")
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "image/gif")
            self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
            self.send_header("Content-Length", str(len(pixel)))
            self.end_headers()
            self.wfile.write(pixel)
            return
        if parsed.path == "/track/click":
            target = query.get("u", [""])[0]
            if urllib.parse.urlsplit(target).scheme.lower() not in {"http", "https"}:
                target = "/"
            try:
                if query.get("l", [""])[0]:
                    track_api_click(query.get("l", [""])[0])
                else:
                    track_click(query.get("c", [""])[0], query.get("r", [""])[0])
            except (ValueError, OSError, sqlite3.Error):
                pass
            self.send_response(HTTPStatus.SEE_OTHER)
            self.send_header("Location", target)
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        # These fixed assets contain only theme code. The front proxy still requires
        # a signed-in Mailu user; all mail, settings and API routes retain their guards.
        def send_theme_asset(body, content_type):
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "private, max-age=86400" if "v" in query else "private, max-age=300")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(body)
        if parsed.path in {"/unsubscribe", "/unsubscribe/"}:
            email_q = query.get("e", [""])[0]
            token_q = query.get("t", [""])[0]
            if query.get("confirm", ["0"])[0] == "1":
                try:
                    process_unsubscribe(email_q, token_q)
                    self.send_content(render_unsubscribe_html(email_q, token_q, completed=True), "text/html; charset=utf-8")
                except ValueError as exc:
                    self.send_content(render_unsubscribe_html(email_q, token_q, error=str(exc)), "text/html; charset=utf-8", HTTPStatus.BAD_REQUEST)
            else:
                if not verify_unsubscribe_token(email_q, token_q):
                    self.send_content(render_unsubscribe_html(email_q, token_q, error="退订链接无效或参数缺失"), "text/html; charset=utf-8", HTTPStatus.BAD_REQUEST)
                else:
                    self.send_content(render_unsubscribe_html(email_q, token_q, completed=False), "text/html; charset=utf-8")
            return
        if parsed.path in {"/api/v1/mails", "/api/v1/code", "/api/v1/meta", "/api/v1/suppressions"}:
            api_key = self.require_api_key()
            if not api_key:
                return
            forwarded = self.headers.get("X-Forwarded-For", "").split(",", 1)[0].strip()
            remote_ip = forwarded or self.headers.get("X-Real-IP", "").strip() or self.client_address[0]
            if not api_key_ip_allowed(api_key, remote_ip):
                self.send_json({"error": "当前 IP 不在 API 白名单中"}, HTTPStatus.FORBIDDEN)
                return
            try:
                if parsed.path == "/api/v1/mails":
                    self.send_json(api_v1_list_mails(api_key, query))
                elif parsed.path == "/api/v1/code":
                    self.send_json(api_v1_extract_code(api_key, query))
                elif parsed.path == "/api/v1/meta":
                    self.send_json(api_v1_get_meta(api_key))
                else:
                    self.send_json(api_v1_list_suppressions(api_key, int((query.get("limit") or ["10000"])[0])))
            except PermissionError as exc:
                self.send_json({"error": str(exc)}, HTTPStatus.FORBIDDEN)
            except (ValueError, OSError, sqlite3.Error) as exc:
                self.send_json({"error": str(exc)}, HTTPStatus.BAD_REQUEST)
            return
        if parsed.path == "/user-notes" or parsed.path.startswith("/user-notes/"):
            self._handle_user_notes("GET", parsed, query)
            return
        if parsed.path.startswith("/ui/"):
            name = parsed.path[4:]
            if name == "notes-entry.js":
                js_body = (
                    "(function(){"
                    "if(window.__mcWebmailHub)return;window.__mcWebmailHub=1;"
                    "function injectStyle(){"
                    "if(document.getElementById('mc-wm-hub-style'))return;"
                    "var st=document.createElement('style');"
                    "st.id='mc-wm-hub-style';"
                    "st.textContent="
                    "'.mc-wm-sep{margin:8px 10px 6px!important;border:0!important;border-top:1px solid rgba(128,128,128,.22)!important;}"
                    ".mc-wm-hub{list-style:none!important;margin:0 0 6px!important;padding:0!important;}"
                    ".mc-wm-hub-title{padding:4px 12px 4px 16px;font-size:11px;font-weight:600;letter-spacing:.3px;opacity:.62;user-select:none;}"
                    ".mc-wm-hub li{margin:0;padding:0;list-style:none;}"
                    ".mc-wm-hub a{display:flex!important;align-items:center!important;gap:9px!important;padding:7px 14px 7px 16px!important;"
                    "text-decoration:none!important;color:inherit!important;font-size:13.5px!important;line-height:1.45!important;"
                    "border-radius:0 18px 18px 0;margin-right:8px;transition:background .12s,color .12s;cursor:pointer;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}"
                    ".mc-wm-hub a:hover{background:rgba(79,110,247,.12)!important;color:#3b5bdb!important;}"
                    "html[data-theme=\"dark\"] .mc-wm-hub a:hover{background:rgba(107,138,253,.18)!important;color:#93b4ff!important;}"
                    ".mc-wm-hub svg{flex:none;width:16px;height:16px;opacity:.85;}"
                    ".mc-wm-hub .mc-wm-tag{margin-left:auto;font-size:10.5px;padding:1px 6px;border-radius:99px;background:rgba(79,110,247,.12);color:#3b5bdb;font-weight:600;}"
                    "html[data-theme=\"dark\"] .mc-wm-hub .mc-wm-tag{background:rgba(107,138,253,.2);color:#93b4ff;}"
                    "';"
                    "(document.head||document.documentElement).appendChild(st);"
                    "}"
                    "var hubData=null;"
                    "function mountHub(){"
                    "if(!hubData||(!hubData.allowed&&!hubData.is_admin))return;"
                    "var content=document.querySelector('.b-folders > .b-content');"
                    "if(!content)return;"
                    "if(content.querySelector('.mc-wm-hub'))return;"
                    "injectStyle();"
                    "var wrap=document.createElement('div');"
                    "wrap.className='mc-wm-hub-wrap';"
                    "var sep=document.createElement('hr');"
                    "sep.className='mc-wm-sep';"
                    "var title=document.createElement('div');"
                    "title.className='mc-wm-hub-title';"
                    "title.textContent='工作台';"
                    "var ul=document.createElement('ul');"
                    "ul.className='mc-wm-hub';"
                    "var items=[];"
                    "if(hubData.allowed){items.push({href:'/notes/',label:'云笔记',badge:'笔记',title:'进入 Mailu 云笔记工作区',"
                    "svg:'<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M4 19.5A2.5 2.5 0 0 1 6.5 17H20\"/><path d=\"M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z\"/></svg>'});}"
                    "if(hubData.is_admin){items.push({href:'/admin/',label:'管理后台',badge:'管理',title:'进入 Mailu 管理后台',"
                    "svg:'<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><circle cx=\"12\" cy=\"12\" r=\"3\"/><path d=\"M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z\"/></svg>'});}"
                    "items.forEach(function(it){"
                    "var li=document.createElement('li');"
                    "var a=document.createElement('a');a.href=it.href;a.title=it.title;"
                    "a.innerHTML=it.svg+'<span>'+it.label+'</span><span class=\"mc-wm-tag\">'+it.badge+'</span>';"
                    "li.appendChild(a);ul.appendChild(li);"
                    "});"
                    "wrap.append(sep,title,ul);"
                    "var sysList=content.querySelector('ul.b-folders-system');"
                    "if(sysList&&sysList.nextSibling){content.insertBefore(wrap,sysList.nextSibling);}"
                    "else{content.appendChild(wrap);}"
                    "}"
                    "fetch('/notes/api/access',{credentials:'same-origin',cache:'no-store'})"
                    ".then(function(r){return r.ok?r.json():null;})"
                    ".then(function(j){"
                    "if(!j||(!j.allowed&&!j.is_admin))return;"
                    "hubData=j;mountHub();"
                    "var obs=new MutationObserver(function(){mountHub();});"
                    "obs.observe(document.documentElement,{childList:true,subtree:true});"
                    "setTimeout(mountHub,600);setTimeout(mountHub,1800);"
                    "}).catch(function(){});"
                    "})();"
                ).encode("utf-8")
                send_theme_asset(js_body, "application/javascript; charset=utf-8")
                return
            if name in FLOW_UI_ASSETS:
                content_type = "text/css; charset=utf-8" if name.endswith(".css") else "application/javascript; charset=utf-8"
                body = FLOW_UI_ASSETS[name].encode("utf-8")
                # Assets are versioned by content digest, include no user data,
                # and remain behind the front proxy's existing login check.
                send_theme_asset(body, content_type)
            else:
                self.send_json({"error": "不存在的资源"}, HTTPStatus.NOT_FOUND)
            return
        if not self.require_auth():
            return
        try:
            if parsed.path == "/sidebar":
                fragment = '<style>' + FLOW_UI_ASSETS['flow-shell.css'] + '</style>' + flow_shell_markup(flow_shell_identity(self.headers), query.get('request_path', ['/admin/antispam/'])[0], '')
                self.send_content(fragment.encode('utf-8'), 'text/html; charset=utf-8')
            elif parsed.path == "/navigation.js":
                send_theme_asset(NAVIGATION_JS.encode("utf-8"), "application/javascript; charset=utf-8")
            elif parsed.path in {"/", "/index.html"}:
                body = html_bytes(HTML, query.get("embedded", ["0"])[0] == "1", username=flow_shell_identity(self.headers), request_path=parsed.path, request_query=parsed.query)
                self.send_content(body, "text/html; charset=utf-8", csp="default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; img-src 'self' data: https:; frame-src 'self' blob:")
            elif parsed.path in {"/custom-send", "/custom-send/"}:
                body = html_bytes(CUSTOM_SEND_HTML, query.get("embedded", ["0"])[0] == "1", username=flow_shell_identity(self.headers), request_path=parsed.path, request_query=parsed.query)
                self.send_content(body, "text/html; charset=utf-8", csp="default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; img-src 'self' data: https:; connect-src 'self'")
            elif parsed.path in {"/storage", "/storage/"}:
                body = html_bytes(STORAGE_HTML, query.get("embedded", ["0"])[0] == "1", username=flow_shell_identity(self.headers), request_path=parsed.path, request_query=parsed.query)
                self.send_content(body, "text/html; charset=utf-8", csp="default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; connect-src 'self'")
            elif parsed.path == "/api/uploads/policy":
                self.send_json({"policy": upload_policy()})
            elif parsed.path == "/api/storage":
                result = storage_snapshot(query)
                result["uploads"] = sorted(upload_request_snapshot() + storage_webmail_upload_events(),
                                           key=lambda event: event.get("updated_at", 0), reverse=True)[:100]
                self.send_json(result)
            elif parsed.path in {"/global", "/global/"}:
                body = html_bytes(GLOBAL_HTML, query.get("embedded", ["0"])[0] == "1", username=flow_shell_identity(self.headers), request_path=parsed.path, request_query=parsed.query)
                self.send_content(body, "text/html; charset=utf-8", csp="default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; img-src 'self' data: https:; frame-src 'self' data: blob:")
            elif parsed.path in {"/deliverability", "/deliverability/"}:
                body = html_bytes(DELIVERABILITY_HTML, query.get("embedded", ["0"])[0] == "1", username=flow_shell_identity(self.headers), request_path=parsed.path, request_query=parsed.query)
                self.send_content(body, "text/html; charset=utf-8", csp="default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; img-src 'self' data: https:; connect-src 'self'")
            elif parsed.path in {"/notes", "/notes/"}:
                body = html_bytes(notes_ui.NOTES_ADMIN_HTML, query.get("embedded", ["0"])[0] == "1", username=flow_shell_identity(self.headers), request_path=parsed.path, request_query=parsed.query)
                self.send_content(body, "text/html; charset=utf-8", csp="default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; img-src 'self' data: https:; connect-src 'self'")
            elif parsed.path == "/api/notes-admin/overview":
                self.send_json(mail_notes.admin_overview())
            elif parsed.path == "/api/notes-admin/storage/config":
                self.send_json({"ok": True, "config": notes_storage.load_storage_config(mask_secrets=True)})
            elif parsed.path == "/api/notes-admin/storage/migrate/status":
                self.send_json(notes_storage.migration_status())
            elif parsed.path == "/api/notes-admin/gdrive/backups":
                self.send_json(mail_notes.admin_gdrive_list_backups())
            elif parsed.path == "/api/notes-admin/gdrive/callback":
                err_q = query.get("error", [""])[0]
                code_q = query.get("code", [""])[0]
                state_q = query.get("state", [""])[0]
                try:
                    if err_q:
                        raise ValueError(f"Google 拒绝或取消授权：{err_q}")
                    rec = notes_storage.GoogleDriveClient.consume_oauth_state(state_q)
                    res = notes_storage.GoogleDriveClient.exchange_code(
                        rec["client_id"], rec["client_secret"], code_q, redirect_uri=rec["redirect_uri"]
                    )
                    notes_storage.save_storage_config({"gdrive": {
                        "client_id": rec["client_id"],
                        "client_secret": rec["client_secret"],
                        "refresh_token": res["refresh_token"],
                    }})
                    ok_html = (
                        "<!doctype html><html lang='zh-CN'><head><meta charset='utf-8'>"
                        "<meta name='viewport' content='width=device-width,initial-scale=1'>"
                        "<title>Google Drive 授权成功</title>"
                        "<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#f8fafc;color:#1e293b;font:14px/1.6 system-ui,sans-serif}"
                        ".card{max-width:460px;padding:28px;background:#fff;border:1px solid #e2e8f0;border-radius:12px;text-align:center;box-shadow:0 8px 24px rgba(15,23,42,.08)}"
                        "h2{margin:8px 0;color:#059669}a{display:inline-block;margin-top:14px;padding:9px 18px;border-radius:8px;background:#4f6ef7;color:#fff;text-decoration:none;font-weight:600}</style>"
                        "</head><body><div class='card'><div style='font-size:36px'>✅</div><h2>Google Drive 授权成功</h2>"
                        "<p>永久 Refresh Token 已自动加密保存到服务器，3 秒后将返回云笔记备份管理页…</p>"
                        "<a href='/admin/mail-control/notes/?tab=gdrive&gd_ok=1'>立即返回后台</a></div>"
                        "<script>try{if(window.opener&&!window.opener.closed){window.opener.postMessage({type:'mc-gdrive-ok'},location.origin)}}catch(e){}"
                        "setTimeout(function(){location.replace('/admin/mail-control/notes/?tab=gdrive&gd_ok=1')},2200);</script></body></html>"
                    )
                    self.send_content(ok_html.encode("utf-8"), "text/html; charset=utf-8")
                except Exception as exc:
                    err_html = (
                        "<!doctype html><html lang='zh-CN'><head><meta charset='utf-8'><title>Google Drive 授权失败</title>"
                        "<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#f8fafc;color:#1e293b;font:14px/1.6 system-ui,sans-serif}"
                        ".card{max-width:500px;padding:28px;background:#fff;border:1px solid #fecdd3;border-radius:12px;text-align:center}"
                        "h2{margin:8px 0;color:#e11d48}pre{text-align:left;background:#fff1f2;padding:10px;border-radius:8px;white-space:pre-wrap;font-size:12px}"
                        "a{display:inline-block;margin-top:14px;padding:9px 18px;border-radius:8px;background:#4f6ef7;color:#fff;text-decoration:none}</style>"
                        f"</head><body><div class='card'><h2>Google Drive 授权未能完成</h2><pre>{html.escape(str(exc))}</pre>"
                        "<a href='/admin/mail-control/notes/?tab=gdrive'>返回备份设置页</a></div></body></html>"
                    )
                    self.send_content(err_html.encode("utf-8"), "text/html; charset=utf-8", HTTPStatus.BAD_REQUEST)
            elif parsed.path == "/api/notes-admin/remote/backups":
                self.send_json(mail_notes.admin_remote_list_backups(target=query.get("target", [""])[0]))
            elif parsed.path == "/api/notes-admin/export-all":
                fd, tmp_name = tempfile.mkstemp(prefix="mailu-notes-all-exp-", suffix=".zip")
                os.close(fd)
                tmp_path = Path(tmp_name)
                try:
                    mail_notes.build_portable_zip(tmp_path, owner="", include_files=True)
                    blob = tmp_path.read_bytes()
                finally:
                    tmp_path.unlink(missing_ok=True)
                stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d-%H%M")
                self._send_binary_file(blob, "application/zip", f"mailu-notes-full-backup-{stamp}.zip", inline=False)
            elif parsed.path == "/api/deliverability/config":
                self.send_json({"config": deliverability_config(mask_secret=True)})
            elif parsed.path == "/api/deliverability/dns-check":
                single_dom = query.get("domain", [""])[0].strip()
                if single_dom:
                    self.send_json(deliverability_single_domain_dns(single_dom))
                else:
                    force_ref = query.get("refresh", ["0"])[0] == "1"
                    self.send_json(deliverability_health_report(force_refresh=force_ref))
            elif parsed.path == "/api/bounces/preview":
                self.send_json(preview_system_bounces(
                    domain=query.get("domain", [""])[0],
                    mailbox=query.get("mailbox", [""])[0],
                    folder=query.get("folder", [""])[0],
                    include_delayed=query.get("include_delayed", ["1"])[0] != "0",
                ))
            elif parsed.path == "/api/deliverability/dmarc-reports":
                self.send_json(get_dmarc_analytics(
                    days=query.get("days", ["30"])[0],
                    domain_filter=query.get("domain", [""])[0],
                    force_sync=query.get("force", ["0"])[0] == "1",
                ))
            elif parsed.path == "/api/deliverability/suppressions":
                self.send_json(list_suppressed_recipients(query.get("q", [""])[0]))
            elif parsed.path in {"/sent", "/sent/"}:
                body = html_bytes(SENT_HTML, query.get("embedded", ["0"])[0] == "1", username=flow_shell_identity(self.headers), request_path=parsed.path, request_query=parsed.query)
                self.send_content(body, "text/html; charset=utf-8", csp="default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; img-src 'self' data: https:; frame-src 'self' data: blob:")
            elif parsed.path == "/api/sent/messages":
                self.send_json(list_sent_messages(
                    domain=query.get("domain", [""])[0],
                    prefix=query.get("prefix", [""])[0],
                    sender=query.get("sender", [""])[0],
                    recipient=query.get("recipient", [""])[0],
                    status=query.get("status", ["all"])[0],
                    query=query.get("q", query.get("query", [""]))[0],
                    search_field=query.get("search_field", ["all"])[0],
                    date_from=query.get("date_from", [""])[0],
                    date_to=query.get("date_to", [""])[0],
                    has_attachments=query.get("has_attachments", [""])[0],
                    offset=max(0, int(query.get("offset", ["0"])[0])),
                    limit=min(100, max(1, int(query.get("limit", ["50"])[0]))),
                ))
            elif parsed.path == "/api/sent/message":
                self.send_json(get_sent_message_detail(query.get("id", ["0"])[0]))
            elif parsed.path in {"/api/sent/body", "/api/sent/attachment"}:
                row = SENT_INDEX.get_row(query.get("id", ["0"])[0])
                fpath = SENT_INDEX.resolve_file(row)
                if fpath is None:
                    raise ValueError("该发件记录未归档正文")
                if parsed.path == "/api/sent/body":
                    value = parse_message(fpath)
                    content = value["html"] or "<pre>" + html.escape(value["text"] or "(无正文)") + "</pre>"
                    document = ('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                                '<style>html,body{background:#fff;color:#17212b}body{margin:0;padding:16px;font:14px/1.65 system-ui,sans-serif;overflow-wrap:anywhere}'
                                'img,video{max-width:100%;height:auto}pre{white-space:pre-wrap;overflow-wrap:anywhere}table{max-width:100%}</style></head><body>'
                                + content + '</body></html>')
                    self.send_content(document.encode("utf-8"), "text/html; charset=utf-8",
                                      csp="default-src 'none'; style-src 'self' 'unsafe-inline'; img-src data: https:; script-src 'none'; base-uri 'none'; form-action 'none'; frame-ancestors 'self'; sandbox allow-same-origin allow-popups allow-popups-to-escape-sandbox")
                else:
                    part_index = int(query.get("part", ["-1"])[0])
                    message = BytesParser(policy=email.policy.default).parsebytes(fpath.read_bytes())
                    part = next((p for i, p in enumerate(message.walk()) if i == part_index), None)
                    if not part or not (part.get_content_disposition() == "attachment" or part.get_filename()):
                        raise ValueError("附件不存在")
                    data = part.get_payload(decode=True) or b""
                    filename = decode_value(part.get_filename() or "attachment")
                    self.send_response(HTTPStatus.OK)
                    self.send_header("Content-Type", "application/octet-stream")
                    self.send_header("Content-Disposition", "attachment; filename*=UTF-8''" + urllib.parse.quote(filename, safe=""))
                    self.send_header("X-Content-Type-Options", "nosniff")
                    self.send_header("Cache-Control", "no-store")
                    self.send_header("Content-Length", str(len(data)))
                    self.end_headers()
                    self.wfile.write(data)
            elif parsed.path in {"/api/body", "/api/attachment"}:
                mailbox = query.get("mailbox", [""])[0]
                path = (safe_message(mailbox, query["path"][0]) if query.get("path") else
                        global_message_path(mailbox, query.get("id", [""])[0], query.get("folder", [""])[0]))
                if parsed.path == "/api/body":
                    value = parse_message(path)
                    content = value["html"] or "<pre>" + html.escape(value["text"] or "(无正文)") + "</pre>"
                    document = ('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                                '<style>html,body{background:#fff;color:#17212b}body{margin:0;padding:16px;font:14px/1.65 system-ui,sans-serif;overflow-wrap:anywhere}'
                                'img,video{max-width:100%;height:auto}pre{white-space:pre-wrap;overflow-wrap:anywhere}table{max-width:100%}</style></head><body>'
                                + content + '</body></html>')
                    self.send_content(document.encode("utf-8"), "text/html; charset=utf-8",
                                      csp="default-src 'none'; style-src 'self' 'unsafe-inline'; img-src data: https:; script-src 'none'; base-uri 'none'; form-action 'none'; frame-ancestors 'self'; sandbox allow-same-origin allow-popups allow-popups-to-escape-sandbox")
                else:
                    part_index = int(query.get("part", ["-1"])[0])
                    message = BytesParser(policy=email.policy.default).parsebytes(path.read_bytes())
                    part = next((p for i,p in enumerate(message.walk()) if i == part_index), None)
                    if not part or not (part.get_content_disposition() == "attachment" or part.get_filename()):
                        raise ValueError("附件不存在")
                    data = part.get_payload(decode=True) or b""
                    filename = decode_value(part.get_filename() or "attachment")
                    self.send_response(HTTPStatus.OK)
                    self.send_header("Content-Type", "application/octet-stream")
                    self.send_header("Content-Disposition", "attachment; filename*=UTF-8''" + urllib.parse.quote(filename, safe=""))
                    self.send_header("X-Content-Type-Options", "nosniff")
                    self.send_header("Cache-Control", "no-store")
                    self.send_header("Content-Length", str(len(data)))
                    self.end_headers()
                    self.wfile.write(data)
            elif parsed.path == "/api/global/messages":
                self.send_json(list_global_messages(
                    mailbox=query.get("mailbox", [""])[0], domain=query.get("domain", [""])[0],
                    prefix=query.get("prefix", [""])[0], scope=query.get("scope", ["all"])[0],
                    folder=query.get("folder", [""])[0], query=query.get("q", query.get("query", [""]))[0],
                    offset=max(0, int(query.get("offset", ["0"])[0])),
                    limit=min(100, max(1, int(query.get("limit", ["50"])[0]))),
                    search_field=query.get("search_field", ["all"])[0],
                    date_from=query.get("date_from", [""])[0],
                    date_to=query.get("date_to", [""])[0],
                    has_attachments=query.get("has_attachments", [""])[0],
                    dedup=query.get("dedup", ["1"])[0] != "0"))
            elif parsed.path == "/api/global/message":
                mailbox = query.get("mailbox", [""])[0]
                path = global_message_path(mailbox, query.get("id", [""])[0], query.get("folder", [""])[0])
                self.send_json({"mailbox": mailbox, "message": parse_message(path)})
            elif parsed.path == "/view":
                mailbox = query.get("mailbox", [""])[0]
                relative = query.get("path", [""])[0]
                safe_message(mailbox, relative)
                body = html_bytes(VIEW_HTML, query.get("embedded", ["0"])[0] == "1", username=flow_shell_identity(self.headers), request_path=parsed.path, request_query=parsed.query)
                self.send_content(body, "text/html; charset=utf-8", csp="default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; img-src 'self' data: https:; frame-src 'self' data: blob:")
            elif parsed.path in {"/accounts", "/accounts/"}:
                body = html_bytes(ACCOUNTS_HTML, query.get("embedded", ["0"])[0] == "1", username=flow_shell_identity(self.headers), request_path=parsed.path, request_query=parsed.query)
                self.send_content(body, "text/html; charset=utf-8", csp="default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; img-src 'self' data: https:; frame-src 'self' blob:")
            elif parsed.path in {"/marketing", "/marketing/"}:
                tab = query.get("tab", [""])[0]
                page = API_HTML if tab == "api" else MARKETING_HTML if tab in {"templates", "contacts"} else MARKETING_LIST_HTML
                body = html_bytes(page, query.get("embedded", ["0"])[0] == "1", username=flow_shell_identity(self.headers), request_path=parsed.path, request_query=parsed.query)
                self.send_content(body, "text/html; charset=utf-8", csp="default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; img-src 'self' data: https:; connect-src 'self'; frame-src 'self' data: blob:")
            elif parsed.path in {"/marketing/task", "/marketing/task/"}:
                body = html_bytes(MARKETING_TASK_HTML, query.get("embedded", ["0"])[0] == "1", username=flow_shell_identity(self.headers), request_path=parsed.path, request_query=parsed.query)
                self.send_content(body, "text/html; charset=utf-8", csp="default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; img-src 'self' data: https:; connect-src 'self'; frame-src 'self' data: blob:")
            elif parsed.path in {"/marketing/manage", "/marketing/manage/"}:
                page = API_HTML if query.get("tab", [""])[0] == "api" else MARKETING_HTML
                body = html_bytes(page, query.get("embedded", ["0"])[0] == "1", username=flow_shell_identity(self.headers), request_path=parsed.path, request_query=parsed.query)
                self.send_content(body, "text/html; charset=utf-8", csp="default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; img-src 'self' data: https:; connect-src 'self'; frame-src 'self' data: blob:")
            elif parsed.path == "/api/status":
                self.send_json({"ok": True, "mailboxes": len(mailboxes())})
            elif parsed.path == "/api/mailboxes":
                self.send_json({"mailboxes": mailboxes()})
            elif parsed.path == "/api/domains":
                self.send_json({"domains": list_domains()})
            elif parsed.path == "/api/accounts":
                self.send_json({"domain": normalize_domain(query.get("domain", [""])[0]), "accounts": list_accounts(query.get("domain", [""])[0])})
            elif parsed.path == "/api/lists":
                self.send_json({"blacklist": read_map("blacklist"), "whitelist": read_map("whitelist")})
            elif parsed.path == "/api/marketing/summary":
                self.send_json(marketing_summary())
            elif parsed.path == "/api/marketing/groups":
                self.send_json({"groups": marketing_groups()})
            elif parsed.path == "/api/marketing/contacts":
                self.send_json({"contacts": marketing_contacts(query.get("group_id", [None])[0], query.get("q", [""])[0])})
            elif parsed.path == "/api/marketing/templates":
                self.send_json({"templates": marketing_templates()})
            elif parsed.path == "/api/marketing/campaigns":
                self.send_json({"campaigns": marketing_campaigns()})
            elif parsed.path.startswith("/api/marketing/campaigns/") and parsed.path.endswith("/logs"):
                campaign_id = parsed.path.split("/")[-2]
                self.send_json({"logs": marketing_campaign_logs(campaign_id)})
            elif parsed.path == "/api/marketing/api-keys":
                result = marketing_api_keys({
                    "page": query.get("page", ["1"])[0],
                    "page_size": query.get("page_size", ["10"])[0],
                    "keyword": query.get("keyword", [""])[0],
                    "active": query.get("active", ["-1"])[0],
                    "start_time": query.get("start_time", [""])[0],
                    "end_time": query.get("end_time", [""])[0],
                })
                self.send_json({"api_keys": result["list"], "total": result["total"], "page": result["page"], "page_size": result["page_size"]})
            elif parsed.path == "/api/marketing/api-overview":
                self.send_json(marketing_api_overview(query.get("start_time", [""])[0], query.get("end_time", [""])[0]))
            elif parsed.path == "/api/messages":
                mailbox = query.get("mailbox", [""])[0]
                scope = query.get("scope", ["new"])[0]
                if query.get("new_only", ["0"])[0] == "1":
                    scope = "new"
                if scope not in {"new", "all"}:
                    raise ValueError("邮件范围无效")
                folder = query.get("folder", [""])[0]
                search = query.get("q", [""])[0]
                search_field = query.get("search_field", ["all"])[0]
                offset = max(0, int(query.get("offset", ["0"])[0]))
                limit = min(100, max(1, int(query.get("limit", ["50"])[0])))
                dedup = query.get("dedup", ["1"])[0] != "0"
                listing = list_messages(mailbox, scope, folder, search, offset, limit, search_field, dedup=dedup)
                self.send_json({"mailbox": mailbox, "scope": scope, "offset": offset, "limit": limit, **listing})
            elif parsed.path == "/api/message":
                mailbox = query.get("mailbox", [""])[0]
                relative = query.get("path", [""])[0]
                self.send_json({"mailbox": mailbox, "path": relative, "message": parse_message(safe_message(mailbox, relative))})
            else:
                self.send_json({"error": "Not found"}, HTTPStatus.NOT_FOUND)
        except (BrokenPipeError, ConnectionResetError):
            return
        except (ValueError, OSError, sqlite3.Error) as exc:
            try:
                self.send_json({"error": str(exc)}, HTTPStatus.BAD_REQUEST)
            except (BrokenPipeError, ConnectionResetError):
                pass

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/user-notes" or parsed.path.startswith("/user-notes/"):
            self._handle_user_notes("POST", parsed, urllib.parse.parse_qs(parsed.query))
            return
        if parsed.path in {"/unsubscribe", "/unsubscribe/"}:
            query = urllib.parse.parse_qs(parsed.query)
            raw_body = b""
            try:
                clen = int(self.headers.get("Content-Length", "0") or 0)
                if 0 < clen <= 65536:
                    raw_body = self.rfile.read(clen)
            except (ValueError, OSError):
                raw_body = b""
            body_str = raw_body.decode("utf-8", "replace")
            form_qs = urllib.parse.parse_qs(body_str)
            email_v = (query.get("e") or form_qs.get("e") or [""])[0]
            token_v = (query.get("t") or form_qs.get("t") or [""])[0]
            wants_json = "application/json" in self.headers.get("Accept", "").lower() or "list-unsubscribe=one-click" in body_str.lower()
            try:
                res = process_unsubscribe(email_v, token_v)
                if wants_json:
                    self.send_json(res, HTTPStatus.OK)
                else:
                    self.send_content(render_unsubscribe_html(email_v, token_v, completed=True), "text/html; charset=utf-8")
            except ValueError as exc:
                if wants_json:
                    self.send_json({"error": str(exc)}, HTTPStatus.BAD_REQUEST)
                else:
                    self.send_content(render_unsubscribe_html(email_v, token_v, error=str(exc)), "text/html; charset=utf-8", HTTPStatus.BAD_REQUEST)
            return
        api_endpoint = parsed.path in {"/api/v1/send", "/api/v1/batch-send", "/api/v1/delivery-status"}
        api_key_row = None
        if api_endpoint:
            api_key_row = self.require_api_key()
            if not api_key_row:
                return
        elif not self.require_auth():
            return
        self.upload_event_id = None
        upload_slot = parsed.path in {"/api/custom-send", "/api/send", "/api/v1/send", "/api/v1/batch-send"}
        if upload_slot and not UPLOAD_SLOTS.acquire(timeout=12):
            self.send_json({"error": "当前有附件正在处理，请稍后重试"}, HTTPStatus.SERVICE_UNAVAILABLE)
            return
        try:
            if parsed.path == "/api/notes-admin/import-all":
                (_, raw, _), _ = self._read_multipart_single_file()
                fd, tmp_name = tempfile.mkstemp(prefix="mailu-notes-all-imp-", suffix=".zip")
                os.close(fd)
                tmp_path = Path(tmp_name)
                try:
                    tmp_path.write_bytes(raw)
                    self.send_json(mail_notes.import_portable_zip(tmp_path, force_owner=""))
                finally:
                    tmp_path.unlink(missing_ok=True)
                return
            if parsed.path in {"/api/custom-send", "/api/send", "/api/v1/send", "/api/v1/batch-send"}:
                actor = self.headers.get("X-Remote-User", "")
                self.upload_event_id = upload_request_start(parsed.path, actor, int(self.headers.get("Content-Length", "0")))
            payload = self.read_payload()
            if not isinstance(payload, dict):
                raise ValueError("请求必须为 JSON 对象")
            if self.upload_event_id:
                files = []
                attachments = payload.get("attachments", [])
                if not isinstance(attachments, list):
                    raise ValueError("attachments 必须为数组")
                for attachment in attachments:
                    if isinstance(attachment, dict):
                        encoded = str(attachment.get("data_base64") or attachment.get("data_url") or "").split(",", 1)[-1]
                        size = max(0, len(encoded) // 4 * 3 - (len(encoded) - len(encoded.rstrip("="))))
                        files.append({"name": str(attachment.get("filename", ""))[:255], "size": size})
                upload_request_finish(self.upload_event_id, "processing", files=files)
            if parsed.path == "/api/uploads/policy":
                self.send_json({"policy": save_upload_policy(payload)})
            elif parsed.path == "/api/deliverability/config":
                self.send_json({"config": save_deliverability_config(payload)})
            elif parsed.path == "/api/deliverability/relay-test":
                self.send_json(test_external_relay(payload))
            elif parsed.path == "/api/deliverability/suppressions":
                add_suppressed_recipient(payload.get("email", ""), payload.get("reason", ""), source="manual", sync_postfix=True)
                self.send_json({"ok": True})
            elif parsed.path == "/api/bounces/cleanup":
                self.send_json(cleanup_system_bounces(payload), HTTPStatus.OK)
            elif parsed.path == "/api/notes-admin/policy/global":
                self.send_json({"ok": True, "policy": mail_notes.save_global_policy(payload)})
            elif parsed.path == "/api/notes-admin/policy/domain":
                self.send_json(mail_notes.admin_save_domain_policy(payload))
            elif parsed.path == "/api/notes-admin/policy/user":
                self.send_json(mail_notes.admin_save_user_policy(payload))
            elif parsed.path == "/api/notes-admin/storage/config":
                self.send_json({"ok": True, "config": notes_storage.save_storage_config(payload)})
            elif parsed.path == "/api/notes-admin/storage/test":
                self.send_json(notes_storage.test_storage_backend(payload))
            elif parsed.path == "/api/notes-admin/storage/migrate":
                self.send_json(mail_notes.admin_trigger_migration(payload))
            elif parsed.path == "/api/notes-admin/gdrive/parse-json":
                parsed_gd = notes_storage.GoogleDriveClient.parse_credentials_json(payload.get("json_text", ""))
                if payload.get("auto_save"):
                    save_gd = {}
                    for k in ("client_id", "client_secret", "refresh_token"):
                        if parsed_gd.get(k):
                            save_gd[k] = parsed_gd[k]
                    if save_gd:
                        notes_storage.save_storage_config({"gdrive": save_gd})
                self.send_json({
                    "ok": True,
                    "kind": parsed_gd["kind"],
                    "client_id": parsed_gd["client_id"],
                    "has_client_secret": parsed_gd["has_client_secret"],
                    "has_refresh_token": parsed_gd["has_refresh_token"],
                    "saved": bool(payload.get("auto_save")),
                })
            elif parsed.path == "/api/notes-admin/gdrive/auth-url":
                cur_gd = notes_storage.load_storage_config(mask_secrets=False)["gdrive"]
                cid = str(payload.get("client_id") or cur_gd.get("client_id") or "").strip()
                csec = str(payload.get("client_secret") or "")
                if not csec or csec == "********":
                    csec = cur_gd.get("client_secret", "")
                mode = str(payload.get("mode") or "localhost").strip().lower()
                if mode == "callback":
                    if not cid or not csec:
                        raise ValueError("站内自动回调模式需要先填写 Client ID 与 Client Secret")
                    redir = str(payload.get("redirect_uri") or "").strip()
                    if not redir or not redir.startswith(("https://", "http://")):
                        raise ValueError("缺少有效的站内回调地址")
                    st = notes_storage.GoogleDriveClient.register_oauth_state(cid, csec, redir)
                    url = notes_storage.GoogleDriveClient.build_auth_url(cid, redirect_uri=redir, state=st)
                else:
                    redir = str(payload.get("redirect_uri") or "http://localhost").strip() or "http://localhost"
                    url = notes_storage.GoogleDriveClient.build_auth_url(cid, redirect_uri=redir)
                self.send_json({"ok": True, "url": url, "redirect_uri": redir, "mode": mode})
            elif parsed.path == "/api/notes-admin/gdrive/exchange-code":
                cur_gd = notes_storage.load_storage_config(mask_secrets=False)["gdrive"]
                cid = str(payload.get("client_id") or cur_gd.get("client_id") or "").strip()
                csec = str(payload.get("client_secret") or "")
                if not csec or csec == "********":
                    csec = cur_gd.get("client_secret", "")
                redir = str(payload.get("redirect_uri") or "http://localhost").strip() or "http://localhost"
                res = notes_storage.GoogleDriveClient.exchange_code(cid, csec, payload.get("code", ""), redirect_uri=redir)
                notes_storage.save_storage_config({"gdrive": {"client_id": cid, "client_secret": csec, "refresh_token": res["refresh_token"]}})
                self.send_json({"ok": True, "saved": True})
            elif parsed.path == "/api/notes-admin/gdrive/test":
                self.send_json(mail_notes.admin_gdrive_test(payload))
            elif parsed.path == "/api/notes-admin/gdrive/backup":
                self.send_json(mail_notes.admin_gdrive_backup_now(include_files=payload.get("include_files")))
            elif parsed.path == "/api/notes-admin/gdrive/restore":
                self.send_json(mail_notes.admin_gdrive_restore(payload.get("file_id", "")))
            elif parsed.path == "/api/notes-admin/remote/backup":
                self.send_json(mail_notes.admin_remote_backup_now(target=payload.get("target", ""), include_files=payload.get("include_files")))
            elif parsed.path == "/api/notes-admin/remote/restore":
                self.send_json(mail_notes.admin_remote_restore(payload.get("target", ""), payload.get("key", "")))
            elif api_endpoint:
                api_key = api_key_row
                forwarded = self.headers.get("X-Forwarded-For", "").split(",", 1)[0].strip()
                remote_ip = forwarded or self.headers.get("X-Real-IP", "").strip() or self.client_address[0]
                if not api_key_ip_allowed(api_key, remote_ip):
                    if self.upload_event_id:
                        upload_request_finish(self.upload_event_id, "rejected", error="当前 IP 不在 API 白名单中")
                    self.send_json({"error": "当前 IP 不在 API 白名单中"}, HTTPStatus.FORBIDDEN)
                    return
                if parsed.path == "/api/v1/delivery-status":
                    self.send_json(api_v1_delivery_status(payload, api_key), HTTPStatus.OK)
                else:
                    self.send_json(send_api_message(payload, api_key, self.public_url()), HTTPStatus.OK)
            elif parsed.path == "/api/custom-send":
                self.send_json(custom_send_message(payload), HTTPStatus.OK)
            elif parsed.path == "/api/message/release":                self.send_json(release_message(payload.get("mailbox", ""), payload.get("path", "")), HTTPStatus.OK)
            elif parsed.path == "/api/lists":
                kind = payload.get("list")
                if kind not in CONFIG.list_files:
                    raise ValueError("名单类型无效")
                entry = normalize_entry(payload.get("entry"))
                entries = read_map(kind)
                if entry not in entries:
                    entries.append(entry)
                    write_map(kind, sorted(entries))
                    reload_rspamd()
                self.send_json({"ok": True, kind: read_map(kind)})
            elif parsed.path == "/api/send":
                self.send_json(send_message(payload), HTTPStatus.OK)
            elif parsed.path == "/api/accounts/batch-create":
                self.send_json(create_batch_accounts(payload), HTTPStatus.OK)
            elif parsed.path == "/api/marketing/groups":
                self.send_json(create_marketing_group(payload), HTTPStatus.CREATED)
            elif parsed.path == "/api/marketing/contacts/import":
                self.send_json(import_marketing_contacts(payload), HTTPStatus.OK)
            elif parsed.path == "/api/marketing/templates":
                self.send_json(save_marketing_template(payload), HTTPStatus.OK)
            elif parsed.path == "/api/marketing/campaigns":
                self.send_json(create_marketing_campaign(payload), HTTPStatus.CREATED)
            elif parsed.path.startswith("/api/marketing/campaigns/") and parsed.path.endswith("/action"):
                campaign_id = parsed.path.split("/")[-2]
                self.send_json(marketing_campaign_action(campaign_id, payload.get("action")), HTTPStatus.OK)
            elif parsed.path == "/api/marketing/api-keys":
                self.send_json(create_marketing_api_key(payload), HTTPStatus.CREATED)
            elif parsed.path.startswith("/api/marketing/api-keys/") and parsed.path.endswith("/test"):
                key_id = parsed.path.split("/")[-2]
                self.send_json(test_marketing_api_key(key_id, payload, self.public_url()), HTTPStatus.OK)
            elif parsed.path.startswith("/api/marketing/api-keys/"):
                payload["id"] = parsed.path.split("/")[-1]
                self.send_json(update_marketing_api_key(payload), HTTPStatus.OK)
            else:
                self.send_json({"error": "Not found"}, HTTPStatus.NOT_FOUND)
        except (BrokenPipeError, ConnectionResetError):
            return
        except (ValueError, OSError, sqlite3.Error, smtplib.SMTPException, json.JSONDecodeError) as exc:
            if self.upload_event_id:
                upload_request_finish(self.upload_event_id, "failed", error=str(exc))
            try:
                self.send_json({"error": str(exc)}, HTTPStatus.BAD_REQUEST)
            except (BrokenPipeError, ConnectionResetError):
                pass
        else:
            if self.upload_event_id:
                upload_request_finish(self.upload_event_id, "validated" if payload.get("dry_run") else "sent")
        finally:
            if upload_slot:
                UPLOAD_SLOTS.release()

    def do_DELETE(self):
        parsed_del = urllib.parse.urlparse(self.path)
        if parsed_del.path == "/user-notes" or parsed_del.path.startswith("/user-notes/"):
            self._handle_user_notes("DELETE", parsed_del, urllib.parse.parse_qs(parsed_del.query))
            return
        if not self.require_auth():
            return
        try:
            payload = self.read_payload() if int(self.headers.get("Content-Length", "0")) > 0 else {}
            parsed = urllib.parse.urlparse(self.path)
            if parsed.path == "/api/storage/temp":
                self.send_json(delete_storage_temp(payload), HTTPStatus.OK)
                return
            if parsed.path == "/api/global/messages":
                self.send_json(delete_global_messages(payload), HTTPStatus.OK)
                return
            if parsed.path == "/api/bounces/cleanup":
                self.send_json(cleanup_system_bounces(payload), HTTPStatus.OK)
                return
            if parsed.path == "/api/notes-admin/users/data":
                if payload.get("confirm") is not True:
                    raise ValueError("请明确确认清空用户云笔记数据")
                self.send_json(mail_notes.purge_mailbox_notes(payload.get("mailboxes") or []), HTTPStatus.OK)
                return
            if parsed.path == "/api/notes-admin/gdrive/backups":
                self.send_json(mail_notes.admin_gdrive_delete_backups(payload.get("file_ids") or []), HTTPStatus.OK)
                return
            if parsed.path == "/api/notes-admin/remote/backups":
                self.send_json(mail_notes.admin_remote_delete_backups(payload.get("target", ""), payload.get("keys") or []), HTTPStatus.OK)
                return
            if parsed.path == "/api/sent/messages":
                self.send_json(delete_sent_messages_api(payload), HTTPStatus.OK)
                return
            if parsed.path == "/api/deliverability/suppressions":
                self.send_json(remove_suppressed_recipients(payload.get("emails") or payload.get("email")), HTTPStatus.OK)
                return
            if parsed.path == "/api/accounts/batch-delete":
                self.send_json(delete_batch_accounts(payload), HTTPStatus.OK)
                return
            if parsed.path == "/api/marketing/contacts":
                self.send_json(delete_marketing_contacts(payload), HTTPStatus.OK)
                return
            if parsed.path.startswith("/api/marketing/campaigns/"):
                self.send_json(delete_marketing_campaign(parsed.path.split("/")[-1]), HTTPStatus.OK)
                return
            if parsed.path.startswith("/api/marketing/templates/"):
                self.send_json(delete_marketing_template(parsed.path.split("/")[-1]), HTTPStatus.OK)
                return
            if parsed.path.startswith("/api/marketing/api-keys/"):
                self.send_json(delete_marketing_api_key(parsed.path.split("/")[-1]), HTTPStatus.OK)
                return
            kind = payload.get("list")
            if kind not in CONFIG.list_files:
                raise ValueError("名单类型无效")
            entry = normalize_entry(payload.get("entry"))
            entries = [x for x in read_map(kind) if x != entry]
            write_map(kind, entries)
            reload_rspamd()
            self.send_json({"ok": True, kind: entries})
        except (BrokenPipeError, ConnectionResetError):
            return
        except (ValueError, OSError, sqlite3.Error, json.JSONDecodeError) as exc:
            try:
                self.send_json({"error": str(exc)}, HTTPStatus.BAD_REQUEST)
            except (BrokenPipeError, ConnectionResetError):
                pass


def main():
    init_marketing_db()
    start_archive_smtp_server()
    start_outbound_guard_smtp_server()
    def _startup_warmup():
        MAIL_INDEX.sync(force=True)
        MAIL_INDEX.start_background_sync()
        SENT_INDEX.sync(force=True)
        SENT_INDEX.start_background_sync()
        try:
            apply_deliverability_config(live_apply=True)
        except Exception:
            logging.exception("Deliverability startup apply failed")
        try:
            sync_dmarc_reports(force=False)
        except Exception:
            logging.exception("DMARC initial sync failed")
    threading.Thread(target=_startup_warmup, daemon=True, name="mail-index-warmup").start()
    threading.Thread(target=marketing_scheduler, daemon=True, name="mail-marketing-scheduler").start()
    mail_notes.start_backup_scheduler()
    server = ThreadingHTTPServer((CONFIG.bind, CONFIG.port), Handler)
    try:
        server.serve_forever()
    finally:
        CAMPAIGN_STOP.set()
        server.server_close()


if __name__ == "__main__":
    main()
