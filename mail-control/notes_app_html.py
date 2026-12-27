#!/usr/bin/env python3
"""Flagship SiYuan-inspired Mailu Cloud Notes SPA (/notes/).

Highlights:
- Daily Notes (one-click YYYY-MM-DD journal)
- Multi-document Tabs (like SiYuan / VSCode)
- Bi-directional Links ([[Doc Title]] autocomplete & clickable links) + Outline & Backlinks Drawer
- Slash Command Menu (/) with keyboard navigation (headings, code blocks, Callouts, todos, tables, date)
- Interactive Todo checkboxes in preview (click to toggle source & auto-save)
- Pro Code Editor: Tab/Shift+Tab indent, Ctrl+/ comment toggle, JSON formatter, 16-language highlighting,
  line-wrap toggle, font-size switcher, word/line status bar
- Ctrl+K Global Command & Quick-Jump Palette
- Zero-tear, zero-jank Mobile App Architecture (<= 820px bottom 4-tab bar, single-pane views,
  100dvh + safe-area-inset-bottom, 16px anti-iOS-zoom inputs, debounced rAF preview & HTML sandbox)
"""

NOTES_APP_HTML = r"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Mailu 云笔记</title>
<script>try{if(localStorage.getItem('flow-theme')==='dark')document.documentElement.dataset.theme='dark'}catch(e){}</script>
<style>
:root{
  --bg:#ffffff;--bg-sidebar:#f7f8fa;--bg-list:#fbfcfd;--bg-hover:#eef1f6;--bg-active:#eef2ff;
  --ink:#111827;--ink-2:#374151;--muted:#6b7280;--line:#e5e7eb;--line-soft:#f1f3f6;
  --accent:#4f6ef7;--accent-hover:#3b5bdb;--accent-soft:#eef2ff;--accent-text:#3b5bdb;
  --ok:#10b981;--ok-soft:#ecfdf5;--warn:#d97706;--warn-soft:#fffbeb;--danger:#e11d48;--danger-soft:#fff1f2;
  --purple:#7c3aed;--purple-soft:#f5f3ff;
  --code-bg:#f8fafc;--shadow:0 12px 36px rgba(15,23,42,.12);
  --editor-font:14.5px;
  font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;
}
html[data-theme="dark"]{
  --bg:#0c111d;--bg-sidebar:#101624;--bg-list:#0e1420;--bg-hover:#1a2234;--bg-active:#1c2947;
  --ink:#f1f5f9;--ink-2:#cbd5e1;--muted:#94a3b8;--line:#1f293d;--line-soft:#161f30;
  --accent:#6b8afd;--accent-hover:#819cff;--accent-soft:rgba(107,138,253,.16);--accent-text:#93b4ff;
  --ok:#34d399;--ok-soft:rgba(16,185,129,.15);--warn:#fbbf24;--warn-soft:rgba(245,158,11,.16);
  --danger:#fb7185;--danger-soft:rgba(244,63,94,.16);--purple:#a78bfa;--purple-soft:rgba(167,139,250,.15);
  --code-bg:#090e18;--shadow:0 18px 44px rgba(0,0,0,.5);
}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html,body{height:100%;width:100%;margin:0;padding:0;background:var(--bg);color:var(--ink);font-size:14px;line-height:1.55;overflow:hidden;overscroll-behavior:none}
button,input,select,textarea{font:inherit;color:inherit}
a{color:var(--accent);text-decoration:none}
.hidden{display:none!important}

/* Core Desktop 3-Pane + Optional Outline Drawer */
.app{display:flex;height:100dvh;width:100%;overflow:hidden;position:relative}
.sidebar{width:254px;flex:none;background:var(--bg-sidebar);border-right:1px solid var(--line);display:flex;flex-direction:column;min-height:0}
.mid-pane{width:284px;flex:none;background:var(--bg-list);border-right:1px solid var(--line);display:flex;flex-direction:column;min-height:0}
.mid-pane.collapsed{display:none}
.main-pane{flex:1;min-width:0;display:flex;flex-direction:column;background:var(--bg);min-height:0;overflow:hidden}
.outline-drawer{width:244px;flex:none;background:var(--bg-list);border-left:1px solid var(--line);display:flex;flex-direction:column;min-height:0;overflow:hidden}

/* Brand & Search */
.brand-bar{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:13px 13px 9px;flex:none}
.brand-left{display:flex;align-items:center;gap:9px;min-width:0}
.brand-logo{width:30px;height:30px;border-radius:9px;background:linear-gradient(135deg,#4f6ef7,#6d8bff);color:#fff;display:grid;place-items:center;flex:none;box-shadow:0 4px 12px rgba(79,110,247,.26)}
.brand-title{font-weight:700;font-size:14.5px;letter-spacing:-.2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.brand-user{font-size:11px;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.icon-btn{width:30px;height:30px;border:1px solid transparent;border-radius:7px;background:transparent;color:var(--muted);display:inline-grid;place-items:center;cursor:pointer;transition:background .12s,color .12s;padding:0;flex:none}
.icon-btn:hover{background:var(--bg-hover);color:var(--ink)}
.icon-btn.active{background:var(--accent-soft);color:var(--accent-text)}

.search-box{padding:0 12px 8px;display:flex;gap:6px;flex:none}
.search-wrap{position:relative;flex:1;display:flex;align-items:center;min-width:0}
.search-wrap svg{position:absolute;left:9px;color:var(--muted);pointer-events:none}
.search-wrap input{width:100%;height:34px;padding:0 10px 0 30px;border:1px solid var(--line);border-radius:8px;background:var(--bg);font-size:12.5px;outline:none}
.search-wrap input:focus{border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-soft)}
.daily-btn{height:34px;padding:0 10px;border:1px solid rgba(16,185,129,.28);border-radius:8px;background:var(--ok-soft);color:var(--ok);font-size:12px;font-weight:600;cursor:pointer;white-space:nowrap;display:inline-flex;align-items:center;gap:4px;flex:none}
.daily-btn:hover{background:var(--ok);color:#fff}

.nav-scroll{flex:1;overflow-y:auto;-webkit-overflow-scrolling:touch;padding:2px 8px 12px;scrollbar-width:thin}
.nav-group{margin:10px 0 4px;padding:0 8px;font-size:11px;font-weight:600;color:var(--muted);display:flex;align-items:center;justify-content:space-between}
.nav-item{display:flex;align-items:center;gap:8px;width:100%;border:0;background:transparent;color:var(--ink-2);padding:7px 9px;border-radius:7px;cursor:pointer;font-size:13px;text-align:left;transition:background .12s}
.nav-item:hover{background:var(--bg-hover);color:var(--ink)}
.nav-item.active{background:var(--bg-active);color:var(--accent-text);font-weight:600}
.nav-item .cnt{margin-left:auto;font-size:11px;color:var(--muted);padding:0 5px}
.nav-item .mini-acts{display:none;margin-left:auto;gap:2px}
.nav-item:hover .mini-acts{display:inline-flex}
.nav-item:hover .cnt.hide-hover{display:none}
.mini-act{border:0;background:transparent;color:var(--muted);width:22px;height:22px;border-radius:5px;cursor:pointer;display:inline-grid;place-items:center;padding:0}
.mini-act:hover{background:var(--bg);color:var(--ink)}

.tree-row{display:flex;align-items:center;gap:4px;padding:5px 6px;border-radius:7px;cursor:pointer;font-size:12.5px;color:var(--ink-2);user-select:none}
.tree-row:hover{background:var(--bg-hover);color:var(--ink)}
.tree-row.active{background:var(--bg-active);color:var(--accent-text);font-weight:600}
.tree-title{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tree-toggle{width:18px;height:18px;display:inline-grid;place-items:center;color:var(--muted);flex:none;border-radius:4px}
.tree-acts{display:none;gap:2px;flex:none}
.tree-row:hover .tree-acts{display:inline-flex}

.tag-cloud{display:flex;flex-wrap:wrap;gap:5px;padding:4px 8px}
.tag-chip{border:1px solid var(--line);background:var(--bg);color:var(--ink-2);border-radius:99px;padding:2px 9px;font-size:11.5px;cursor:pointer}
.tag-chip:hover,.tag-chip.active{border-color:var(--accent);background:var(--accent-soft);color:var(--accent-text)}

.sidebar-foot{padding:10px 12px 12px;border-top:1px solid var(--line);background:var(--bg-sidebar);flex:none}
.quota-bar{height:5px;background:var(--line);border-radius:99px;overflow:hidden;margin:6px 0}
.quota-bar>span{display:block;height:100%;background:linear-gradient(90deg,#4f6ef7,#60a5fa);border-radius:99px;transition:width .25s}
.quota-meta{display:flex;justify-content:space-between;align-items:center;font-size:11px;color:var(--muted)}
.foot-links{display:flex;gap:6px;margin-top:8px}
.foot-btn{flex:1;height:29px;border:1px solid var(--line);background:var(--bg);color:var(--ink-2);border-radius:7px;font-size:11.5px;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;gap:4px}
.foot-btn:hover{border-color:var(--accent);color:var(--accent-text)}

/* Middle list pane */
.mid-head{padding:11px 12px 10px;border-bottom:1px solid var(--line);display:flex;align-items:center;justify-content:space-between;gap:8px;flex:none}
.mid-title{font-weight:650;font-size:14px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mid-actions{display:flex;align-items:center;gap:5px;flex:none}
.btn-primary{height:32px;padding:0 12px;border:0;border-radius:8px;background:var(--accent);color:#fff;font-size:12.5px;font-weight:500;cursor:pointer;display:inline-flex;align-items:center;gap:5px;white-space:nowrap}
.btn-primary:hover{background:var(--accent-hover)}.btn-primary:disabled{opacity:.45;cursor:not-allowed}
.btn-soft{height:32px;padding:0 10px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink-2);font-size:12.5px;cursor:pointer;display:inline-flex;align-items:center;gap:5px;white-space:nowrap}
.btn-soft:hover{border-color:var(--accent);color:var(--accent-text);background:var(--accent-soft)}.btn-soft:disabled{opacity:.45;cursor:not-allowed}
.btn-danger-soft{height:32px;padding:0 10px;border:1px solid rgba(225,29,72,.25);border-radius:8px;background:var(--danger-soft);color:var(--danger);font-size:12.5px;cursor:pointer;display:inline-flex;align-items:center;gap:5px;white-space:nowrap}
.btn-danger-soft:hover{background:var(--danger);color:#fff}.btn-danger-soft:disabled{opacity:.45;cursor:not-allowed}

.batch-bar{padding:8px 12px;border-bottom:1px solid var(--line);background:var(--accent-soft);display:flex;align-items:center;justify-content:space-between;gap:6px;font-size:12px;flex:none}
.new-menu{padding:8px 10px;border-bottom:1px solid var(--line);display:grid;grid-template-columns:repeat(3,1fr);gap:6px;background:var(--bg);flex:none}
.new-card{border:1px solid var(--line);background:var(--bg-list);border-radius:8px;padding:8px 4px;cursor:pointer;text-align:center;font-size:11.5px;color:var(--ink-2)}
.new-card:hover{border-color:var(--accent);background:var(--accent-soft);color:var(--accent-text)}
.new-card strong{display:block;font-size:12px;margin-top:2px}

.doc-list{flex:1;overflow-y:auto;-webkit-overflow-scrolling:touch;padding:8px;scrollbar-width:thin}
.doc-card{padding:10px 11px;border:1px solid transparent;border-radius:9px;cursor:pointer;margin-bottom:4px;display:flex;gap:8px;align-items:flex-start}
.doc-card:hover{background:var(--bg-hover)}
.doc-card.active{background:var(--bg-active);border-color:rgba(79,110,247,.25)}
.doc-card-body{flex:1;min-width:0}
.doc-card-title{font-size:13.5px;font-weight:600;color:var(--ink);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;display:flex;align-items:center;gap:5px}
.doc-card-meta{display:flex;align-items:center;gap:6px;margin-top:4px;font-size:11px;color:var(--muted)}
.type-pill{display:inline-flex;align-items:center;padding:1px 6px;border-radius:5px;font-size:10.5px;font-weight:600}
.type-pill.markdown{background:rgba(79,110,247,.12);color:var(--accent-text)}
.type-pill.code{background:rgba(16,185,129,.14);color:var(--ok)}
.type-pill.html{background:rgba(217,119,6,.15);color:var(--warn)}

/* SiYuan-style Document Tabs Bar */
.doc-tabs{display:flex;align-items:center;gap:3px;padding:5px 10px 0;background:var(--bg-sidebar);border-bottom:1px solid var(--line);overflow-x:auto;scrollbar-width:none;flex:none}
.doc-tabs::-webkit-scrollbar{display:none}
.doc-tab{display:inline-flex;align-items:center;gap:6px;max-width:190px;height:31px;padding:0 10px;border:1px solid transparent;border-bottom:0;border-radius:8px 8px 0 0;background:transparent;color:var(--muted);font-size:12px;cursor:pointer;flex:none}
.doc-tab:hover{background:var(--bg-hover);color:var(--ink)}
.doc-tab.active{background:var(--bg);border-color:var(--line);color:var(--ink);font-weight:600;margin-bottom:-1px;padding-bottom:1px}
.doc-tab-t{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.doc-tab-x{width:16px;height:16px;border:0;border-radius:4px;background:transparent;color:var(--muted);display:inline-grid;place-items:center;padding:0;cursor:pointer;font-size:11px}
.doc-tab-x:hover{background:var(--bg-hover);color:var(--danger)}

/* Main Editor */
.editor-topbar{min-height:48px;padding:6px 14px;border-bottom:1px solid var(--line);display:flex;align-items:center;justify-content:space-between;gap:8px;flex:none;background:var(--bg);flex-wrap:wrap}
.topbar-left,.topbar-right{display:flex;align-items:center;gap:5px;min-width:0;flex-wrap:wrap}
.seg-group{display:inline-flex;padding:2.5px;border-radius:8px;background:var(--bg-sidebar);border:1px solid var(--line)}
.seg-btn{height:26px;padding:0 9px;border:0;border-radius:6px;background:transparent;color:var(--muted);font-size:12px;font-weight:500;cursor:pointer;white-space:nowrap}
.seg-btn.active{background:var(--bg);color:var(--ink);box-shadow:0 1px 3px rgba(0,0,0,.08)}
.save-badge{font-size:11.5px;color:var(--muted);padding:3px 8px;border-radius:99px;background:var(--bg-sidebar);white-space:nowrap}
.save-badge.ok{color:var(--ok);background:var(--ok-soft)}
.save-badge.saving{color:var(--accent-text);background:var(--accent-soft)}

.doc-header{padding:12px 18px 9px;border-bottom:1px solid var(--line-soft);flex:none}
.doc-title-input{width:100%;border:0;outline:none;background:transparent;font-size:21px;font-weight:700;letter-spacing:-.3px;color:var(--ink);padding:0}
.doc-meta-row{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-top:7px;font-size:12px;color:var(--muted)}
.doc-meta-row select,.doc-meta-row input{height:28px;padding:0 8px;border:1px solid var(--line);border-radius:6px;background:var(--bg-sidebar);font-size:12px;outline:none}
.doc-meta-row input:focus,.doc-meta-row select:focus{border-color:var(--accent);background:var(--bg)}

.md-toolbar{padding:5px 14px;border-bottom:1px solid var(--line-soft);display:flex;align-items:center;gap:3px;overflow-x:auto;scrollbar-width:none;background:var(--bg-list);flex:none}
.md-toolbar::-webkit-scrollbar{display:none}
.md-tool{height:27px;padding:0 8px;border:0;border-radius:6px;background:transparent;color:var(--ink-2);font-size:12px;cursor:pointer;white-space:nowrap;flex:none}
.md-tool:hover{background:var(--bg-hover);color:var(--ink)}

.editor-body-wrap{flex:1;min-height:0;display:flex;overflow:hidden}
.work-split{flex:1;min-width:0;min-height:0;display:grid;grid-template-columns:1fr 1fr;overflow:hidden}
.work-split.mode-edit{grid-template-columns:1fr}
.work-split.mode-edit .preview-col{display:none}
.work-split.mode-preview{grid-template-columns:1fr}
.work-split.mode-preview .edit-col{display:none}
.edit-col,.preview-col{min-width:0;min-height:0;display:flex;flex-direction:column;overflow:hidden;position:relative}
.edit-col{border-right:1px solid var(--line)}
.work-split.mode-edit .edit-col{border-right:0}

.code-shell{flex:1;display:flex;min-height:0;background:var(--bg);overflow:hidden}
.line-nums{width:46px;padding:15px 8px 15px 0;text-align:right;font:13px/1.68 ui-monospace,"JetBrains Mono",Consolas,monospace;color:var(--muted);background:var(--bg-list);border-right:1px solid var(--line-soft);user-select:none;overflow:hidden;flex:none;white-space:pre}
.editor-area{flex:1;width:100%;height:100%;border:0;outline:none;resize:none;padding:15px 18px;background:transparent;color:var(--ink);font-size:var(--editor-font);line-height:1.72;overflow:auto;-webkit-overflow-scrolling:touch}
.editor-area.mono{font:13.5px/1.68 ui-monospace,"JetBrains Mono",Consolas,monospace;tab-size:2;white-space:pre;overflow-wrap:normal;overflow-x:auto}
.editor-area.mono.wrap-on{white-space:pre-wrap;overflow-wrap:anywhere;overflow-x:hidden}

.editor-view{display:flex;flex-direction:column;flex:1;min-height:0;overflow:hidden}
.preview-bar{height:36px;padding:0 12px;border-bottom:1px solid var(--line-soft);background:var(--bg-list);display:flex;align-items:center;justify-content:space-between;gap:8px;font-size:12px;color:var(--muted);flex:none}
#preview-label{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.html-controls{display:flex;align-items:center;gap:6px;white-space:nowrap;flex-shrink:0}
.html-controls label{display:inline-flex;align-items:center;gap:4px;cursor:pointer;white-space:nowrap;flex-shrink:0}
.preview-scroll{flex:1;overflow:auto;-webkit-overflow-scrolling:touch;padding:18px 22px}
.html-stage{flex:1;background:var(--bg-sidebar);display:flex;justify-content:center;align-items:stretch;overflow:auto;padding:12px}
.html-frame{width:100%;height:100%;border:1px solid var(--line);border-radius:8px;background:#fff;transition:width .2s ease}
.html-frame.vp-tablet{width:768px;max-width:100%}
.html-frame.vp-mobile{width:390px;max-width:100%}

/* Markdown + SiYuan Callouts + WikiLinks */
.md-body h1,.md-body h2,.md-body h3,.md-body h4{margin:1.05em 0 .45em;font-weight:700;letter-spacing:-.2px}
.md-body h1{font-size:23px;padding-bottom:6px;border-bottom:1px solid var(--line)}
.md-body h2{font-size:18.5px}.md-body h3{font-size:15.5px}
.md-body p{margin:.55em 0}.md-body ul,.md-body ol{padding-left:22px;margin:.5em 0}
.md-body blockquote{margin:.8em 0;padding:8px 14px;border-left:3px solid var(--accent);background:var(--bg-sidebar);border-radius:0 7px 7px 0;color:var(--ink-2)}
.md-body .callout{margin:10px 0;padding:11px 14px;border-radius:9px;border-left:3.5px solid var(--accent);background:var(--accent-soft);font-size:13.5px}
.md-body .callout-title{font-weight:700;margin-bottom:4px;font-size:12.5px;color:var(--accent-text)}
.md-body .callout.tip{border-left-color:var(--ok);background:var(--ok-soft)}.md-body .callout.tip .callout-title{color:var(--ok)}
.md-body .callout.warning{border-left-color:var(--warn);background:var(--warn-soft)}.md-body .callout.warning .callout-title{color:var(--warn)}
.md-body .callout.important{border-left-color:var(--purple);background:var(--purple-soft)}.md-body .callout.important .callout-title{color:var(--purple)}
.md-body .wikilink{display:inline-flex;align-items:center;padding:0 6px;border-radius:5px;background:var(--purple-soft);color:var(--purple);font-weight:500;cursor:pointer;border:1px solid rgba(124,58,237,.18)}
.md-body .wikilink:hover{background:var(--purple);color:#fff}
.md-body .todo-chk{width:15px;height:15px;margin:0 7px 0 0;vertical-align:middle;accent-color:var(--accent);cursor:pointer}
.md-body .todo-done{text-decoration:line-through;color:var(--muted)}
.md-body code{padding:2px 5px;border-radius:5px;background:var(--code-bg);border:1px solid var(--line-soft);font:12.5px ui-monospace,Consolas,monospace}
.md-body pre{position:relative;margin:10px 0;padding:13px 15px;border-radius:9px;background:var(--code-bg);border:1px solid var(--line);overflow:auto;font:12.5px/1.62 ui-monospace,Consolas,monospace}
.md-body pre code{padding:0;border:0;background:transparent}
.md-body img{max-width:100%;border-radius:8px;border:1px solid var(--line)}
.md-body table{width:100%;border-collapse:collapse;margin:10px 0;font-size:13px;display:block;overflow-x:auto}
.md-body th,.md-body td{border:1px solid var(--line);padding:7px 10px;text-align:left;white-space:nowrap}
.md-body th{background:var(--bg-sidebar)}
.md-body hr{border:0;border-top:1px solid var(--line);margin:14px 0}
.copy-code-btn{position:absolute;top:8px;right:8px;height:24px;padding:0 8px;border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--muted);font-size:11px;cursor:pointer}
.copy-code-btn:hover{border-color:var(--accent);color:var(--accent-text)}

.tok-kw{color:#4f46e5;font-weight:600}.tok-str{color:#059669}.tok-num{color:#d97706}.tok-com{color:#94a3b8;font-style:italic}.tok-tag{color:#e11d48}
html[data-theme="dark"] .tok-kw{color:#93b4ff}html[data-theme="dark"] .tok-str{color:#34d399}html[data-theme="dark"] .tok-num{color:#fbbf24}html[data-theme="dark"] .tok-tag{color:#fb7185}

/* Outline & Backlinks Drawer */
.drawer-head{padding:11px 12px;border-bottom:1px solid var(--line);display:flex;align-items:center;justify-content:space-between;font-size:12.5px;font-weight:650}
.drawer-scroll{flex:1;overflow-y:auto;padding:8px 10px 14px;font-size:12.5px}
.drawer-sec{font-size:11px;font-weight:600;color:var(--muted);margin:10px 0 6px;text-transform:uppercase}
.outline-item{display:block;width:100%;border:0;background:transparent;color:var(--ink-2);text-align:left;padding:5px 8px;border-radius:6px;cursor:pointer;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:12.5px}
.outline-item:hover{background:var(--bg-hover);color:var(--accent-text)}
.backlink-card{display:block;width:100%;border:1px solid var(--line);background:var(--bg);color:var(--ink);text-align:left;padding:7px 9px;border-radius:7px;cursor:pointer;margin-bottom:6px;font-size:12px}
.backlink-card:hover{border-color:var(--accent);color:var(--accent-text)}

/* Bottom Statusbar */
.editor-statusbar{height:28px;padding:0 14px;border-top:1px solid var(--line-soft);background:var(--bg-list);display:flex;align-items:center;justify-content:space-between;gap:10px;font-size:11px;color:var(--muted);flex:none}
.attach-strip{padding:7px 14px;border-top:1px solid var(--line-soft);background:var(--bg-list);display:flex;align-items:center;gap:8px;flex-wrap:wrap;flex:none}
.attach-chip{display:inline-flex;align-items:center;gap:6px;padding:3px 9px;border:1px solid var(--line);border-radius:7px;background:var(--bg);font-size:12px}
.attach-chip button{border:0;background:transparent;color:var(--muted);cursor:pointer;padding:0 2px}
.attach-chip button:hover{color:var(--danger)}

/* Floating Slash & WikiLink Autocomplete Popover */
.float-menu{position:fixed;z-index:120;width:248px;max-height:280px;overflow:auto;background:var(--bg);border:1px solid var(--line);border-radius:10px;box-shadow:var(--shadow);padding:5px}
.float-item{display:flex;align-items:center;justify-content:space-between;gap:8px;width:100%;border:0;background:transparent;color:var(--ink);padding:7px 9px;border-radius:7px;cursor:pointer;text-align:left;font-size:12.5px}
.float-item:hover,.float-item.active{background:var(--accent-soft);color:var(--accent-text)}
.float-item small{font-size:11px;color:var(--muted)}

/* Command Palette (Ctrl+K) */
.cmd-mask{position:fixed;inset:0;z-index:140;background:rgba(15,23,42,.48);display:flex;align-items:flex-start;justify-content:center;padding:10vh 16px 16px}
.cmd-box{width:min(560px,100%);background:var(--bg);border:1px solid var(--line);border-radius:12px;box-shadow:var(--shadow);overflow:hidden}
.cmd-input{width:100%;height:46px;padding:0 16px;border:0;border-bottom:1px solid var(--line);background:transparent;font-size:15px;outline:none}
.cmd-list{max-height:340px;overflow:auto;padding:6px}
.cmd-row{display:flex;align-items:center;justify-content:space-between;gap:8px;width:100%;border:0;background:transparent;color:var(--ink);padding:9px 11px;border-radius:8px;cursor:pointer;text-align:left;font-size:13px}
.cmd-row:hover,.cmd-row.active{background:var(--accent-soft);color:var(--accent-text)}

/* Vault & Empty & Modal & Toast */
.vault-view{flex:1;display:flex;flex-direction:column;min-height:0;overflow:hidden}
.vault-drop{margin:14px 16px 10px;padding:18px;border:1.5px dashed var(--line);border-radius:12px;background:var(--bg-list);text-align:center;color:var(--muted);cursor:pointer}
.vault-drop:hover,.vault-drop.over{border-color:var(--accent);background:var(--accent-soft);color:var(--accent-text)}
.vault-table-wrap{flex:1;overflow:auto;-webkit-overflow-scrolling:touch;padding:0 16px 18px}
.vault-table{width:100%;border-collapse:collapse;font-size:13px;min-width:580px}
.vault-table th,.vault-table td{padding:9px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:middle}
.vault-table th{color:var(--muted);font-size:12px;font-weight:600;background:var(--bg-list);position:sticky;top:0}
.empty-stage{flex:1;display:grid;place-items:center;padding:24px;text-align:center}
.empty-card{max-width:440px;padding:28px 24px;border:1px solid var(--line);border-radius:14px;background:var(--bg-list)}
.empty-card h2{margin:12px 0 8px;font-size:18px}.empty-card p{margin:0 0 18px;color:var(--muted);font-size:13px}
.modal-mask{position:fixed;inset:0;z-index:150;background:rgba(15,23,42,.5);display:flex;align-items:center;justify-content:center;padding:16px}
.modal-box{width:min(620px,100%);max-height:calc(100dvh - 32px);overflow:auto;background:var(--bg);border:1px solid var(--line);border-radius:12px;padding:20px 22px;box-shadow:var(--shadow)}
.modal-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:14px}.modal-head h3{margin:0;font-size:16px}
.modal-foot{display:flex;justify-content:flex-end;gap:8px;margin-top:16px}
.toast-wrap{position:fixed;right:16px;bottom:20px;z-index:200;display:flex;flex-direction:column;gap:8px;pointer-events:none}
.toast{padding:10px 14px;border-radius:9px;background:#111827;color:#fff;font-size:13px;box-shadow:0 8px 24px rgba(0,0,0,.22);max-width:340px}
.toast.ok{background:#059669}.toast.err{background:#e11d48}

/* Mobile Bottom 4-Tab Navigation Bar (Hidden on Desktop) */
.mobile-tabbar{display:none}
.m-only{display:none}

/* ========================================================================
   ZERO-TEAR, ZERO-JANK MOBILE APP ARCHITECTURE (<= 820px)
   Each pane takes 100% viewport width exclusively; zero horizontal overflow;
   16px inputs prevent iOS Safari focus zoom tearing; safe-area aware!
   ======================================================================== */
@media(max-width:820px){
  .app{flex-direction:column;height:100dvh;padding-bottom:calc(56px + env(safe-area-inset-bottom,0px))}
  .sidebar,.mid-pane,.main-pane{display:none!important;width:100%!important;max-width:100%!important;height:100%;border-right:0!important;flex:1;min-height:0}
  .app[data-mpane="nav"] .sidebar{display:flex!important}
  .app[data-mpane="list"] .mid-pane{display:flex!important}
  .app[data-mpane="editor"] .main-pane{display:flex!important}
  .app[data-mpane="files"] .main-pane{display:flex!important}

  .mobile-tabbar{
    display:grid;grid-template-columns:repeat(4,1fr);
    position:fixed;left:0;right:0;bottom:0;z-index:90;
    height:calc(56px + env(safe-area-inset-bottom,0px));
    padding-bottom:env(safe-area-inset-bottom,0px);
    background:var(--bg-sidebar);border-top:1px solid var(--line);
    box-shadow:0 -4px 16px rgba(15,23,42,.06);
  }
  .mtab{border:0;background:transparent;color:var(--muted);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;font-size:11px;font-weight:500;cursor:pointer;padding:4px 0}
  .mtab .mi{font-size:17px;line-height:1}
  .mtab.active{color:var(--accent-text);font-weight:700}

  .m-only{display:inline-grid}
  .desktop-only{display:none!important}
  .doc-tabs{display:none!important}
  .line-nums{display:none!important}
  .editor-topbar{padding:6px 10px;min-height:46px;gap:6px}
  .doc-header{padding:10px 14px 8px}
  .doc-title-input{font-size:18px}
  /* 16px prevents iOS Safari automatic zoom & layout tearing when focusing inputs */
  input,select,textarea,.editor-area,.search-wrap input,.doc-meta-row input,.doc-meta-row select{font-size:16px!important}
  .editor-area{padding:12px 14px;line-height:1.68}
  .editor-area.mono{font-size:14px!important;white-space:pre-wrap;overflow-wrap:anywhere;overflow-x:hidden}
  .preview-scroll{padding:14px}
  .work-split{grid-template-columns:1fr!important}
  .work-split .preview-col{display:none}
  .work-split.mode-preview .edit-col{display:none}
  .work-split.mode-preview .preview-col{display:flex}
  .outline-drawer{
    position:fixed;left:0;right:0;bottom:calc(56px + env(safe-area-inset-bottom,0px));
    width:100%!important;max-height:55dvh;z-index:85;border-left:0;border-top:1px solid var(--line);
    border-radius:14px 14px 0 0;box-shadow:0 -12px 32px rgba(0,0,0,.22);
  }
  .toast-wrap{bottom:calc(68px + env(safe-area-inset-bottom,0px));right:12px;left:12px}
  .toast{max-width:100%}
  .icon-btn{width:34px;height:34px}
  .seg-btn{height:28px;padding:0 8px;font-size:12px}
  .editor-statusbar{padding:0 12px;font-size:11px}
}
.hidden{display:none!important}
</style>
</head>
<body>
<div id="no-access" class="empty-stage hidden">
  <div class="empty-card">
    <div class="brand-logo" style="margin:0 auto;width:44px;height:44px;border-radius:12px">
      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>
    </div>
    <h2>云笔记功能尚未对当前邮箱开启</h2>
    <p id="no-access-msg">请联系邮局管理员在后台为你或所在域名开通云笔记权限。</p>
    <div style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap">
      <a class="btn-soft" href="/webmail/">返回网页邮箱</a>
      <a id="no-access-admin-link" class="btn-primary hidden" href="/admin/mail-control/notes/">前往后台开通权限</a>
    </div>
  </div>
</div>

<div id="app" class="app hidden" data-mpane="list">
  <!-- Pane 1: Navigation & Document Tree -->
  <aside id="sidebar" class="sidebar">
    <div class="brand-bar">
      <div class="brand-left">
        <div class="brand-logo">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>
        </div>
        <div style="min-width:0">
          <div class="brand-title">Mailu 云笔记</div>
          <div id="user-email" class="brand-user">加载中…</div>
        </div>
      </div>
      <div style="display:flex;gap:2px">
        <button id="cmd-open-btn" class="icon-btn" title="快速搜索与命令 (Ctrl+K)">⌘</button>
        <button id="theme-btn" class="icon-btn" title="切换深浅色主题">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>
        </button>
        <a class="icon-btn" href="/webmail/" title="返回网页邮箱">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/></svg>
        </a>
        <a id="admin-entry" class="icon-btn hidden" href="/admin/mail-control/notes/" title="云笔记后台管理">⚙</a>
      </div>
    </div>

    <div class="search-box">
      <div class="search-wrap">
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>
        <input id="global-search" type="search" placeholder="搜索笔记/代码/标签…">
      </div>
      <button id="btn-daily-note" class="daily-btn" title="打开或新建今日日记 (Ctrl+D)">📅 日记</button>
    </div>

    <div class="nav-scroll">
      <button class="nav-item active" data-view="all"><span>全部文档</span><span id="cnt-all" class="cnt">0</span></button>
      <button class="nav-item" data-view="pinned"><span>置顶收藏</span><span id="cnt-pinned" class="cnt">0</span></button>
      <button class="nav-item" data-view="code"><span>代码片段</span><span id="cnt-code" class="cnt">0</span></button>
      <button class="nav-item" data-view="html"><span>HTML 沙盒</span><span id="cnt-html" class="cnt">0</span></button>
      <button class="nav-item" data-view="files"><span>文件保存盒</span><span id="cnt-files" class="cnt">0</span></button>
      <button class="nav-item" data-view="trash"><span>回收站</span><span id="cnt-trash" class="cnt">0</span></button>

      <div class="nav-group"><span>笔记本</span><button id="add-notebook-btn" class="mini-act" title="新建笔记本">+</button></div>
      <div id="notebook-list"></div>

      <div class="nav-group"><span>文档目录树</span></div>
      <div id="doc-tree"></div>

      <div class="nav-group"><span>标签</span></div>
      <div id="tag-cloud" class="tag-cloud"></div>
    </div>

    <div class="sidebar-foot">
      <div class="quota-meta"><span id="quota-text">0 MB / 50 MB</span><span id="backend-pill">本地存储</span></div>
      <div class="quota-bar"><span id="quota-fill" style="width:0%"></span></div>
      <div class="foot-links">
        <button id="btn-export-zip" class="foot-btn" title="导出个人全量归档包">导出备份</button>
        <button id="btn-import-zip" class="foot-btn" title="导入 ZIP / MD / 代码文件">导入恢复</button>
        <input id="import-zip-input" type="file" accept=".zip,.md,.txt,.html,.htm,.js,.ts,.py,.css,.json,.sql,.sh,.yaml,.yml,.go,.conf" hidden>
      </div>
    </div>
  </aside>

  <!-- Pane 2: Document List -->
  <section id="mid-pane" class="mid-pane">
    <div class="mid-head">
      <span id="mid-title" class="mid-title">全部文档</span>
      <div class="mid-actions">
        <button id="m-daily-btn" class="icon-btn m-only" title="今日日记">📅</button>
        <button id="toggle-batch-btn" class="icon-btn" title="批量管理">☑</button>
        <button id="new-note-btn" class="btn-primary">+ 新建</button>
      </div>
    </div>
    <div id="new-menu" class="new-menu hidden">
      <button class="new-card" data-create="markdown">📝<strong>Markdown</strong></button>
      <button class="new-card" data-create="code">💻<strong>代码片段</strong></button>
      <button class="new-card" data-create="html">🌐<strong>HTML 预览</strong></button>
    </div>
    <div id="batch-bar" class="batch-bar hidden">
      <label style="display:inline-flex;align-items:center;gap:5px;cursor:pointer"><input id="batch-all" type="checkbox"><span id="batch-count">已选 0 篇</span></label>
      <div style="display:flex;gap:4px">
        <button id="batch-restore" class="btn-soft hidden" style="height:26px;padding:0 8px;font-size:11.5px">批量恢复</button>
        <button id="batch-delete" class="btn-danger-soft" style="height:26px;padding:0 8px;font-size:11.5px" disabled>批量删除</button>
      </div>
    </div>
    <div id="trash-head" class="batch-bar hidden" style="background:var(--danger-soft)">
      <span style="color:var(--danger)">回收站中的文档可随时恢复</span>
      <button id="empty-trash-btn" class="btn-danger-soft" style="height:26px;padding:0 8px;font-size:11.5px">清空回收站</button>
    </div>
    <div id="doc-list" class="doc-list"></div>
  </section>

  <!-- Pane 3: Main Editor + Multi-Tabs + Outline/Backlinks + File Vault -->
  <main class="main-pane">
    <div id="empty-stage" class="empty-stage">
      <div class="empty-card">
        <h2>开始你的创作与代码记录</h2>
        <p>支持思源式双链 <code>[[文档]]</code>、斜杠命令 <code>/</code>、每日日记、多语言代码片段、HTML 实时沙盒预览与文件保存。</p>
        <div style="display:flex;gap:8px;justify-content:center;flex-wrap:wrap">
          <button class="btn-primary" data-create="markdown">新建 Markdown</button>
          <button class="btn-soft" data-create="code">新建代码片段</button>
          <button class="btn-soft" data-create="html">新建 HTML 预览</button>
          <button id="empty-daily-btn" class="btn-soft">📅 今日日记</button>
        </div>
      </div>
    </div>

    <div id="editor-view" class="editor-view hidden">
      <div id="doc-tabs" class="doc-tabs"></div>

      <div class="editor-topbar">
        <div class="topbar-left">
          <button id="toggle-mid-btn" class="icon-btn desktop-only" title="折叠/展开列表栏">◧</button>
          <button id="m-back-list" class="icon-btn m-only" title="返回列表">←</button>
          <div class="seg-group" id="doc-type-seg">
            <button class="seg-btn active" data-doctype="markdown">MD</button>
            <button class="seg-btn" data-doctype="code">代码</button>
            <button class="seg-btn" data-doctype="html">HTML</button>
          </div>
          <div class="seg-group" id="view-mode-seg">
            <button class="seg-btn" data-vmode="edit">编辑</button>
            <button class="seg-btn active desktop-only" data-vmode="split">分屏</button>
            <button class="seg-btn" data-vmode="preview">预览</button>
          </div>
        </div>
        <div class="topbar-right">
          <span id="save-badge" class="save-badge">就绪</span>
          <button id="btn-outline" class="icon-btn" title="大纲与反向链接">📑</button>
          <button id="btn-pin" class="icon-btn" title="置顶/取消置顶">★</button>
          <button id="btn-attach" class="icon-btn" title="上传附件到当前文档">📎</button>
          <input id="note-file-input" type="file" multiple hidden>
          <button id="btn-revisions" class="icon-btn" title="历史版本快照">🕘</button>
          <button id="btn-copy-doc" class="icon-btn" title="复制全文">📋</button>
          <button id="btn-download-doc" class="icon-btn desktop-only" title="导出当前文档">⬇</button>
          <button id="btn-trash-doc" class="icon-btn" title="移入回收站 / 删除" style="color:var(--danger)">🗑</button>
        </div>
      </div>

      <div class="doc-header">
        <input id="doc-title" class="doc-title-input" placeholder="输入文档标题…">
        <div class="doc-meta-row">
          <select id="doc-notebook" aria-label="所属笔记本"></select>
          <select id="doc-lang" class="hidden" aria-label="编程语言">
            <option value="javascript">JavaScript</option><option value="typescript">TypeScript</option>
            <option value="python">Python</option><option value="html">HTML</option>
            <option value="css">CSS</option><option value="bash">Bash / Shell</option>
            <option value="sql">SQL</option><option value="json">JSON</option>
            <option value="yaml">YAML</option><option value="nginx">Nginx</option>
            <option value="go">Go</option><option value="rust">Rust</option>
            <option value="php">PHP</option><option value="c">C / C++</option>
            <option value="dockerfile">Dockerfile</option><option value="diff">Diff</option>
            <option value="plaintext">Plain Text</option>
          </select>
          <input id="doc-tags" placeholder="标签（逗号分隔）" style="flex:1;min-width:120px">
          <button id="btn-fmt-json" class="md-tool hidden" style="border:1px solid var(--line)" title="一键格式化 JSON">JSON 美化</button>
          <button id="btn-wrap" class="md-tool hidden" style="border:1px solid var(--line)" title="切换代码自动换行">换行</button>
          <button id="btn-font-sz" class="md-tool desktop-only" style="border:1px solid var(--line)" title="切换字号">A±</button>
        </div>
      </div>

      <div id="md-toolbar" class="md-toolbar">
        <button class="md-tool" data-ins="# ">H1</button>
        <button class="md-tool" data-ins="## ">H2</button>
        <button class="md-tool" data-wrap="**"><b>B</b></button>
        <button class="md-tool" data-wrap="*"><i>I</i></button>
        <button class="md-tool" data-wrap="`">行内代码</button>
        <button class="md-tool" data-ins="\n```javascript\n\n```\n">代码块</button>
        <button class="md-tool" data-ins="\n> [!TIP]\n> 提示内容\n">提示块</button>
        <button class="md-tool" data-ins="\n- [ ] 待办事项\n">待办</button>
        <button class="md-tool" data-ins="[[">[[双链]]</button>
        <button class="md-tool" data-ins="\n| 列1 | 列2 |\n| --- | --- |\n| 值1 | 值2 |\n">表格</button>
        <button class="md-tool" id="md-insert-img">插入图片</button>
      </div>

      <div class="editor-body-wrap">
        <div id="work-split" class="work-split">
          <div class="edit-col">
            <div class="code-shell">
              <div id="line-nums" class="line-nums hidden">1</div>
              <textarea id="doc-content" class="editor-area" spellcheck="false" placeholder="输入正文…（输入 / 呼出思源斜杠命令，输入 [[ 插入双链，直接粘贴截图自动上传）"></textarea>
            </div>
          </div>
          <div class="preview-col">
            <div class="preview-bar">
              <span id="preview-label">实时预览</span>
              <div id="html-controls" class="html-controls hidden">
                <div class="seg-group">
                  <button class="seg-btn active" data-vp="desktop">桌面</button>
                  <button class="seg-btn" data-vp="tablet">平板</button>
                  <button class="seg-btn" data-vp="mobile">手机</button>
                </div>
                <label><input id="html-allow-js" type="checkbox">脚本</label>
              </div>
            </div>
            <div id="md-preview" class="preview-scroll md-body"></div>
            <div id="html-stage" class="html-stage hidden">
              <iframe id="html-frame" class="html-frame" sandbox="" referrerpolicy="no-referrer" title="HTML 实时沙盒预览"></iframe>
            </div>
          </div>
        </div>

        <aside id="outline-drawer" class="outline-drawer hidden">
          <div class="drawer-head"><span>大纲与反向链接</span><button id="close-outline" class="icon-btn" style="width:24px;height:24px">✕</button></div>
          <div class="drawer-scroll">
            <div class="drawer-sec">文档大纲 (Outline)</div>
            <div id="outline-list"></div>
            <div class="drawer-sec" style="margin-top:14px">反向链接 (Backlinks)</div>
            <div id="backlink-list"></div>
          </div>
        </aside>
      </div>

      <div id="attach-strip" class="attach-strip hidden"></div>
      <div class="editor-statusbar">
        <span id="stat-counts">0 字 · 1 行</span>
        <span id="doc-updated">输入 / 呼出斜杠命令 · [[ 双链</span>
      </div>
    </div>

    <div id="vault-view" class="vault-view hidden">
      <div class="editor-topbar">
        <div class="topbar-left"><strong style="font-size:15px">文件保存盒</strong><span id="vault-stat" class="save-badge">0 个文件</span></div>
        <div class="topbar-right">
          <input id="vault-search" type="search" placeholder="搜索文件名…" style="height:32px;padding:0 10px;border:1px solid var(--line);border-radius:8px;background:var(--bg-sidebar);width:150px">
          <button id="vault-batch-del" class="btn-danger-soft" disabled>批量删</button>
          <button id="vault-upload-btn" class="btn-primary">上传</button>
          <input id="vault-file-input" type="file" multiple hidden>
        </div>
      </div>
      <div id="vault-drop" class="vault-drop">点击选择文件或拖拽文件到此处保存（支持文档、图片、代码、压缩包）</div>
      <div class="vault-table-wrap">
        <table class="vault-table">
          <thead><tr><th style="width:32px"><input id="vault-all" type="checkbox"></th><th>文件名</th><th>类型</th><th>大小</th><th>存储位置</th><th>上传时间</th><th>操作</th></tr></thead>
          <tbody id="vault-rows"></tbody>
        </table>
      </div>
    </div>
  </main>

  <!-- Mobile App Bottom 4-Tab Bar -->
  <nav id="mobile-tabbar" class="mobile-tabbar" aria-label="移动端主导航">
    <button class="mtab" data-mtab="nav"><span class="mi">🗂</span><span>目录</span></button>
    <button class="mtab active" data-mtab="list"><span class="mi">📄</span><span>列表</span></button>
    <button class="mtab" data-mtab="editor"><span class="mi">✍️</span><span>写作</span></button>
    <button class="mtab" data-mtab="files"><span class="mi">📦</span><span>文件</span></button>
  </nav>
</div>

<!-- Slash Command / WikiLink Popover -->
<div id="float-menu" class="float-menu hidden"></div>

<!-- Ctrl+K Command Palette -->
<div id="cmd-mask" class="cmd-mask hidden">
  <div class="cmd-box">
    <input id="cmd-input" class="cmd-input" placeholder="搜索文档、代码或输入命令（Esc 关闭）…">
    <div id="cmd-list" class="cmd-list"></div>
  </div>
</div>

<div id="modal-mask" class="modal-mask hidden">
  <div class="modal-box">
    <div class="modal-head"><h3 id="modal-title">弹窗</h3><button id="modal-close" class="icon-btn">✕</button></div>
    <div id="modal-body"></div>
    <div id="modal-foot" class="modal-foot"></div>
  </div>
</div>
<div id="toast-wrap" class="toast-wrap"></div>

<script>
(function(){
'use strict';
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const fmtSize=b=>{b=Number(b)||0;const u=['B','KB','MB','GB'];let i=0;while(b>=1024&&i<u.length-1){b/=1024;i++}return b.toFixed(i?1:0)+' '+u[i]};
const fmtTime=ts=>ts?new Date(ts*1000).toLocaleString('zh-CN',{hour12:false}):'—';
const isMobile=()=>window.innerWidth<=820;
const backendNames={local:'本地存储',s3:'S3/R2 实时存储',webdav:'WebDAV 实时存储'};

let state={
  access:null,notebooks:[],notes:[],files:[],tags:[],
  view:'all',activeNotebook:null,activeTag:'',
  currentId:null,currentNote:null,currentFiles:[],backlinks:[],
  openTabs:[], // array of note IDs
  batchMode:false,selectedNotes:new Set(),selectedFiles:new Set(),
  collapsedIds:new Set(),saveTimer:null,previewTimer:null,htmlTimer:null,dirty:false,
  viewMode:isMobile()?'edit':'split',htmlVp:'desktop',wrapCode:false,fontIdx:1,
  floatMode:'',floatTriggerPos:-1,floatItems:[],floatIdx:0,
  cmdItems:[],cmdIdx:0,lastHtmlRendered:''
};
const fontSizes=['13.5px','15px','17px'];

function toast(msg,kind=''){
  const el=document.createElement('div');
  el.className='toast'+(kind?' '+kind:'');
  el.textContent=msg;
  $('#toast-wrap').appendChild(el);
  setTimeout(()=>{el.style.opacity='0';el.style.transition='opacity .25s';setTimeout(()=>el.remove(),260)},2600);
}

async function api(path,options){
  const r=await fetch('/notes/api/'+path,Object.assign({credentials:'same-origin',cache:'no-store'},options||{}));
  const j=await r.json().catch(()=>({error:r.statusText}));
  if(!r.ok)throw Error(j.error||r.statusText);
  return j;
}

function setMobilePane(pane){
  $('#app').dataset.mpane=pane;
  $$('#mobile-tabbar .mtab').forEach(b=>b.classList.toggle('active',b.dataset.mtab===pane));
  if(pane==='files'){
    $('#editor-view').classList.add('hidden');
    $('#empty-stage').classList.add('hidden');
    $('#vault-view').classList.remove('hidden');
    renderVault();
  }else if(pane==='editor'){
    $('#vault-view').classList.add('hidden');
    if(state.currentNote)$('#editor-view').classList.remove('hidden');
    else $('#empty-stage').classList.remove('hidden');
  }
}

function openModal(title,bodyHtml,buttons=[]){
  $('#modal-title').textContent=title;
  $('#modal-body').innerHTML=bodyHtml;
  const foot=$('#modal-foot');foot.innerHTML='';
  buttons.forEach(b=>{const btn=document.createElement('button');btn.className=b.cls||'btn-soft';btn.textContent=b.label;btn.onclick=()=>b.onClick?.();foot.appendChild(btn)});
  $('#modal-mask').classList.remove('hidden');
}
function closeModal(){$('#modal-mask').classList.add('hidden')}
$('#modal-close').onclick=closeModal;
$('#modal-mask').onclick=e=>{if(e.target===$('#modal-mask'))closeModal()};

function confirmDialog(title,msg,dangerLabel='确认'){
  return new Promise(resolve=>{
    openModal(title,`<p style="margin:0;color:var(--ink-2)">${esc(msg)}</p>`,[
      {label:'取消',cls:'btn-soft',onClick:()=>{closeModal();resolve(false)}},
      {label:dangerLabel,cls:'btn-danger-soft',onClick:()=>{closeModal();resolve(true)}}
    ]);
  });
}
function promptDialog(title,placeholder,initial=''){
  return new Promise(resolve=>{
    openModal(title,`<input id="m-prompt-in" value="${esc(initial)}" placeholder="${esc(placeholder)}" style="width:100%;height:38px;padding:0 12px;border:1px solid var(--line);border-radius:8px;background:var(--bg-sidebar)">`,[
      {label:'取消',cls:'btn-soft',onClick:()=>{closeModal();resolve(null)}},
      {label:'确定',cls:'btn-primary',onClick:()=>{const v=$('#m-prompt-in').value.trim();closeModal();resolve(v)}}
    ]);
    setTimeout(()=>{const i=$('#m-prompt-in');i.focus();i.select();i.onkeydown=e=>{if(e.key==='Enter'){$('#modal-foot .btn-primary').click()}}},30);
  });
}

// Single-pass safe Syntax Highlighter (16 languages, zero external CDN, never corrupts URLs or HTML tags)
function highlightCode(src,lang){
  const s=esc(src);
  if(lang==='html'||lang==='xml'){
    return s.replace(/(&lt;!--[\s\S]*?--&gt;)|(&lt;\/?[a-zA-Z0-9-]+(?:\s[\s\S]*?)?\/?&gt;)/g,(m,com,tag)=>com?`<span class="tok-com">${com}</span>`:`<span class="tok-tag">${tag}</span>`);
  }
  if(lang==='diff'){
    return s.split('\n').map(l=>l.startsWith('+')?`<span class="tok-str">${l}</span>`:l.startsWith('-')?`<span class="tok-tag">${l}</span>`:l).join('\n');
  }
  const tokenRe=/(https?:\/\/[^\s&'"<>]+)|(&quot;(?:\\.|[^&\n]|&(?!quot;))*?&quot;|&#39;(?:\\.|[^&\n]|&(?!#39;))*?&#39;)|(\/\/[^\n]*|#[^\n]*)|\b(function|return|const|let|var|if|else|elif|for|while|switch|case|break|continue|class|def|import|from|as|async|await|try|catch|except|finally|raise|throw|new|public|private|static|struct|enum|fn|pub|use|mod|impl|match|package|func|go|defer|SELECT|FROM|WHERE|INSERT|INTO|VALUES|UPDATE|SET|DELETE|CREATE|TABLE|INDEX|JOIN|LEFT|INNER|GROUP|ORDER|BY|LIMIT|AND|OR|NOT|IN|AS|true|false|null|None|True|False|export|default|server|location|proxy_pass|proxy_set_header|upstream|listen|RUN|COPY|WORKDIR|ENV|EXPOSE|CMD|ENTRYPOINT)\b|\b(\d+(?:\.\d+)?)\b/g;
  return s.replace(tokenRe,(m,url,str,com,kw,num)=>{
    if(url)return url;
    if(str)return `<span class="tok-str">${str}</span>`;
    if(com)return `<span class="tok-com">${com}</span>`;
    if(kw)return `<span class="tok-kw">${kw}</span>`;
    if(num)return `<span class="tok-num">${num}</span>`;
    return m;
  });
}

function renderMarkdown(md){
  const codeBlocks=[];
  let txt=String(md||'').replace(/\r\n/g,'\n');
  txt=txt.replace(/```([a-zA-Z0-9_-]*)\n([\s\S]*?)```/g,(_,lang,code)=>{
    const idx=codeBlocks.length;
    codeBlocks.push(`<pre><button class="copy-code-btn" data-copy-code="${idx}">复制</button><code>${highlightCode(code,(lang||'').toLowerCase())}</code></pre>`);
    return `@@CODEBLOCK_${idx}@@`;
  });
  const lines=txt.split('\n');
  let out=[],inUl=false,inTable=false,todoIdx=0,hIdx=0;
  const closeLists=()=>{if(inUl){out.push('</ul>');inUl=false}if(inTable){out.push('</tbody></table>');inTable=false}};
  const inline=s=>{
    s=esc(s);
    s=s.replace(/!\[([^\]]*)\]\((\/notes\/api\/files\/\d+\/raw|https?:\/\/[^)\s]+)\)/g,'<img src="$2" alt="$1">');
    s=s.replace(/\[([^\]]+)\]\((https?:\/\/[^)\s]+|\/notes\/api\/files\/\d+\/raw)\)/g,'<a href="$2" target="_blank" rel="noreferrer noopener">$1</a>');
    s=s.replace(/\[\[([^\[\]]+?)\]\]/g,'<span class="wikilink" data-wikilink="$1">↗ $1</span>');
    s=s.replace(/`([^`]+)`/g,'<code>$1</code>');
    s=s.replace(/\*\*([^*]+)\*\*/g,'<strong>$1</strong>');
    s=s.replace(/\*([^*]+)\*/g,'<em>$1</em>');
    return s;
  };
  for(let i=0;i<lines.length;i++){
    const l=lines[i];
    if(/^@@CODEBLOCK_(\d+)@@$/.test(l.trim())){closeLists();out.push(l.trim());continue}
    if(/^---+$/.test(l.trim())){closeLists();out.push('<hr>');continue}
    const hm=l.match(/^(#{1,4})\s+(.*)$/);
    if(hm){closeLists();const lv=hm[1].length;out.push(`<h${lv} data-hidx="${hIdx++}">${inline(hm[2])}</h${lv}>`);continue}
    // SiYuan / GitHub Callouts: > [!TIP] / > [!WARNING] / > [!NOTE] / > [!IMPORTANT]
    const cm=l.match(/^>\s*\[!(NOTE|TIP|WARNING|IMPORTANT)\]\s*(.*)$/i);
    if(cm){
      closeLists();
      const kind=cm[1].toLowerCase();
      const labels={note:'说明',tip:'提示',warning:'注意',important:'重要'};
      const cLines=[];if(cm[2])cLines.push(cm[2]);
      while(i+1<lines.length&&/^>\s?/.test(lines[i+1])){i++;cLines.push(lines[i].replace(/^>\s?/,''))}
      out.push(`<div class="callout ${kind}"><div class="callout-title">${labels[kind]||kind.toUpperCase()}</div><div>${cLines.map(inline).join('<br>')}</div></div>`);
      continue;
    }
    if(/^>\s?(.*)$/.test(l)){closeLists();out.push(`<blockquote>${inline(l.replace(/^>\s?/,''))}</blockquote>`);continue}
    if(/^\|.*\|$/.test(l.trim())){
      if(inUl){out.push('</ul>');inUl=false}
      const cells=l.trim().slice(1,-1).split('|').map(c=>c.trim());
      if(!inTable){
        const next=lines[i+1]||'';
        if(/^\|[\s:-]+\|$/.test(next.trim())){
          out.push('<table><thead><tr>'+cells.map(c=>`<th>${inline(c)}</th>`).join('')+'</tr></thead><tbody>');
          inTable=true;i++;continue;
        }
      }else{out.push('<tr>'+cells.map(c=>`<td>${inline(c)}</td>`).join('')+'</tr>');continue}
    }
    const lm=l.match(/^\s*[-*]\s+(.*)$/);
    if(lm){
      if(inTable){out.push('</tbody></table>');inTable=false}
      if(!inUl){out.push('<ul>');inUl=true}
      let item=lm[1];
      if(/^\[([ xX])\]\s*(.*)$/.test(item)){
        const tm=item.match(/^\[([ xX])\]\s*(.*)$/);
        const chk=tm[1].toLowerCase()==='x';
        const curT=todoIdx++;
        out.push(`<li style="list-style:none;margin-left:-18px"><input type="checkbox" class="todo-chk" data-todo-idx="${curT}" ${chk?'checked':''}><span class="${chk?'todo-done':''}">${inline(tm[2])}</span></li>`);
      }else out.push(`<li>${inline(item)}</li>`);
      continue;
    }
    closeLists();
    if(l.trim())out.push(`<p>${inline(l)}</p>`);
  }
  closeLists();
  let html=out.join('\n').replace(/@@CODEBLOCK_(\d+)@@/g,(_,i)=>codeBlocks[Number(i)]||'');
  return html||'<p style="color:var(--muted)">空白文档，在左侧开始输入内容（输入 / 呼出斜杠命令）…</p>';
}

function updateOutlineAndStats(){
  const content=$('#doc-content').value||'';
  const lines=content?content.split('\n').length:1;
  const words=content.replace(/\s+/g,'').length;
  $('#stat-counts').textContent=`${words} 字 · ${lines} 行`;
  if(!$('#outline-drawer').classList.contains('hidden')){
    const hs=[];let idx=0;
    content.split('\n').forEach(l=>{const m=l.match(/^(#{1,4})\s+(.+)$/);if(m)hs.push({lv:m[1].length,text:m[2].trim(),idx:idx++})});
    $('#outline-list').innerHTML=hs.length?hs.map(h=>`<button class="outline-item" data-jump-h="${h.idx}" style="padding-left:${6+(h.lv-1)*12}px">${esc(h.text)}</button>`).join(''):'<div style="color:var(--muted);padding:4px 6px">暂无标题大纲</div>';
    $('#backlink-list').innerHTML=state.backlinks.length?state.backlinks.map(b=>`<button class="backlink-card" data-open="${b.id}"><b>${esc(b.title)}</b><div style="font-size:11px;color:var(--muted);margin-top:2px">${fmtTime(b.updated_at).slice(5,16)}</div></button>`).join(''):'<div style="color:var(--muted);padding:4px 6px">暂无其他文档使用 [[本文标题]] 引用</div>';
  }
}

function updateLineNumbers(){
  const ta=$('#doc-content'),ln=$('#line-nums');
  if(isMobile()||!state.currentNote||state.currentNote.doc_type==='markdown'){ln.classList.add('hidden');return}
  const lineCount=Math.max(1,(ta.value.match(/\n/g)||[]).length+1);
  if(lineCount>1500){ln.classList.add('hidden');return}
  ln.classList.remove('hidden');
  let buf='';for(let i=1;i<=lineCount;i++)buf+=i+'\n';
  ln.textContent=buf;
  ln.scrollTop=ta.scrollTop;
}

function renderPreviewNow(forceHtml=false){
  if(!state.currentNote)return;
  const dt=state.currentNote.doc_type;
  const content=$('#doc-content').value;
  const lang=$('#doc-lang').value;
  $('#md-toolbar').classList.toggle('hidden',dt!=='markdown');
  $('#doc-lang').classList.toggle('hidden',dt!=='code');
  $('#btn-wrap').classList.toggle('hidden',dt==='markdown');
  $('#btn-fmt-json').classList.toggle('hidden',!(dt==='code'&&(lang==='json'||content.trim().startsWith('{')||content.trim().startsWith('['))));
  $('#doc-content').classList.toggle('mono',dt!=='markdown');
  $('#doc-content').classList.toggle('wrap-on',state.wrapCode);
  $('#html-controls').classList.toggle('hidden',dt!=='html');
  $('#md-preview').classList.toggle('hidden',dt==='html');
  $('#html-stage').classList.toggle('hidden',dt!=='html');
  updateLineNumbers();
  updateOutlineAndStats();

  const previewVisible=state.viewMode!=='edit';
  if(!previewVisible)return;

  if(dt==='markdown'){
    $('#preview-label').textContent='Markdown 实时预览（支持点击勾选待办 & [[双链]]跳转）';
    $('#md-preview').innerHTML=renderMarkdown(content);
  }else if(dt==='code'){
    $('#preview-label').textContent=`代码高亮预览 (${lang})`;
    $('#md-preview').innerHTML=`<pre style="margin:0"><button class="copy-code-btn" id="copy-preview-code">复制代码</button><code>${highlightCode(content,lang)}</code></pre>`;
    const cp=$('#copy-preview-code');
    if(cp)cp.onclick=()=>navigator.clipboard.writeText(content).then(()=>toast('代码已复制','ok'));
  }else{
    $('#preview-label').textContent='HTML 安全沙盒预览（严格隔离 Cookie）';
    const frame=$('#html-frame');
    const allowJs=$('#html-allow-js').checked;
    frame.setAttribute('sandbox',allowJs?'allow-scripts':'');
    frame.className='html-frame'+(state.htmlVp==='tablet'?' vp-tablet':state.htmlVp==='mobile'?' vp-mobile':'');
    const sig=String(allowJs)+'|'+content;
    if(forceHtml||sig!==state.lastHtmlRendered){
      state.lastHtmlRendered=sig;
      frame.srcdoc=content||'<!doctype html><body style="font:14px system-ui;color:#6b7280;padding:24px">在编辑区输入 HTML / CSS 代码，此处将实时渲染…</body>';
    }
  }
}

function schedulePreview(){
  clearTimeout(state.previewTimer);
  const dt=state.currentNote?.doc_type;
  const delay=dt==='html'?280:110;
  state.previewTimer=setTimeout(()=>requestAnimationFrame(()=>renderPreviewNow(false)),delay);
}

function renderTabs(){
  const bar=$('#doc-tabs');
  const valid=state.openTabs.filter(id=>state.notes.some(n=>n.id===id));
  state.openTabs=valid;
  if(!valid.length){bar.classList.add('hidden');return}
  bar.classList.remove('hidden');
  const ic={markdown:'📝',code:'💻',html:'🌐'};
  bar.innerHTML=valid.map(id=>{
    const n=state.notes.find(x=>x.id===id);
    if(!n)return '';
    return `<div class="doc-tab ${state.currentId===id?'active':''}" data-tab-open="${id}">
      <span>${ic[n.doc_type]||'📄'}</span>
      <span class="doc-tab-t">${esc(n.title||'未命名文档')}</span>
      <button class="doc-tab-x" data-tab-close="${id}" title="关闭标签">×</button>
    </div>`;
  }).join('');
}

function updateQuotaUI(acc){
  if(!acc)return;
  state.access=acc;
  $('#user-email').textContent=acc.mailbox||'';
  $('#admin-entry').classList.toggle('hidden',!acc.is_admin);
  const used=Number(acc.used_bytes||0),limit=Math.max(1,Number(acc.quota_bytes||1));
  const pct=Math.min(100,Math.round(used*100/limit));
  $('#quota-text').textContent=`${fmtSize(used)} / ${acc.quota_mb} MB`;
  $('#quota-fill').style.width=pct+'%';
  $('#quota-fill').style.background=pct>=90?'var(--danger)':'linear-gradient(90deg,#4f6ef7,#60a5fa)';
  $('#backend-pill').textContent=backendNames[acc.storage_backend]||acc.storage_backend||'本地存储';
}

function updateCounts(){
  const active=state.notes.filter(n=>!n.trashed);
  $('#cnt-all').textContent=active.length;
  $('#cnt-pinned').textContent=active.filter(n=>n.pinned).length;
  $('#cnt-code').textContent=active.filter(n=>n.doc_type==='code').length;
  $('#cnt-html').textContent=active.filter(n=>n.doc_type==='html').length;
  $('#cnt-files').textContent=state.files.length;
  $('#cnt-trash').textContent=state.notes.filter(n=>n.trashed).length;
}

function renderNotebooks(){
  $('#notebook-list').innerHTML=state.notebooks.map(nb=>{
    const cnt=state.notes.filter(n=>!n.trashed&&n.notebook_id===nb.id).length;
    const isAct=state.view==='notebook'&&state.activeNotebook===nb.id;
    return `<button class="nav-item ${isAct?'active':''}" data-nb="${nb.id}">
      <span style="width:8px;height:8px;border-radius:50%;background:${esc(nb.color||'#4f6ef7')};flex:none"></span>
      <span style="flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${esc(nb.name)}</span>
      <span class="cnt hide-hover">${cnt}</span>
      <span class="mini-acts"><span class="mini-act" data-nb-rename="${nb.id}" title="重命名">✎</span><span class="mini-act" data-nb-del="${nb.id}" title="删除">✕</span></span>
    </button>`;
  }).join('');
  $('#doc-notebook').innerHTML=state.notebooks.map(nb=>`<option value="${nb.id}">${esc(nb.name)}</option>`).join('');
}

function renderTree(){
  const active=state.notes.filter(n=>!n.trashed);
  const byParent=new Map();
  active.forEach(n=>{const k=n.parent_id||0;if(!byParent.has(k))byParent.set(k,[]);byParent.get(k).push(n)});
  const iconMap={markdown:'📄',code:'💻',html:'🌐'};
  function build(pid,depth){
    return (byParent.get(pid)||[]).map(n=>{
      const kids=byParent.get(n.id)||[];
      const collapsed=state.collapsedIds.has(n.id);
      return `<div class="tree-row ${state.currentId===n.id?'active':''}" data-open="${n.id}" style="padding-left:${8+depth*14}px">
        <span class="tree-toggle" data-tree-toggle="${n.id}">${kids.length?(collapsed?'▸':'▾'):'·'}</span>
        <span>${iconMap[n.doc_type]||'📄'}</span>
        <span class="tree-title">${esc(n.title||'未命名文档')}</span>
        <span class="tree-acts"><button class="mini-act" data-add-child="${n.id}" title="新建子文档">+</button></span>
      </div>`+(kids.length&&!collapsed?build(n.id,depth+1):'');
    }).join('');
  }
  $('#doc-tree').innerHTML=build(0,0)||'<div style="padding:6px 10px;font-size:12px;color:var(--muted)">暂无文档</div>';
}

function renderTags(){
  $('#tag-cloud').innerHTML=state.tags.length?state.tags.map(t=>`<button class="tag-chip ${state.view==='tag'&&state.activeTag===t.name?'active':''}" data-tag="${esc(t.name)}">#${esc(t.name)} (${t.count})</button>`).join(''):'<span style="font-size:11.5px;color:var(--muted);padding:0 2px">暂无标签</span>';
}

function filteredNotes(){
  let arr=state.notes.filter(n=>state.view==='trash'?!!n.trashed:!n.trashed);
  if(state.view==='pinned')arr=arr.filter(n=>n.pinned);
  else if(state.view==='code')arr=arr.filter(n=>n.doc_type==='code');
  else if(state.view==='html')arr=arr.filter(n=>n.doc_type==='html');
  else if(state.view==='notebook'&&state.activeNotebook)arr=arr.filter(n=>n.notebook_id===state.activeNotebook);
  else if(state.view==='tag'&&state.activeTag)arr=arr.filter(n=>String(n.tags||'').split(',').map(x=>x.trim()).includes(state.activeTag));
  return arr;
}

function renderDocList(customList=null){
  const list=customList||filteredNotes();
  const labels={all:'全部文档',pinned:'置顶收藏',code:'代码片段',html:'HTML 沙盒',trash:'回收站',search:'搜索结果',tag:'#'+state.activeTag};
  const nb=state.notebooks.find(x=>x.id===state.activeNotebook);
  $('#mid-title').textContent=state.view==='notebook'?(nb?nb.name:'笔记本'):(labels[state.view]||'文档');
  $('#trash-head').classList.toggle('hidden',state.view!=='trash'||!list.length);
  $('#batch-bar').classList.toggle('hidden',!state.batchMode);
  $('#batch-restore').classList.toggle('hidden',state.view!=='trash');
  const typeLabel={markdown:'MD',code:'CODE',html:'HTML'};
  $('#doc-list').innerHTML=list.length?list.map(n=>`<div class="doc-card ${state.currentId===n.id?'active':''}" data-card="${n.id}">
    ${state.batchMode?`<input type="checkbox" data-note-chk="${n.id}" ${state.selectedNotes.has(n.id)?'checked':''} style="margin-top:3px">`:''}
    <div class="doc-card-body">
      <div class="doc-card-title">${n.pinned?'<span style="color:var(--warn)">★</span>':''}<span>${esc(n.title||'未命名文档')}</span></div>
      <div class="doc-card-meta">
        <span class="type-pill ${esc(n.doc_type)}">${typeLabel[n.doc_type]||'MD'}</span>
        <span>${fmtTime(n.updated_at).slice(5,16)}</span>
        ${n.tags?`<span>· ${esc(n.tags.split(',')[0])}</span>`:''}
      </div>
    </div>
  </div>`).join(''):'<div style="padding:36px 14px;text-align:center;color:var(--muted);font-size:12.5px">当前分类下没有文档</div>';
  updateBatchUI(list);
}

function updateBatchUI(list){
  const n=state.selectedNotes.size;
  $('#batch-count').textContent=`已选 ${n} 篇`;
  $('#batch-delete').disabled=!n;
  $('#batch-delete').textContent=state.view==='trash'?'永久删除':'移入回收站';
  $('#batch-restore').disabled=!n;
  $('#batch-all').checked=list.length>0&&n===list.length;
}

function renderAttachments(){
  const strip=$('#attach-strip');
  if(!state.currentFiles.length){strip.classList.add('hidden');strip.innerHTML='';return}
  strip.classList.remove('hidden');
  strip.innerHTML='<span style="font-size:12px;color:var(--muted)">附件：</span>'+state.currentFiles.map(f=>`<span class="attach-chip">
    <a href="/notes/api/files/${f.id}/raw?download=1" target="_blank">${esc(f.filename)}</a>
    <small style="color:var(--muted)">(${fmtSize(f.size)})</small>
    <button data-ins-file="${f.id}" title="插入正文">＋</button>
    <button data-del-att="${f.id}" title="删除">✕</button>
  </span>`).join('');
}

function setViewMode(mode){
  if(isMobile()&&mode==='split')mode='edit';
  state.viewMode=mode;
  $$('#view-mode-seg .seg-btn').forEach(x=>x.classList.toggle('active',x.dataset.vmode===mode));
  $('#work-split').className='work-split'+(mode==='edit'?' mode-edit':mode==='preview'?' mode-preview':'');
  renderPreviewNow(true);
}

async function openNote(id,autoSwitchMobile=true){
  if(state.dirty&&state.currentId&&state.currentId!==id)await saveCurrentNote();
  try{
    const j=await api('notes/'+id);
    state.currentId=j.note.id;
    state.currentNote=j.note;
    state.currentFiles=j.files||[];
    state.backlinks=j.backlinks||[];
    state.lastHtmlRendered='';
    if(!state.openTabs.includes(j.note.id))state.openTabs.push(j.note.id);
    if(state.openTabs.length>10)state.openTabs.shift();
    $('#empty-stage').classList.add('hidden');
    $('#vault-view').classList.add('hidden');
    $('#editor-view').classList.remove('hidden');
    $('#doc-title').value=j.note.title||'';
    $('#doc-notebook').value=String(j.note.notebook_id||'');
    $('#doc-lang').value=j.note.language||'javascript';
    $('#doc-tags').value=j.note.tags||'';
    $('#doc-content').value=j.note.content||'';
    $('#doc-updated').textContent='更新于 '+fmtTime(j.note.updated_at).slice(5,16);
    $('#btn-pin').classList.toggle('active',!!j.note.pinned);
    $$('#doc-type-seg .seg-btn').forEach(b=>b.classList.toggle('active',b.dataset.doctype===j.note.doc_type));
    $('#save-badge').textContent=j.note.trashed?'回收站':'已同步';
    $('#save-badge').className='save-badge ok';
    setViewMode(isMobile()?'edit':state.viewMode);
    renderAttachments();renderTabs();renderTree();renderDocList();
    if(autoSwitchMobile&&isMobile())setMobilePane('editor');
  }catch(e){toast(e.message,'err')}
}

function scheduleSave(){
  if(!state.currentNote||state.currentNote.trashed)return;
  state.dirty=true;
  $('#save-badge').textContent='编辑中…';
  $('#save-badge').className='save-badge saving';
  clearTimeout(state.saveTimer);
  state.saveTimer=setTimeout(()=>saveCurrentNote(),750);
}

async function saveCurrentNote(){
  if(!state.currentNote||!state.dirty)return;
  clearTimeout(state.saveTimer);
  state.dirty=false;
  $('#save-badge').textContent='保存中…';
  try{
    const payload={
      title:$('#doc-title').value.trim()||'未命名文档',
      notebook_id:Number($('#doc-notebook').value)||state.currentNote.notebook_id,
      doc_type:state.currentNote.doc_type,
      language:$('#doc-lang').value,
      tags:$('#doc-tags').value,
      content:$('#doc-content').value,
      pinned:!!state.currentNote.pinned
    };
    const j=await api('notes/'+state.currentId,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});
    state.currentNote=j.note;
    const idx=state.notes.findIndex(x=>x.id===j.note.id);
    if(idx>=0)state.notes[idx]=Object.assign(state.notes[idx],j.note);
    $('#doc-updated').textContent='更新于 '+fmtTime(j.note.updated_at).slice(5,16);
    $('#save-badge').textContent='已自动保存 ✓';
    $('#save-badge').className='save-badge ok';
    renderTabs();renderTree();renderDocList();updateCounts();
  }catch(e){
    $('#save-badge').textContent='保存失败';
    toast('保存失败：'+e.message,'err');
  }
}

async function openDailyNote(){
  try{
    const j=await api('daily',{method:'POST',headers:{'Content-Type':'application/json'},body:'{}'});
    await bootstrap(j.note.id);
    toast(j.created?'已创建今日日记':'已打开今日日记','ok');
  }catch(e){toast(e.message,'err')}
}

async function createNewNote(docType='markdown',parentId=null,customTitle=''){
  $('#new-menu').classList.add('hidden');
  const templates={
    markdown:'# '+(customTitle||'新建笔记')+'\n\n',
    code:'// 在此记录代码片段\n',
    html:'<!doctype html>\n<html lang="zh-CN">\n<head>\n  <meta charset="utf-8">\n  <style>\n    body { font-family: system-ui, sans-serif; padding: 28px; background: #f8fafc; color: #0f172a; }\n    .card { max-width: 540px; margin: 0 auto; background: #fff; border-radius: 14px; padding: 24px; box-shadow: 0 8px 24px rgba(15,23,42,.08); }\n    h1 { margin-top: 0; color: #4f6ef7; }\n  </style>\n</head>\n<body>\n  <div class="card">\n    <h1>HTML 实时预览</h1>\n    <p>编辑代码，右侧实时沙盒呈现效果。</p>\n  </div>\n</body>\n</html>'
  };
  const titles={markdown:'未命名笔记',code:'未命名代码片段',html:'未命名 HTML 页面'};
  try{
    const nbId=state.view==='notebook'&&state.activeNotebook?state.activeNotebook:(state.notebooks[0]?.id||null);
    const j=await api('notes',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({
      title:customTitle||titles[docType],doc_type:docType,notebook_id:nbId,parent_id:parentId,content:templates[docType]||''
    })});
    state.notes.unshift(j.note);
    if(state.view==='files'||state.view==='trash'){state.view='all';highlightNav()}
    updateCounts();renderNotebooks();renderTree();renderDocList();
    await openNote(j.note.id);
    if(!isMobile()){$('#doc-title').focus();$('#doc-title').select()}
    toast('已新建文档','ok');
  }catch(e){toast(e.message,'err')}
}

// Slash Command (/) & WikiLink ([[) Floating Autocomplete
const SLASH_CMDS=[
  {label:'一级标题',hint:'# H1',ins:'# '},
  {label:'二级标题',hint:'## H2',ins:'## '},
  {label:'三级标题',hint:'### H3',ins:'### '},
  {label:'JavaScript 代码块',hint:'```js',ins:'```javascript\n\n```'},
  {label:'Python 代码块',hint:'```py',ins:'```python\n\n```'},
  {label:'Shell / Bash 代码块',hint:'```bash',ins:'```bash\n\n```'},
  {label:'SQL 代码块',hint:'```sql',ins:'```sql\n\n```'},
  {label:'HTML 代码块',hint:'```html',ins:'```html\n\n```'},
  {label:'提示卡片 (TIP)',hint:'Callout',ins:'> [!TIP]\n> '},
  {label:'警告卡片 (WARNING)',hint:'Callout',ins:'> [!WARNING]\n> '},
  {label:'待办事项',hint:'- [ ]',ins:'- [ ] '},
  {label:'Markdown 表格',hint:'Table',ins:'| 列1 | 列2 |\n| --- | --- |\n| 值1 | 值2 |'},
  {label:'当前日期时间',hint:'Date',ins:()=>new Date().toLocaleString('zh-CN',{hour12:false})},
  {label:'分割线',hint:'---',ins:'\n---\n'},
  {label:'双向链接 [[文档]]',hint:'WikiLink',ins:'[['},
  {label:'上传图片 / 附件',hint:'Upload',action:()=>$('#note-file-input').click()}
];

function closeFloatMenu(){state.floatMode='';state.floatTriggerPos=-1;$('#float-menu').classList.add('hidden')}
function openFloatMenu(mode,pos,query){
  state.floatMode=mode;state.floatTriggerPos=pos;state.floatIdx=0;
  const q=(query||'').toLowerCase();
  if(mode==='slash'){
    state.floatItems=SLASH_CMDS.filter(c=>!q||c.label.toLowerCase().includes(q)||c.hint.toLowerCase().includes(q));
  }else{
    state.floatItems=state.notes.filter(n=>!n.trashed&&n.id!==state.currentId&&(!q||String(n.title||'').toLowerCase().includes(q))).slice(0,12).map(n=>({label:n.title,hint:n.doc_type.toUpperCase(),ins:`[[${n.title}]]`}));
  }
  if(!state.floatItems.length){closeFloatMenu();return}
  const menu=$('#float-menu');
  const rect=$('#doc-content').getBoundingClientRect();
  menu.style.left=Math.min(window.innerWidth-260,Math.max(12,rect.left+28))+'px';
  menu.style.top=Math.min(window.innerHeight-290,Math.max(60,rect.top+68))+'px';
  renderFloatItems();
  menu.classList.remove('hidden');
}
function renderFloatItems(){
  $('#float-menu').innerHTML=state.floatItems.map((it,i)=>`<button class="float-item ${i===state.floatIdx?'active':''}" data-fidx="${i}"><span>${esc(it.label)}</span><small>${esc(it.hint||'')}</small></button>`).join('');
}
function applyFloatItem(idx){
  const item=state.floatItems[idx];if(!item)return;
  const ta=$('#doc-content');
  const end=ta.selectionStart;
  const start=state.floatTriggerPos;
  closeFloatMenu();
  if(item.action){ta.value=ta.value.slice(0,start)+ta.value.slice(end);ta.selectionStart=ta.selectionEnd=start;item.action();return}
  const text=typeof item.ins==='function'?item.ins():item.ins;
  ta.value=ta.value.slice(0,start)+text+ta.value.slice(end);
  const nextPos=start+text.length;
  ta.selectionStart=ta.selectionEnd=nextPos;
  ta.focus();schedulePreview();scheduleSave();
  if(text==='[[')openFloatMenu('wikilink',start,'');
}

// Ctrl+K Global Command Palette
function openCmdPalette(){
  $('#cmd-mask').classList.remove('hidden');
  $('#cmd-input').value='';
  renderCmdList('');
  setTimeout(()=>$('#cmd-input').focus(),20);
}
function closeCmdPalette(){$('#cmd-mask').classList.add('hidden')}
function renderCmdList(q){
  const ql=(q||'').trim().toLowerCase();
  const quickActs=[
    {label:'📅 打开 / 新建今日日记',hint:'Ctrl+D',run:()=>openDailyNote()},
    {label:'📝 新建 Markdown 笔记',hint:'新建',run:()=>createNewNote('markdown')},
    {label:'💻 新建代码片段',hint:'新建',run:()=>createNewNote('code')},
    {label:'🌐 新建 HTML 实时预览',hint:'新建',run:()=>createNewNote('html')},
    {label:'🌗 切换深色 / 浅色模式',hint:'主题',run:()=>$('#theme-btn').click()}
  ];
  const matchedNotes=state.notes.filter(n=>!n.trashed&&(!ql||String(n.title||'').toLowerCase().includes(ql)||String(n.tags||'').toLowerCase().includes(ql))).slice(0,14).map(n=>({
    label:n.title||'未命名文档',hint:`${n.doc_type.toUpperCase()} · ${fmtTime(n.updated_at).slice(5,16)}`,run:()=>openNote(n.id)
  }));
  state.cmdItems=[...matchedNotes,...quickActs.filter(a=>!ql||a.label.toLowerCase().includes(ql))];
  state.cmdIdx=0;
  $('#cmd-list').innerHTML=state.cmdItems.length?state.cmdItems.map((it,i)=>`<button class="cmd-row ${i===0?'active':''}" data-cidx="${i}"><span>${esc(it.label)}</span><small style="color:var(--muted)">${esc(it.hint)}</small></button>`).join(''):'<div style="padding:18px;text-align:center;color:var(--muted)">未找到匹配文档或命令</div>';
}

async function uploadFiles(fileList,noteId=null,insertMarkdown=false){
  const files=[...fileList];if(!files.length)return;
  for(const f of files){
    try{
      const fd=new FormData();fd.append('file',f,f.name);if(noteId)fd.append('note_id',String(noteId));
      const r=await fetch('/notes/api/files',{method:'POST',body:fd,credentials:'same-origin'});
      const j=await r.json().catch(()=>({error:r.statusText}));
      if(!r.ok)throw Error(j.error||r.statusText);
      state.files.unshift(j.file);
      if(j.access)updateQuotaUI(j.access);
      if(noteId&&state.currentId===noteId){
        state.currentFiles.unshift(j.file);renderAttachments();
        if(insertMarkdown){
          const isImg=(j.file.content_type||'').startsWith('image/');
          const url=`/notes/api/files/${j.file.id}/raw`;
          insertAtCursor(isImg?`![${j.file.filename}](${url})\n`:`[${j.file.filename}](${url}?download=1)\n`);
        }
      }
      toast(`已上传 ${f.name}`,'ok');
    }catch(e){toast(`上传 ${f.name} 失败：${e.message}`,'err')}
  }
  updateCounts();if(state.view==='files')renderVault();
}

function insertAtCursor(snippet){
  const ta=$('#doc-content');
  const s=ta.selectionStart,e=ta.selectionEnd;
  ta.value=ta.value.slice(0,s)+snippet+ta.value.slice(e);
  ta.selectionStart=ta.selectionEnd=s+snippet.length;
  ta.focus();schedulePreview();scheduleSave();
}

function renderVault(){
  const q=($('#vault-search').value||'').trim().toLowerCase();
  const list=state.files.filter(f=>!q||String(f.filename||'').toLowerCase().includes(q));
  $('#vault-stat').textContent=`${list.length} 个文件`;
  $('#vault-rows').innerHTML=list.length?list.map(f=>`<tr>
    <td><input type="checkbox" data-file-chk="${f.id}" ${state.selectedFiles.has(f.id)?'checked':''}></td>
    <td><b>${esc(f.filename)}</b></td>
    <td><span style="color:var(--muted);font-size:12px">${esc(f.content_type)}</span></td>
    <td>${fmtSize(f.size)}</td>
    <td><span class="type-pill markdown">${esc(backendNames[f.storage_backend]||f.storage_backend)}</span></td>
    <td><span style="color:var(--muted);font-size:12px">${fmtTime(f.created_at)}</span></td>
    <td style="white-space:nowrap">
      <a class="btn-soft" style="height:26px;padding:0 8px;font-size:12px" href="/notes/api/files/${f.id}/raw" target="_blank">预览</a>
      <a class="btn-soft" style="height:26px;padding:0 8px;font-size:12px" href="/notes/api/files/${f.id}/raw?download=1">下载</a>
      <button class="btn-danger-soft" style="height:26px;padding:0 8px;font-size:12px" data-file-del="${f.id}">删除</button>
    </td>
  </tr>`).join(''):'<tr><td colspan="7" style="text-align:center;padding:34px;color:var(--muted)">暂无保存的文件，点击上传或拖拽至此</td></tr>';
  $('#vault-batch-del').disabled=!state.selectedFiles.size;
  $('#vault-batch-del').textContent=state.selectedFiles.size?`批量删 (${state.selectedFiles.size})`:'批量删';
  $('#vault-all').checked=list.length>0&&state.selectedFiles.size===list.length;
}

function highlightNav(){
  $$('.sidebar .nav-item').forEach(b=>b.classList.toggle('active',b.dataset.view===state.view));
  renderNotebooks();renderTags();
}

function switchView(v,extra=null){
  state.view=v;state.selectedNotes.clear();
  if(v==='notebook')state.activeNotebook=extra;
  if(v==='tag')state.activeTag=extra;
  highlightNav();
  if(v==='files'){
    $('#mid-pane').classList.add('collapsed');
    $('#editor-view').classList.add('hidden');
    $('#empty-stage').classList.add('hidden');
    $('#vault-view').classList.remove('hidden');
    renderVault();
    if(isMobile())setMobilePane('files');
  }else{
    $('#mid-pane').classList.remove('collapsed');
    $('#vault-view').classList.add('hidden');
    if(state.currentNote)$('#editor-view').classList.remove('hidden');
    else $('#empty-stage').classList.remove('hidden');
    renderDocList();
    if(isMobile())setMobilePane('list');
  }
}

async function bootstrap(focusNoteId=null){
  try{
    const acc=await api('access');
    if(!acc.allowed){
      $('#no-access').classList.remove('hidden');
      $('#no-access-msg').textContent=acc.reason||'当前邮箱尚未开启云笔记权限。';
      if(acc.is_admin)$('#no-access-admin-link').classList.remove('hidden');
      return;
    }
    const j=await api('bootstrap');
    state.notebooks=j.notebooks||[];
    state.notes=j.notes||[];
    state.files=j.files||[];
    state.tags=j.tags||[];
    updateQuotaUI(j.access);
    $('#app').classList.remove('hidden');
    updateCounts();renderNotebooks();renderTree();renderTags();renderDocList();renderTabs();
    const targetId=focusNoteId||(state.notes.find(n=>!n.trashed)?.id||null);
    if(targetId)await openNote(targetId,!!focusNoteId);
  }catch(e){
    $('#no-access').classList.remove('hidden');
    $('#no-access-msg').textContent=e.message;
  }
}

// Event bindings
$('#theme-btn').onclick=()=>{
  const dark=document.documentElement.dataset.theme==='dark';
  if(dark){delete document.documentElement.dataset.theme;try{localStorage.setItem('flow-theme','light')}catch(_){}}
  else{document.documentElement.dataset.theme='dark';try{localStorage.setItem('flow-theme','dark')}catch(_){}}
};
$('#cmd-open-btn').onclick=openCmdPalette;
$('#btn-daily-note').onclick=openDailyNote;
$('#m-daily-btn').onclick=openDailyNote;
$('#empty-daily-btn').onclick=openDailyNote;
$('#toggle-mid-btn').onclick=()=>$('#mid-pane').classList.toggle('collapsed');
$('#m-back-list').onclick=()=>setMobilePane('list');
$('#new-note-btn').onclick=()=>$('#new-menu').classList.toggle('hidden');
$('#btn-outline').onclick=()=>{$('#outline-drawer').classList.toggle('hidden');$('#btn-outline').classList.toggle('active',!$('#outline-drawer').classList.contains('hidden'));updateOutlineAndStats()};
$('#close-outline').onclick=()=>{$('#outline-drawer').classList.add('hidden');$('#btn-outline').classList.remove('active')};

$$('#mobile-tabbar .mtab').forEach(b=>b.onclick=()=>{
  const p=b.dataset.mtab;
  if(p==='files'){state.view='files';highlightNav();setMobilePane('files')}
  else setMobilePane(p);
});

document.addEventListener('click',async e=>{
  if(!e.target.closest('#float-menu')&&e.target!==$('#doc-content'))closeFloatMenu();
  const fi=e.target.closest('[data-fidx]');if(fi){applyFloatItem(Number(fi.dataset.fidx));return}
  const ci=e.target.closest('[data-cidx]');if(ci){const it=state.cmdItems[Number(ci.dataset.cidx)];closeCmdPalette();it?.run?.();return}
  const cr=e.target.closest('[data-create]');if(cr){createNewNote(cr.dataset.create);return}
  const vw=e.target.closest('[data-view]');if(vw){switchView(vw.dataset.view);return}
  const tbClose=e.target.closest('[data-tab-close]');
  if(tbClose){e.stopPropagation();const id=Number(tbClose.dataset.tabClose);state.openTabs=state.openTabs.filter(x=>x!==id);if(state.currentId===id){const next=state.openTabs[state.openTabs.length-1];if(next)openNote(next,false);else{state.currentId=null;state.currentNote=null;$('#editor-view').classList.add('hidden');$('#empty-stage').classList.remove('hidden')}}renderTabs();return}
  const tbOpen=e.target.closest('[data-tab-open]');if(tbOpen){openNote(Number(tbOpen.dataset.tabOpen));return}
  const wl=e.target.closest('[data-wikilink]');
  if(wl){
    const targetTitle=wl.dataset.wikilink.trim();
    const hit=state.notes.find(n=>!n.trashed&&(n.title||'').trim().toLowerCase()===targetTitle.toLowerCase());
    if(hit)openNote(hit.id);
    else{const ok=await confirmDialog('创建双链文档',`文档「${targetTitle}」尚不存在，是否立即创建？`,'创建文档');if(ok)createNewNote('markdown',null,targetTitle)}
    return;
  }
  const jh=e.target.closest('[data-jump-h]');
  if(jh){const el=$(`#md-preview [data-hidx="${jh.dataset.jumpH}"]`);if(el){if(state.viewMode==='edit')setViewMode(isMobile()?'preview':'split');el.scrollIntoView({behavior:'smooth',block:'start'})}return}
  const nbRen=e.target.closest('[data-nb-rename]');
  if(nbRen){e.stopPropagation();const nb=state.notebooks.find(x=>String(x.id)===nbRen.dataset.nbRename);const name=await promptDialog('重命名笔记本','输入新名称',nb?.name||'');if(name){try{const j=await api('notebooks/'+nb.id,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name,color:nb.color})});Object.assign(nb,j.notebook);renderNotebooks();toast('已重命名','ok')}catch(err){toast(err.message,'err')}}return}
  const nbDel=e.target.closest('[data-nb-del]');
  if(nbDel){e.stopPropagation();const ok=await confirmDialog('删除笔记本','删除后其中文档将自动转移到其他笔记本，确认吗？','删除');if(ok){try{await api('notebooks/'+nbDel.dataset.nbDel,{method:'DELETE'});await bootstrap();toast('已删除笔记本','ok')}catch(err){toast(err.message,'err')}}return}
  const nb=e.target.closest('[data-nb]');if(nb){switchView('notebook',Number(nb.dataset.nb));return}
  const tg=e.target.closest('[data-tag]');if(tg){switchView('tag',tg.dataset.tag);return}
  const tTog=e.target.closest('[data-tree-toggle]');if(tTog){e.stopPropagation();const id=Number(tTog.dataset.treeToggle);if(state.collapsedIds.has(id))state.collapsedIds.delete(id);else state.collapsedIds.add(id);renderTree();return}
  const addCh=e.target.closest('[data-add-child]');if(addCh){e.stopPropagation();createNewNote('markdown',Number(addCh.dataset.addChild));return}
  const trRow=e.target.closest('[data-open]');if(trRow){openNote(Number(trRow.dataset.open));return}
  const card=e.target.closest('[data-card]');if(card&&!e.target.matches('input[type=checkbox]')){openNote(Number(card.dataset.card));return}
  const cpBtn=e.target.closest('[data-copy-code]');if(cpBtn){const code=cpBtn.parentElement.querySelector('code')?.textContent||'';navigator.clipboard.writeText(code).then(()=>toast('代码已复制','ok'));return}
  const insF=e.target.closest('[data-ins-file]');if(insF){const f=state.currentFiles.find(x=>String(x.id)===insF.dataset.insFile);if(f){const isImg=(f.content_type||'').startsWith('image/');insertAtCursor(isImg?`![${f.filename}](/notes/api/files/${f.id}/raw)\n`:`[${f.filename}](/notes/api/files/${f.id}/raw?download=1)\n`)}return}
  const delA=e.target.closest('[data-del-att]');if(delA){const ok=await confirmDialog('删除附件','确定永久删除此附件？不可恢复。','永久删除');if(ok){try{const j=await api('files/'+delA.dataset.delAtt,{method:'DELETE'});state.currentFiles=state.currentFiles.filter(x=>String(x.id)!==delA.dataset.delAtt);state.files=state.files.filter(x=>String(x.id)!==delA.dataset.delAtt);if(j.access)updateQuotaUI(j.access);renderAttachments();updateCounts();toast('附件已删除','ok')}catch(err){toast(err.message,'err')}}return}
  const delF=e.target.closest('[data-file-del]');if(delF){const ok=await confirmDialog('删除文件','确定永久删除此文件并释放空间？','永久删除');if(ok){try{const j=await api('files/'+delF.dataset.fileDel,{method:'DELETE'});state.files=state.files.filter(x=>String(x.id)!==delF.dataset.fileDel);state.selectedFiles.delete(Number(delF.dataset.fileDel));if(j.access)updateQuotaUI(j.access);renderVault();updateCounts();toast('文件已删除','ok')}catch(err){toast(err.message,'err')}}return}
});

// Interactive Todo Checkbox Toggle in Preview -> Writes Back to Markdown Source
$('#md-preview').addEventListener('change',e=>{
  const chk=e.target.closest('[data-todo-idx]');
  if(!chk)return;
  const targetIdx=Number(chk.dataset.todoIdx);
  let cur=0;
  const lines=$('#doc-content').value.split('\n');
  for(let i=0;i<lines.length;i++){
    if(/^\s*[-*]\s+\[[ xX]\]/.test(lines[i])){
      if(cur===targetIdx){
        lines[i]=lines[i].replace(/\[[ xX]\]/,chk.checked?'[x]':'[ ]');
        break;
      }
      cur++;
    }
  }
  $('#doc-content').value=lines.join('\n');
  renderPreviewNow(false);
  scheduleSave();
});

// Command Palette & Global Shortcuts
$('#cmd-mask').onclick=e=>{if(e.target===$('#cmd-mask'))closeCmdPalette()};
$('#cmd-input').oninput=()=>renderCmdList($('#cmd-input').value);
$('#cmd-input').onkeydown=e=>{
  if(e.key==='Escape'){closeCmdPalette();return}
  if(e.key==='ArrowDown'){e.preventDefault();state.cmdIdx=Math.min(state.cmdItems.length-1,state.cmdIdx+1);$$('#cmd-list .cmd-row').forEach((r,i)=>r.classList.toggle('active',i===state.cmdIdx));return}
  if(e.key==='ArrowUp'){e.preventDefault();state.cmdIdx=Math.max(0,state.cmdIdx-1);$$('#cmd-list .cmd-row').forEach((r,i)=>r.classList.toggle('active',i===state.cmdIdx));return}
  if(e.key==='Enter'){e.preventDefault();const it=state.cmdItems[state.cmdIdx];closeCmdPalette();it?.run?.()}
};

document.addEventListener('keydown',e=>{
  if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();openCmdPalette();return}
  if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='s'&&state.currentId){e.preventDefault();state.dirty=true;saveCurrentNote();return}
  if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='d'&&!e.shiftKey){e.preventDefault();openDailyNote();return}
});

// Editor Pro Keyboard (Tab indent, Ctrl+/ comment, Slash & [[ triggers)
$('#doc-content').addEventListener('keydown',e=>{
  const ta=$('#doc-content');
  if(state.floatMode){
    if(e.key==='ArrowDown'){e.preventDefault();state.floatIdx=(state.floatIdx+1)%state.floatItems.length;renderFloatItems();return}
    if(e.key==='ArrowUp'){e.preventDefault();state.floatIdx=(state.floatIdx-1+state.floatItems.length)%state.floatItems.length;renderFloatItems();return}
    if(e.key==='Enter'||e.key==='Tab'){e.preventDefault();applyFloatItem(state.floatIdx);return}
    if(e.key==='Escape'){e.preventDefault();closeFloatMenu();return}
  }
  if(e.key==='Tab'){
    e.preventDefault();
    const s=ta.selectionStart,en=ta.selectionEnd;
    if(e.shiftKey&&s>=2&&ta.value.slice(s-2,s)==='  '){ta.value=ta.value.slice(0,s-2)+ta.value.slice(en);ta.selectionStart=ta.selectionEnd=s-2}
    else{ta.value=ta.value.slice(0,s)+'  '+ta.value.slice(en);ta.selectionStart=ta.selectionEnd=s+2}
    schedulePreview();scheduleSave();return;
  }
  if((e.ctrlKey||e.metaKey)&&e.key==='/'){
    e.preventDefault();
    const s=ta.selectionStart,lineStart=ta.value.lastIndexOf('\n',s-1)+1;
    const prefix=(state.currentNote?.language==='python'||state.currentNote?.language==='bash'||state.currentNote?.language==='yaml'||state.currentNote?.language==='nginx')?'# ':'// ';
    if(ta.value.slice(lineStart,lineStart+prefix.length)===prefix){ta.value=ta.value.slice(0,lineStart)+ta.value.slice(lineStart+prefix.length);ta.selectionStart=ta.selectionEnd=Math.max(lineStart,s-prefix.length)}
    else{ta.value=ta.value.slice(0,lineStart)+prefix+ta.value.slice(lineStart);ta.selectionStart=ta.selectionEnd=s+prefix.length}
    schedulePreview();scheduleSave();
  }
});

$('#doc-content').addEventListener('input',()=>{
  const ta=$('#doc-content'),pos=ta.selectionStart,before=ta.value.slice(0,pos);
  const wm=before.match(/\[\[([^\[\]\n]{0,30})$/);
  const sm=state.currentNote?.doc_type==='markdown'?before.match(/(?:^|\s)(\/[^\s/]{0,20})$/):null;
  if(wm)openFloatMenu('wikilink',pos-wm[0].length,wm[1]);
  else if(sm)openFloatMenu('slash',pos-sm[1].length,sm[1].slice(1));
  else closeFloatMenu();
  schedulePreview();scheduleSave();
});
$('#doc-content').onscroll=()=>{$('#line-nums').scrollTop=$('#doc-content').scrollTop};
$('#doc-content').addEventListener('paste',e=>{
  const imgs=[...(e.clipboardData?.items||[])].filter(it=>it.kind==='file').map(it=>it.getAsFile()).filter(Boolean);
  if(imgs.length&&state.currentId){e.preventDefault();uploadFiles(imgs,state.currentId,true)}
});

$('#doc-title').oninput=scheduleSave;
$('#doc-tags').oninput=scheduleSave;
$('#doc-notebook').onchange=scheduleSave;
$('#doc-lang').onchange=()=>{renderPreviewNow(false);scheduleSave()};
$$('#doc-type-seg .seg-btn').forEach(b=>b.onclick=()=>{
  if(!state.currentNote)return;
  state.currentNote.doc_type=b.dataset.doctype;
  $$('#doc-type-seg .seg-btn').forEach(x=>x.classList.toggle('active',x===b));
  renderPreviewNow(true);scheduleSave();
});
$$('#view-mode-seg .seg-btn').forEach(b=>b.onclick=()=>setViewMode(b.dataset.vmode));
$$('#html-controls [data-vp]').forEach(b=>b.onclick=()=>{state.htmlVp=b.dataset.vp;$$('#html-controls [data-vp]').forEach(x=>x.classList.toggle('active',x===b));renderPreviewNow(true)});
$('#html-allow-js').onchange=()=>renderPreviewNow(true);
$('#btn-wrap').onclick=()=>{state.wrapCode=!state.wrapCode;$('#btn-wrap').classList.toggle('active',state.wrapCode);renderPreviewNow(false)};
$('#btn-font-sz').onclick=()=>{state.fontIdx=(state.fontIdx+1)%fontSizes.length;document.documentElement.style.setProperty('--editor-font',fontSizes[state.fontIdx])};
$('#btn-fmt-json').onclick=()=>{
  try{$('#doc-content').value=JSON.stringify(JSON.parse($('#doc-content').value),null,2);renderPreviewNow(false);scheduleSave();toast('JSON 已美化格式化','ok')}
  catch(e){toast('JSON 语法有误：'+e.message,'err')}
};

$$('#md-toolbar .md-tool[data-ins]').forEach(b=>b.onclick=()=>insertAtCursor(b.dataset.ins.replace(/\\n/g,'\n')));
$$('#md-toolbar .md-tool[data-wrap]').forEach(b=>b.onclick=()=>{const ta=$('#doc-content'),w=b.dataset.wrap,s=ta.selectionStart,en=ta.selectionEnd,sel=ta.value.slice(s,en)||'文本';ta.value=ta.value.slice(0,s)+w+sel+w+ta.value.slice(en);ta.focus();schedulePreview();scheduleSave()});
$('#md-insert-img').onclick=()=>$('#note-file-input').click();
$('#btn-attach').onclick=()=>$('#note-file-input').click();
$('#note-file-input').onchange=e=>{if(e.target.files.length&&state.currentId)uploadFiles(e.target.files,state.currentId,state.currentNote?.doc_type==='markdown');e.target.value=''};

$('#btn-pin').onclick=()=>{if(!state.currentNote)return;state.currentNote.pinned=state.currentNote.pinned?0:1;$('#btn-pin').classList.toggle('active',!!state.currentNote.pinned);scheduleSave()};
$('#btn-copy-doc').onclick=()=>navigator.clipboard.writeText($('#doc-content').value).then(()=>toast('已复制全文','ok'));
$('#btn-download-doc').onclick=()=>{if(!state.currentNote)return;const ext=state.currentNote.doc_type==='html'?'.html':state.currentNote.doc_type==='code'?'.txt':'.md';const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([$('#doc-content').value],{type:'text/plain;charset=utf-8'}));a.download=(state.currentNote.title||'note')+ext;a.click()};
$('#btn-revisions').onclick=async()=>{
  if(!state.currentId)return;
  try{
    const j=await api('notes/'+state.currentId+'/revisions');
    const revs=j.revisions||[];
    const html=revs.length?revs.map(r=>`<div style="padding:10px;border:1px solid var(--line);border-radius:8px;margin-bottom:8px;display:flex;justify-content:space-between;align-items:center;gap:10px"><div style="min-width:0"><b>${esc(r.title)}</b> <small style="color:var(--muted)">${fmtTime(r.created_at)} · ${fmtSize(r.content_len)}</small><div style="font-size:12px;color:var(--muted);margin-top:3px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${esc(r.preview||'')}</div></div><button class="btn-soft" data-rev-restore="${r.id}">恢复</button></div>`).join(''):'<p style="color:var(--muted)">暂无历史快照。</p>';
    openModal('历史版本快照',html,[{label:'关闭',cls:'btn-soft',onClick:closeModal}]);
    $$('[data-rev-restore]').forEach(b=>b.onclick=async()=>{try{await api(`notes/${state.currentId}/revisions/${b.dataset.revRestore}/restore`,{method:'POST'});closeModal();await openNote(state.currentId);toast('已恢复该历史版本','ok')}catch(err){toast(err.message,'err')}});
  }catch(e){toast(e.message,'err')}
};
$('#btn-trash-doc').onclick=async()=>{
  if(!state.currentId)return;
  const isTrash=!!state.currentNote?.trashed;
  const ok=await confirmDialog(isTrash?'永久删除文档':'移入回收站',isTrash?'确认永久删除此文档及其关联附件吗？':'将此文档（含子文档）移入回收站？',isTrash?'永久删除':'移入回收站');
  if(!ok)return;
  try{await api('notes/batch-delete',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({ids:[state.currentId],action:isTrash?'permanent':'trash'})});state.openTabs=state.openTabs.filter(x=>x!==state.currentId);state.currentId=null;state.currentNote=null;state.dirty=false;await bootstrap();toast(isTrash?'已永久删除':'已移入回收站','ok')}catch(e){toast(e.message,'err')}
};

$('#add-notebook-btn').onclick=async()=>{const name=await promptDialog('新建笔记本','例如：开发笔记、脚本库、日常备忘');if(!name)return;try{const j=await api('notebooks',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name})});state.notebooks.push(j.notebook);renderNotebooks();toast('笔记本已创建','ok')}catch(e){toast(e.message,'err')}};
let searchTimer=null;
$('#global-search').oninput=()=>{clearTimeout(searchTimer);const q=$('#global-search').value.trim();if(!q){if(state.view==='search')switchView('all');return}searchTimer=setTimeout(async()=>{try{const j=await api('notes?q='+encodeURIComponent(q));state.view='search';highlightNav();renderDocList(j.notes||[]);if(isMobile())setMobilePane('list')}catch(e){toast(e.message,'err')}},220)};

$('#toggle-batch-btn').onclick=()=>{state.batchMode=!state.batchMode;state.selectedNotes.clear();$('#toggle-batch-btn').classList.toggle('active',state.batchMode);renderDocList()};
$('#doc-list').onchange=e=>{const c=e.target.closest('[data-note-chk]');if(!c)return;const id=Number(c.dataset.noteChk);if(c.checked)state.selectedNotes.add(id);else state.selectedNotes.delete(id);updateBatchUI(filteredNotes())};
$('#batch-all').onchange=e=>{const list=filteredNotes();state.selectedNotes.clear();if(e.target.checked)list.forEach(n=>state.selectedNotes.add(n.id));renderDocList(list)};
$('#batch-delete').onclick=async()=>{const ids=[...state.selectedNotes];if(!ids.length)return;const act=state.view==='trash'?'permanent':'trash';const ok=await confirmDialog('批量操作',`确认${act==='permanent'?'永久删除':'移入回收站'}所选 ${ids.length} 篇文档吗？`,act==='permanent'?'永久删除':'移入回收站');if(!ok)return;try{await api('notes/batch-delete',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({ids,action:act})});state.selectedNotes.clear();if(ids.includes(state.currentId)){state.currentId=null;state.currentNote=null}await bootstrap();toast('批量操作完成','ok')}catch(e){toast(e.message,'err')}};
$('#batch-restore').onclick=async()=>{const ids=[...state.selectedNotes];if(!ids.length)return;try{await api('notes/batch-delete',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({ids,action:'restore'})});state.selectedNotes.clear();await bootstrap();toast(`已恢复 ${ids.length} 篇`,'ok')}catch(e){toast(e.message,'err')}};
$('#empty-trash-btn').onclick=async()=>{const ok=await confirmDialog('清空回收站','确定永久清空回收站中所有文档及附件吗？不可恢复。','确认清空');if(!ok)return;try{await api('trash/empty',{method:'POST'});state.currentId=null;state.currentNote=null;await bootstrap();toast('回收站已清空','ok')}catch(e){toast(e.message,'err')}};

$('#vault-upload-btn').onclick=()=>$('#vault-file-input').click();
$('#vault-drop').onclick=()=>$('#vault-file-input').click();
$('#vault-file-input').onchange=e=>{if(e.target.files.length)uploadFiles(e.target.files,null,false);e.target.value=''};
$('#vault-drop').ondragover=e=>{e.preventDefault();$('#vault-drop').classList.add('over')};
$('#vault-drop').ondragleave=()=>$('#vault-drop').classList.remove('over');
$('#vault-drop').ondrop=e=>{e.preventDefault();$('#vault-drop').classList.remove('over');if(e.dataTransfer?.files?.length)uploadFiles(e.dataTransfer.files,null,false)};
$('#vault-search').oninput=renderVault;
$('#vault-rows').onchange=e=>{const c=e.target.closest('[data-file-chk]');if(!c)return;const id=Number(c.dataset.fileChk);if(c.checked)state.selectedFiles.add(id);else state.selectedFiles.delete(id);renderVault()};
$('#vault-all').onchange=e=>{state.selectedFiles.clear();if(e.target.checked)state.files.forEach(f=>state.selectedFiles.add(f.id));renderVault()};
$('#vault-batch-del').onclick=async()=>{const ids=[...state.selectedFiles];if(!ids.length)return;const ok=await confirmDialog('批量删除文件',`确定永久删除所选 ${ids.length} 个文件？不可恢复。`,'永久删除');if(!ok)return;try{const j=await api('files/batch-delete',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({ids})});state.files=state.files.filter(f=>!ids.includes(f.id));state.selectedFiles.clear();if(j.access)updateQuotaUI(j.access);renderVault();updateCounts();toast(`已删除 ${j.deleted} 个文件`,'ok')}catch(e){toast(e.message,'err')}};

$('#btn-export-zip').onclick=()=>{location.href='/notes/api/export'};
$('#btn-import-zip').onclick=()=>$('#import-zip-input').click();
$('#import-zip-input').onchange=async e=>{
  const f=e.target.files?.[0];e.target.value='';if(!f)return;
  try{
    if(f.name.toLowerCase().endsWith('.zip')){
      const fd=new FormData();fd.append('file',f,f.name);
      const r=await fetch('/notes/api/import',{method:'POST',body:fd,credentials:'same-origin'});
      const j=await r.json().catch(()=>({error:r.statusText}));
      if(!r.ok)throw Error(j.error||r.statusText);
      toast(`导入成功：${j.notes} 篇文档、${j.files} 个文件`,'ok');await bootstrap();
    }else{
      const text=await f.text(),ext=f.name.split('.').pop().toLowerCase();
      const dt=(ext==='html'||ext==='htm')?'html':(ext==='md'||ext==='txt')?'markdown':'code';
      const j=await api('notes',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({title:f.name.replace(/\.[^.]+$/,''),doc_type:dt,language:ext,content:text})});
      state.notes.unshift(j.note);updateCounts();renderTree();renderDocList();await openNote(j.note.id);
      toast(`已导入 ${f.name}`,'ok');
    }
  }catch(err){toast('导入失败：'+err.message,'err')}
};

window.addEventListener('resize',()=>{
  if(isMobile()&&state.viewMode==='split')setViewMode('edit');
  updateLineNumbers();
});

bootstrap();
})();
</script>
</body>
</html>
"""
