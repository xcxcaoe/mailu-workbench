#!/usr/bin/env python3
"""SiYuan-style Block-Based WYSIWYG Mailu Cloud Notes SPA (/notes/).

Architecture:
- True Block-Based Document Flow ("各是各"): mix Headings, Paragraphs, Todos, Callouts, Quotes,
  Dividers, Images, Tables, independent Code Blocks, and multiple independent HTML Preview Blocks
  seamlessly inside the SAME clean paper document.
- Zero messy split-screen source dump: HTML blocks render directly as clean, isolated, auto-height
  cards on the page. Hover (or tap on mobile) reveals the SiYuan-style floating pill (✎ Edit / Copy / ⋮).
- Clicking ✎ on any HTML block opens a dedicated single-block Modal Editor (Source / Split / Preview,
  one-click HTML+CSS+JS Beautify, Minify, Find & Replace, Copy, Save) without touching any other block!
- SiYuan '/' Slash Command Menu + left '+' handle + bottom quick-insert bar + Smart HTML Paste detection.
- Full backward compatibility with all existing Markdown / Code / HTML notes in SQLite (zero schema change),
  plus one-click Raw Markdown Source toggle for power users.
- Zero-tear Mobile App Architecture (<= 820px bottom 4-tab bar, 100dvh, 16px anti-iOS-zoom inputs,
  full-screen touch-friendly block editor modal, zero horizontal overflow).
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
  --code-bg:#f8fafc;--shadow:0 12px 36px rgba(15,23,42,.14);
  --editor-font:15px;
  font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;
}
html[data-theme="dark"]{
  --bg:#0c111d;--bg-sidebar:#101624;--bg-list:#0e1420;--bg-hover:#1a2234;--bg-active:#1c2947;
  --ink:#f1f5f9;--ink-2:#cbd5e1;--muted:#94a3b8;--line:#1f293d;--line-soft:#161f30;
  --accent:#6b8afd;--accent-hover:#819cff;--accent-soft:rgba(107,138,253,.16);--accent-text:#93b4ff;
  --ok:#34d399;--ok-soft:rgba(16,185,129,.15);--warn:#fbbf24;--warn-soft:rgba(245,158,11,.16);
  --danger:#fb7185;--danger-soft:rgba(244,63,94,.16);--purple:#a78bfa;--purple-soft:rgba(167,139,250,.15);
  --code-bg:#090e18;--shadow:0 18px 44px rgba(0,0,0,.55);
}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html,body{height:100%;width:100%;margin:0;padding:0;background:var(--bg);color:var(--ink);font-size:14px;line-height:1.6;overflow:hidden;overscroll-behavior:none}
button,input,select,textarea{font:inherit;color:inherit}
a{color:var(--accent);text-decoration:none}

/* Layout */
.app{display:flex;height:100dvh;width:100%;overflow:hidden;position:relative}
.sidebar{width:248px;flex:none;background:var(--bg-sidebar);border-right:1px solid var(--line);display:flex;flex-direction:column;min-height:0}
.mid-pane{width:272px;flex:none;background:var(--bg-list);border-right:1px solid var(--line);display:flex;flex-direction:column;min-height:0}
.mid-pane.collapsed{display:none}
.app.focus-mode .sidebar,.app.focus-mode .mid-pane{display:none!important}
.main-pane{flex:1;min-width:0;display:flex;flex-direction:column;background:var(--bg);min-height:0;overflow:hidden}
.outline-drawer{width:244px;flex:none;background:var(--bg-list);border-left:1px solid var(--line);display:flex;flex-direction:column;min-height:0;overflow:hidden}

/* Brand & Nav */
.brand-bar{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:13px 12px 9px;flex:none}
.brand-left{display:flex;align-items:center;gap:9px;min-width:0}
.brand-logo{width:30px;height:30px;border-radius:9px;background:linear-gradient(135deg,#4f6ef7,#6d8bff);color:#fff;display:grid;place-items:center;flex:none;box-shadow:0 4px 12px rgba(79,110,247,.26)}
.brand-title{font-weight:700;font-size:14.5px;letter-spacing:-.2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.brand-user{font-size:11px;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.icon-btn{width:30px;height:30px;border:1px solid transparent;border-radius:7px;background:transparent;color:var(--muted);display:inline-grid;place-items:center;cursor:pointer;transition:background .12s,color .12s;padding:0;flex:none}
.icon-btn:hover{background:var(--bg-hover);color:var(--ink)}
.icon-btn.active{background:var(--accent-soft);color:var(--accent-text)}

.search-box{padding:0 11px 8px;display:flex;gap:6px;flex:none}
.search-wrap{position:relative;flex:1;display:flex;align-items:center;min-width:0}
.search-wrap svg{position:absolute;left:9px;color:var(--muted);pointer-events:none}
.search-wrap input{width:100%;height:33px;padding:0 9px 0 29px;border:1px solid var(--line);border-radius:8px;background:var(--bg);font-size:12.5px;outline:none}
.search-wrap input:focus{border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-soft)}
.daily-btn{height:33px;padding:0 9px;border:1px solid rgba(16,185,129,.28);border-radius:8px;background:var(--ok-soft);color:var(--ok);font-size:12px;font-weight:600;cursor:pointer;white-space:nowrap;display:inline-flex;align-items:center;gap:4px;flex:none}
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

/* Tabs Bar */
.doc-tabs{display:flex;align-items:center;gap:3px;padding:5px 10px 0;background:var(--bg-sidebar);border-bottom:1px solid var(--line);overflow-x:auto;scrollbar-width:none;flex:none}
.doc-tabs::-webkit-scrollbar{display:none}
.doc-tab{display:inline-flex;align-items:center;gap:6px;max-width:190px;height:31px;padding:0 10px;border:1px solid transparent;border-bottom:0;border-radius:8px 8px 0 0;background:transparent;color:var(--muted);font-size:12px;cursor:pointer;flex:none}
.doc-tab:hover{background:var(--bg-hover);color:var(--ink)}
.doc-tab.active{background:var(--bg);border-color:var(--line);color:var(--ink);font-weight:600;margin-bottom:-1px;padding-bottom:1px}
.doc-tab-t{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.doc-tab-x{width:16px;height:16px;border:0;border-radius:4px;background:transparent;color:var(--muted);display:inline-grid;place-items:center;padding:0;cursor:pointer;font-size:11px}
.doc-tab-x:hover{background:var(--bg-hover);color:var(--danger)}

/* Clean Topbar */
.editor-view{display:flex;flex-direction:column;flex:1;min-height:0;overflow:hidden}
.editor-topbar{min-height:46px;padding:6px 14px;border-bottom:1px solid var(--line-soft);display:flex;align-items:center;justify-content:space-between;gap:8px;flex:none;background:var(--bg)}
.topbar-left,.topbar-right{display:flex;align-items:center;gap:5px;min-width:0}
.save-badge{font-size:11.5px;color:var(--muted);padding:3px 9px;border-radius:99px;background:var(--bg-sidebar);white-space:nowrap}
.save-badge.ok{color:var(--ok);background:var(--ok-soft)}
.save-badge.saving{color:var(--accent-text);background:var(--accent-soft)}
.pill-btn{height:28px;padding:0 10px;border:1px solid var(--line);border-radius:7px;background:var(--bg);color:var(--ink-2);font-size:12px;font-weight:500;cursor:pointer;display:inline-flex;align-items:center;gap:5px;white-space:nowrap}
.pill-btn:hover{border-color:var(--accent);color:var(--accent-text);background:var(--accent-soft)}
.pill-btn.active{border-color:var(--accent);background:var(--accent-soft);color:var(--accent-text);font-weight:600}

/* =========================================================================
   SIYUAN-STYLE CLEAN PAPER BLOCK CANVAS
   ========================================================================= */
.editor-body-wrap{flex:1;min-height:0;display:flex;overflow:hidden}
.canvas-scroll{flex:1;min-width:0;overflow-y:auto;overflow-x:hidden;-webkit-overflow-scrolling:touch;background:var(--bg);scroll-behavior:smooth}
.paper{max-width:860px;margin:0 auto;padding:28px 46px 120px}
.paper-title{width:100%;border:0;outline:none;background:transparent;font-size:28px;font-weight:750;letter-spacing:-.5px;color:var(--ink);padding:0;margin:0 0 8px;line-height:1.3}
.paper-meta{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:22px;padding-bottom:14px;border-bottom:1px solid var(--line-soft);font-size:12px;color:var(--muted)}
.paper-meta select,.paper-meta input{height:27px;padding:0 8px;border:1px solid var(--line);border-radius:6px;background:var(--bg-sidebar);font-size:12px;outline:none;color:var(--ink-2)}
.paper-meta input:focus,.paper-meta select:focus{border-color:var(--accent);background:var(--bg)}

/* Individual Blocks ("各是各") */
.blocks-root{display:flex;flex-direction:column;gap:6px}
.blk{position:relative;border-radius:8px;transition:background .12s,box-shadow .12s;min-height:28px}
.blk-gutter{position:absolute;left:-42px;top:3px;width:38px;display:flex;align-items:center;justify-content:flex-end;gap:1px;opacity:0;transition:opacity .12s;user-select:none}
.blk:hover>.blk-gutter,.blk:focus-within>.blk-gutter,.blk.menu-open>.blk-gutter{opacity:1}
.gutter-btn{width:20px;height:22px;border:0;border-radius:5px;background:transparent;color:var(--muted);cursor:pointer;display:inline-grid;place-items:center;font-size:13px;padding:0;line-height:1}
.gutter-btn:hover{background:var(--bg-hover);color:var(--ink)}

/* Inline Editable Blocks (Paragraph / Heading / Todo / Quote / Callout) */
.blk-ta{width:100%;border:0;outline:none;resize:none;background:transparent;color:var(--ink);font-size:var(--editor-font);line-height:1.75;padding:3px 4px;margin:0;overflow:hidden;display:block;white-space:pre-wrap;overflow-wrap:anywhere}
.blk-ta::placeholder{color:var(--muted);opacity:.55}
.blk-render{padding:3px 4px;font-size:var(--editor-font);line-height:1.75;min-height:28px;cursor:text;white-space:pre-wrap;overflow-wrap:anywhere}
.blk-render.is-empty{color:var(--muted);opacity:.45}

.blk-h1 .blk-ta,.blk-h1 .blk-render{font-size:24px;font-weight:750;letter-spacing:-.3px;line-height:1.35;margin-top:14px;padding-bottom:6px;border-bottom:1px solid var(--line-soft)}
.blk-h2 .blk-ta,.blk-h2 .blk-render{font-size:19.5px;font-weight:700;letter-spacing:-.2px;line-height:1.4;margin-top:12px}
.blk-h3 .blk-ta,.blk-h3 .blk-render{font-size:16.5px;font-weight:680;line-height:1.45;margin-top:8px}
.blk-h4 .blk-ta,.blk-h4 .blk-render{font-size:15px;font-weight:650;color:var(--ink-2);margin-top:6px}

.blk-todo-row{display:flex;align-items:flex-start;gap:9px;padding:2px 4px}
.blk-todo-row input[type=checkbox]{width:16px;height:16px;margin-top:6px;accent-color:var(--accent);cursor:pointer;flex:none}
.blk-todo-row.done .blk-ta,.blk-todo-row.done .blk-render{text-decoration:line-through;color:var(--muted)}

.blk-quote-box{border-left:3.5px solid var(--accent);background:var(--bg-sidebar);border-radius:0 8px 8px 0;padding:8px 14px;margin:4px 0}
.blk-callout-box{border-left:3.5px solid var(--accent);background:var(--accent-soft);border-radius:9px;padding:10px 14px;margin:6px 0}
.blk-callout-box.tip{border-left-color:var(--ok);background:var(--ok-soft)}
.blk-callout-box.warning{border-left-color:var(--warn);background:var(--warn-soft)}
.blk-callout-box.important{border-left-color:var(--purple);background:var(--purple-soft)}
.callout-head{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:4px}
.callout-kind-sel{border:0;background:transparent;font-size:12px;font-weight:700;cursor:pointer;outline:none;padding:0;color:var(--accent-text)}
.blk-callout-box.tip .callout-kind-sel{color:var(--ok)}
.blk-callout-box.warning .callout-kind-sel{color:var(--warn)}
.blk-callout-box.important .callout-kind-sel{color:var(--purple)}

.blk-divider{padding:12px 0;cursor:pointer}
.blk-divider hr{border:0;border-top:1px solid var(--line);margin:0}

.blk-img-box{margin:8px 0;text-align:center;position:relative}
.blk-img-box img{max-width:100%;border-radius:10px;border:1px solid var(--line);display:inline-block}
.blk-img-cap{font-size:12px;color:var(--muted);margin-top:5px}

.blk-table-box{margin:8px 0;overflow-x:auto;border:1px solid var(--line);border-radius:9px;position:relative}
.blk-table-box table{width:100%;border-collapse:collapse;font-size:13.5px}
.blk-table-box th,.blk-table-box td{border-bottom:1px solid var(--line);border-right:1px solid var(--line);padding:8px 11px;text-align:left}
.blk-table-box th:last-child,.blk-table-box td:last-child{border-right:0}
.blk-table-box tr:last-child td{border-bottom:0}
.blk-table-box th{background:var(--bg-sidebar);font-weight:600}

/* Inline rich markdown tokens */
.md-inline-code{padding:1.5px 5px;border-radius:5px;background:var(--code-bg);border:1px solid var(--line);font:12.5px ui-monospace,Consolas,monospace;color:#d63384}
html[data-theme="dark"] .md-inline-code{color:#f472b6}
.wikilink{display:inline-flex;align-items:center;padding:0 6px;border-radius:5px;background:var(--purple-soft);color:var(--purple);font-weight:500;cursor:pointer;border:1px solid rgba(124,58,237,.18)}
.wikilink:hover{background:var(--purple);color:#fff}

/* =========================================================================
   SIYUAN-STYLE INDEPENDENT HTML BLOCK (Bounded Card + Anti-100vh Loop!)
   ========================================================================= */
.blk-html{
  margin:12px 0;padding:0;
  border:1px solid var(--line);border-radius:12px;
  background:var(--bg-list);overflow:hidden;
  box-shadow:0 2px 10px rgba(15,23,42,.04);
  transition:border-color .15s,box-shadow .15s;
}
.blk-html:hover{border-color:rgba(79,110,247,.42);box-shadow:0 4px 16px rgba(79,110,247,.08)}
.blk-float-bar{
  position:absolute;top:10px;right:10px;z-index:12;
  display:inline-flex;align-items:center;gap:2px;
  padding:3px 4px;border-radius:8px;
  background:rgba(30,41,59,.84);color:#fff;backdrop-filter:blur(6px);
  box-shadow:0 4px 14px rgba(0,0,0,.22);
  opacity:0;pointer-events:none;transition:opacity .14s ease;
}
.blk-html:hover .blk-float-bar,.blk-html:focus-within .blk-float-bar,.blk-html.menu-open .blk-float-bar,
.blk-table-wrap:hover .blk-float-bar,.blk-img-wrap:hover .blk-float-bar{opacity:1;pointer-events:auto}
.bfb-btn{height:26px;padding:0 8px;border:0;border-radius:6px;background:transparent;color:#fff;font-size:12px;cursor:pointer;display:inline-flex;align-items:center;gap:4px;white-space:nowrap}
.bfb-btn:hover{background:rgba(255,255,255,.16)}
.bfb-sep{width:1px;height:14px;background:rgba(255,255,255,.22);margin:0 1px}

.html-blk-frame{width:100%;min-height:72px;height:220px;border:0;display:block;background:transparent;transition:height .15s ease}
.html-blk-empty{padding:26px 16px;text-align:center;color:var(--muted);font-size:13px;cursor:pointer}
.html-blk-empty:hover{color:var(--accent-text);background:var(--accent-soft)}

/* =========================================================================
   SIYUAN-STYLE PRO CODE BLOCK (Line Numbers + Collapse + Inline Edit + Wrap)
   ========================================================================= */
.blk-code{margin:12px 0;border:1px solid var(--line);border-radius:10px;background:var(--code-bg);overflow:hidden}
.blk-code-head{display:flex;align-items:center;justify-content:space-between;gap:6px;padding:6px 10px;border-bottom:1px solid var(--line-soft);background:var(--bg-list);font-size:12px;flex-wrap:wrap}
.blk-code-left{display:flex;align-items:center;gap:6px}
.blk-code-lang{border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--ink-2);height:24px;padding:0 7px;font-size:11.5px;outline:none;cursor:pointer}
.blk-code-meta{font-size:11px;color:var(--muted);white-space:nowrap}
.blk-code-acts{display:flex;align-items:center;gap:2px;flex-wrap:wrap}
.blk-code-btn{height:24px;padding:0 7px;border:1px solid transparent;border-radius:6px;background:transparent;color:var(--muted);font-size:11.5px;cursor:pointer;display:inline-flex;align-items:center;gap:3px;white-space:nowrap}
.blk-code-btn:hover{background:var(--bg-hover);color:var(--ink);border-color:var(--line)}
.blk-code-btn.active{background:var(--accent-soft);color:var(--accent-text);border-color:rgba(79,110,247,.25)}
.blk-code-body{display:flex;min-width:0;overflow-x:auto}
.blk-code-body.collapsed{display:none}
.blk-code-lns{width:40px;padding:12px 8px 12px 0;text-align:right;font:12.5px/1.64 ui-monospace,"JetBrains Mono",Consolas,monospace;color:var(--muted);opacity:.68;background:var(--bg-list);border-right:1px solid var(--line-soft);user-select:none;white-space:pre;flex:none}
.blk-code-pre{flex:1;min-width:0;margin:0;padding:12px 14px;overflow-x:auto;font:13px/1.64 ui-monospace,"JetBrains Mono",Consolas,monospace;cursor:text;white-space:pre;word-break:normal}
.blk-code-pre.wrap-on{white-space:pre-wrap;word-break:break-word;overflow-x:hidden}
.blk-code-inline-ta{flex:1;width:100%;min-height:90px;border:0;outline:none;resize:none;padding:12px 14px;background:var(--bg);color:var(--ink);font:13px/1.64 ui-monospace,"JetBrains Mono",Consolas,monospace;tab-size:2;white-space:pre;overflow-x:auto;display:block}
.blk-code-inline-ta.wrap-on{white-space:pre-wrap;overflow-wrap:anywhere;overflow-x:hidden}
.tok-kw{color:#4f46e5;font-weight:600}.tok-str{color:#059669}.tok-num{color:#d97706}.tok-com{color:#94a3b8;font-style:italic}.tok-tag{color:#e11d48}
html[data-theme="dark"] .tok-kw{color:#93b4ff}html[data-theme="dark"] .tok-str{color:#34d399}html[data-theme="dark"] .tok-num{color:#fbbf24}html[data-theme="dark"] .tok-tag{color:#fb7185}

/* SiYuan Read-Only Document Lock Mode */
.lock-banner{padding:6px 14px;background:var(--warn-soft);border-bottom:1px solid rgba(217,119,6,.25);color:var(--warn);font-size:12px;display:flex;align-items:center;justify-content:space-between;gap:8px;flex:none}
.editor-view.doc-locked .blk-gutter,
.editor-view.doc-locked #add-block-bar,
.editor-view.doc-locked #btn-insert-slash,
.editor-view.doc-locked #btn-raw-toggle,
.editor-view.doc-locked #btn-attach,
.editor-view.doc-locked [data-be-open],
.editor-view.doc-locked [data-blk-menu],
.editor-view.doc-locked [data-code-fmt],
.editor-view.doc-locked [data-del-att],
.editor-view.doc-locked [data-ins-file]{display:none!important}
.editor-view.doc-locked .blk-render{cursor:default}
.editor-view.doc-locked .blk-code-pre{cursor:default}
.editor-view.doc-locked .blk-code-lang,.editor-view.doc-locked .callout-kind-sel{pointer-events:none;opacity:.85}
#btn-lock.locked{background:var(--warn-soft);color:var(--warn);border-color:rgba(217,119,6,.32)}

/* Bottom Quick-Insert Bar (Always easy to add another independent block!) */
.add-block-bar{margin-top:18px;padding:10px 12px;border:1px dashed var(--line);border-radius:10px;display:flex;align-items:center;gap:6px;flex-wrap:wrap;background:var(--bg-list);opacity:.78;transition:opacity .15s,border-color .15s}
.add-block-bar:hover{opacity:1;border-color:var(--accent)}
.add-blk-chip{height:28px;padding:0 10px;border:1px solid var(--line);border-radius:7px;background:var(--bg);color:var(--ink-2);font-size:12px;cursor:pointer;display:inline-flex;align-items:center;gap:5px;white-space:nowrap}
.add-blk-chip:hover{border-color:var(--accent);color:var(--accent-text);background:var(--accent-soft)}
.add-blk-chip.primary{border-color:rgba(79,110,247,.32);background:var(--accent-soft);color:var(--accent-text);font-weight:600}

/* Raw Markdown Source Mode (Optional Toggle) */
.raw-mode-wrap{flex:1;min-height:0;display:flex;flex-direction:column;overflow:hidden}
.raw-mode-bar{padding:7px 14px;border-bottom:1px solid var(--line);background:var(--bg-list);display:flex;align-items:center;justify-content:space-between;gap:8px;font-size:12px;color:var(--muted)}
.raw-ta{flex:1;width:100%;border:0;outline:none;resize:none;padding:18px 24px;background:var(--bg);color:var(--ink);font:13.5px/1.7 ui-monospace,"JetBrains Mono",Consolas,monospace;white-space:pre-wrap;overflow-wrap:anywhere;overflow:auto}

/* =========================================================================
   SINGLE-BLOCK DEDICATED MODAL EDITOR (Matches Screenshot #2!)
   ========================================================================= */
.be-mask{position:fixed;inset:0;z-index:160;background:rgba(15,23,42,.56);display:flex;align-items:center;justify-content:center;padding:18px;backdrop-filter:blur(2px)}
.be-box{width:min(1080px,100%);height:min(84dvh,780px);background:var(--bg);border:1px solid var(--line);border-radius:14px;box-shadow:var(--shadow);display:flex;flex-direction:column;overflow:hidden}
.be-head{padding:10px 14px;border-bottom:1px solid var(--line);background:var(--bg-sidebar);display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;flex:none}
.be-head-left,.be-head-right{display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.be-title{font-weight:700;font-size:14px;display:inline-flex;align-items:center;gap:6px}
.seg-group{display:inline-flex;padding:2.5px;border-radius:8px;background:var(--bg);border:1px solid var(--line)}
.seg-btn{height:26px;padding:0 10px;border:0;border-radius:6px;background:transparent;color:var(--muted);font-size:12px;font-weight:500;cursor:pointer;white-space:nowrap}
.seg-btn.active{background:var(--accent-soft);color:var(--accent-text);font-weight:600}
.be-tool{height:29px;padding:0 9px;border:1px solid var(--line);border-radius:7px;background:var(--bg);color:var(--ink-2);font-size:12px;cursor:pointer;display:inline-flex;align-items:center;gap:4px;white-space:nowrap}
.be-tool:hover{border-color:var(--accent);color:var(--accent-text);background:var(--accent-soft)}
.be-tool.active{border-color:var(--accent);background:var(--accent-soft);color:var(--accent-text);font-weight:600}
.be-minify-tip{padding:7px 14px;background:var(--accent-soft);border-bottom:1px solid rgba(79,110,247,.2);display:flex;align-items:center;justify-content:space-between;gap:8px;font-size:12px;color:var(--accent-text);flex:none}
.be-findbar{padding:7px 12px;border-bottom:1px solid var(--line);background:var(--bg-list);display:flex;align-items:center;gap:6px;flex-wrap:wrap;font-size:12px;flex:none}
.be-findbar input{height:28px;padding:0 8px;border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--ink);font-size:12.5px;outline:none;min-width:120px;flex:1;max-width:200px}
.be-findbar input:focus{border-color:var(--accent)}
.be-body{flex:1;min-height:0;display:flex;overflow:hidden}
.be-edit-col{flex:1 1 52%;min-width:0;display:flex;flex-direction:column;border-right:1px solid var(--line);overflow:hidden}
.be-prev-col{flex:1 1 48%;min-width:0;display:flex;flex-direction:column;background:var(--bg-sidebar);overflow:hidden}
.be-body.mode-code .be-prev-col{display:none}
.be-body.mode-code .be-edit-col{flex:1 1 100%;border-right:0}
.be-body.mode-preview .be-edit-col{display:none}
.be-body.mode-preview .be-prev-col{flex:1 1 100%}
.be-ta{flex:1;width:100%;height:100%;border:0;outline:none;resize:none;padding:16px 18px;background:var(--bg);color:var(--ink);font:13.5px/1.68 ui-monospace,"JetBrains Mono",Consolas,monospace;tab-size:2;white-space:pre-wrap;overflow-wrap:anywhere;word-break:break-word;overflow:auto;-webkit-overflow-scrolling:touch}
.be-ta.nowrap{white-space:pre;overflow-wrap:normal;word-break:normal;overflow-x:auto}
.be-prev-bar{padding:6px 12px;border-bottom:1px solid var(--line);background:var(--bg-list);display:flex;align-items:center;justify-content:space-between;gap:8px;font-size:12px;color:var(--muted);flex:none}
.be-prev-stage{flex:1;overflow:auto;padding:14px;display:flex;justify-content:center;align-items:stretch}
.be-prev-frame{width:100%;height:100%;border:1px solid var(--line);border-radius:10px;background:#fff;transition:width .2s}
.be-prev-frame.vp-mobile{width:390px;max-width:100%}
.be-foot{padding:8px 14px;border-top:1px solid var(--line);background:var(--bg-sidebar);display:flex;align-items:center;justify-content:space-between;gap:8px;font-size:12px;color:var(--muted);flex:none}

/* SiYuan-Style '/' Slash Command Menu & Block Context Menu (Matches Screenshot #3 & #4!) */
.float-menu{position:fixed;z-index:180;width:276px;max-height:360px;overflow-y:auto;background:var(--bg);border:1px solid var(--line);border-radius:12px;box-shadow:0 16px 42px rgba(15,23,42,.18);padding:6px}
.float-sec{padding:6px 10px 4px;font-size:11px;font-weight:600;color:var(--muted)}
.float-sep{height:1px;background:var(--line-soft);margin:4px 6px}
.float-item{display:flex;align-items:center;gap:9px;width:100%;border:0;background:transparent;color:var(--ink);padding:7px 10px;border-radius:8px;cursor:pointer;text-align:left;font-size:13px}
.float-item:hover,.float-item.active{background:var(--bg-hover);color:var(--ink)}
.float-item.active{background:var(--accent-soft);color:var(--accent-text)}
.float-ic{width:22px;height:22px;border-radius:5px;display:inline-grid;place-items:center;font-size:13px;font-weight:700;flex:none;color:var(--ink-2)}
.float-item.active .float-ic{color:var(--accent-text)}
.float-item small{margin-left:auto;font-size:11px;color:var(--muted);font-family:ui-monospace,Consolas,monospace}

/* Outline Drawer & Statusbar & Attachments */
.drawer-head{padding:11px 12px;border-bottom:1px solid var(--line);display:flex;align-items:center;justify-content:space-between;font-size:12.5px;font-weight:650}
.drawer-scroll{flex:1;overflow-y:auto;padding:8px 10px 14px;font-size:12.5px}
.drawer-sec{font-size:11px;font-weight:600;color:var(--muted);margin:10px 0 6px;text-transform:uppercase}
.outline-item{display:block;width:100%;border:0;background:transparent;color:var(--ink-2);text-align:left;padding:5px 8px;border-radius:6px;cursor:pointer;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:12.5px}
.outline-item:hover{background:var(--bg-hover);color:var(--accent-text)}
.backlink-card{display:block;width:100%;border:1px solid var(--line);background:var(--bg);color:var(--ink);text-align:left;padding:7px 9px;border-radius:7px;cursor:pointer;margin-bottom:6px;font-size:12px}
.backlink-card:hover{border-color:var(--accent);color:var(--accent-text)}

.editor-statusbar{height:28px;padding:0 14px;border-top:1px solid var(--line-soft);background:var(--bg-list);display:flex;align-items:center;justify-content:space-between;gap:10px;font-size:11px;color:var(--muted);flex:none}
.attach-strip{padding:7px 14px;border-top:1px solid var(--line-soft);background:var(--bg-list);display:flex;align-items:center;gap:8px;flex-wrap:wrap;flex:none}
.attach-chip{display:inline-flex;align-items:center;gap:6px;padding:3px 9px;border:1px solid var(--line);border-radius:7px;background:var(--bg);font-size:12px}
.attach-chip button{border:0;background:transparent;color:var(--muted);cursor:pointer;padding:0 2px}
.attach-chip button:hover{color:var(--danger)}

/* Command Palette & Generic Modal & Vault & Toast */
.cmd-mask{position:fixed;inset:0;z-index:170;background:rgba(15,23,42,.48);display:flex;align-items:flex-start;justify-content:center;padding:10vh 16px 16px}
.cmd-box{width:min(560px,100%);background:var(--bg);border:1px solid var(--line);border-radius:12px;box-shadow:var(--shadow);overflow:hidden}
.cmd-input{width:100%;height:46px;padding:0 16px;border:0;border-bottom:1px solid var(--line);background:transparent;font-size:15px;outline:none}
.cmd-list{max-height:340px;overflow:auto;padding:6px}
.cmd-row{display:flex;align-items:center;justify-content:space-between;gap:8px;width:100%;border:0;background:transparent;color:var(--ink);padding:9px 11px;border-radius:8px;cursor:pointer;text-align:left;font-size:13px}
.cmd-row:hover,.cmd-row.active{background:var(--accent-soft);color:var(--accent-text)}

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
.modal-mask{position:fixed;inset:0;z-index:190;background:rgba(15,23,42,.5);display:flex;align-items:center;justify-content:center;padding:16px}
.modal-box{width:min(620px,100%);max-height:calc(100dvh - 32px);overflow:auto;background:var(--bg);border:1px solid var(--line);border-radius:12px;padding:20px 22px;box-shadow:var(--shadow)}
.modal-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:14px}.modal-head h3{margin:0;font-size:16px}
.modal-foot{display:flex;justify-content:flex-end;gap:8px;margin-top:16px}
.toast-wrap{position:fixed;right:16px;bottom:20px;z-index:220;display:flex;flex-direction:column;gap:8px;pointer-events:none}
.toast{padding:10px 14px;border-radius:9px;background:#111827;color:#fff;font-size:13px;box-shadow:0 8px 24px rgba(0,0,0,.22);max-width:340px}
.toast.ok{background:#059669}.toast.err{background:#e11d48}

.mobile-tabbar{display:none}
.m-only{display:none}

/* =========================================================================
   ZERO-TEAR, ZERO-JANK MOBILE APP ARCHITECTURE (<= 820px)
   Touch-first: floating edit buttons always visible on HTML/Code blocks,
   full-screen block editor modal, 16px anti-iOS-zoom inputs, 0px overflow!
   ========================================================================= */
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
  .editor-topbar{padding:6px 8px;min-height:44px;gap:4px;flex-wrap:nowrap}
  .topbar-left,.topbar-right{gap:3px}
  .pill-btn{height:28px;padding:0 7px;font-size:11.5px;gap:3px}
  .editor-topbar .save-badge{display:none!important}
  .vault-view .editor-topbar{flex-wrap:wrap;gap:6px;padding:8px 10px}
  .vault-view .topbar-right{width:100%;justify-content:space-between}
  .vault-view #vault-search{flex:1;width:auto!important;min-width:110px}
  .paper{padding:16px 14px 88px;max-width:100%}
  .paper-title{font-size:22px}
  .blk-gutter{display:none!important}
  /* Always show clean action pill on HTML blocks on touch devices */
  .blk-float-bar{opacity:1!important;pointer-events:auto!important;top:6px;right:6px;padding:2px 3px}
  .blk-html{padding-top:38px;border-color:var(--line-soft)}
  /* 16px prevents iOS Safari automatic zoom tearing */
  input,select,textarea,.blk-ta,.be-ta,.raw-ta{font-size:16px!important}
  .be-mask{padding:0}
  .be-box{width:100%;height:100dvh;border-radius:0;border:0}
  .be-head{padding:8px 10px}
  .be-body .be-edit-col{flex:1 1 100%;border-right:0}
  .be-body .be-prev-col{display:none}
  .be-body.mode-preview .be-edit-col{display:none}
  .be-body.mode-preview .be-prev-col{display:flex;flex:1 1 100%}
  .outline-drawer{
    position:fixed;left:0;right:0;bottom:calc(56px + env(safe-area-inset-bottom,0px));
    width:100%!important;max-height:55dvh;z-index:85;border-left:0;border-top:1px solid var(--line);
    border-radius:14px 14px 0 0;box-shadow:0 -12px 32px rgba(0,0,0,.22);
  }
  .float-menu{left:12px!important;right:12px!important;width:auto!important;max-height:52dvh}
  .toast-wrap{bottom:calc(68px + env(safe-area-inset-bottom,0px));right:12px;left:12px}
  .toast{max-width:100%}
  .icon-btn{width:30px;height:30px}
  .editor-statusbar span:last-child{display:none}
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
  <!-- Pane 1: Sidebar -->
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
      <button id="btn-daily-note" class="daily-btn" title="今日日记 (Ctrl+D)">📅 日记</button>
    </div>

    <div class="nav-scroll">
      <button class="nav-item active" data-view="all"><span>全部文档</span><span id="cnt-all" class="cnt">0</span></button>
      <button class="nav-item" data-view="pinned"><span>置顶收藏</span><span id="cnt-pinned" class="cnt">0</span></button>
      <button class="nav-item" data-view="code"><span>代码笔记</span><span id="cnt-code" class="cnt">0</span></button>
      <button class="nav-item" data-view="html"><span>HTML 模板</span><span id="cnt-html" class="cnt">0</span></button>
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
        <button id="btn-import-zip" class="foot-btn" title="导入 ZIP / MD / HTML / 代码文件">导入恢复</button>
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
      <button class="new-card" data-create="markdown">📝<strong>空白文档</strong></button>
      <button class="new-card" data-create="html">🧩<strong>HTML 模板</strong></button>
      <button class="new-card" data-create="code">💻<strong>代码片段</strong></button>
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

  <!-- Pane 3: SiYuan Block Canvas -->
  <main class="main-pane">
    <div id="empty-stage" class="empty-stage">
      <div class="empty-card">
        <h2>思源式块级云笔记</h2>
        <p>在同一篇文档中自由混排文字、标题、待办、独立代码块与多个独立 HTML 卡片块，输入 <code>/</code> 随时插入任意块。</p>
        <div style="display:flex;gap:8px;justify-content:center;flex-wrap:wrap">
          <button class="btn-primary" data-create="markdown">新建空白文档</button>
          <button class="btn-soft" data-create="html">新建 HTML 模板</button>
          <button class="btn-soft" data-create="code">新建代码片段</button>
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
          <button id="btn-insert-slash" class="pill-btn" title="插入新块（HTML块 / 代码块 / 标题 / 待办等）">＋ 插入块</button>
          <button id="btn-raw-toggle" class="pill-btn" title="切换所见即所得块模式 / Markdown 原文模式">&lt;/&gt; 源码</button>
          <button id="btn-focus" class="icon-btn desktop-only" title="专注模式（隐藏侧栏）">⛶</button>
        </div>
        <div class="topbar-right">
          <span id="save-badge" class="save-badge">就绪</span>
          <button id="btn-lock" class="icon-btn" title="锁定 / 解锁当前文档（防误改 Ctrl+L）">🔓</button>
          <button id="btn-outline" class="icon-btn" title="大纲与反向链接">📑</button>
          <button id="btn-pin" class="icon-btn" title="置顶/取消置顶">★</button>
          <button id="btn-attach" class="icon-btn" title="上传附件或图片">📎</button>
          <input id="note-file-input" type="file" multiple hidden>
          <button id="btn-revisions" class="icon-btn desktop-only" title="历史版本快照">🕘</button>
          <button id="btn-copy-doc" class="icon-btn desktop-only" title="复制整篇 Markdown">📋</button>
          <button id="btn-download-doc" class="icon-btn desktop-only" title="导出当前文档">⬇</button>
          <button id="btn-trash-doc" class="icon-btn" title="移入回收站 / 删除" style="color:var(--danger)">🗑</button>
        </div>
      </div>

      <div id="lock-banner" class="lock-banner hidden">
        <span>🔒 文档已锁定（只读防误改模式 · 仍支持复制代码/HTML 与查看大纲）</span>
        <button id="btn-unlock-banner" class="btn-soft" style="height:24px;padding:0 9px;font-size:11.5px">🔓 解锁编辑</button>
      </div>

      <div class="editor-body-wrap">
        <!-- WYSIWYG Block Canvas -->
        <div id="canvas-scroll" class="canvas-scroll">
          <div class="paper">
            <input id="doc-title" class="paper-title" placeholder="无标题文档">
            <div class="paper-meta">
              <select id="doc-notebook" aria-label="所属笔记本"></select>
              <input id="doc-tags" placeholder="添加标签（逗号分隔）" style="flex:1;min-width:120px">
              <span id="doc-updated" style="white-space:nowrap"></span>
            </div>

            <div id="blocks-root" class="blocks-root"></div>

            <div id="add-block-bar" class="add-block-bar">
              <span style="font-size:11.5px;color:var(--muted);margin-right:2px">快捷添加：</span>
              <button class="add-blk-chip primary" data-quick-add="html">🧩 HTML 块</button>
              <button class="add-blk-chip" data-quick-add="code">💻 代码块</button>
              <button class="add-blk-chip" data-quick-add="paragraph">¶ 文本</button>
              <button class="add-blk-chip" data-quick-add="h2">H 标题</button>
              <button class="add-blk-chip" data-quick-add="todo">☑ 待办</button>
              <button class="add-blk-chip" data-quick-add="callout">💡 提示块</button>
              <button class="add-blk-chip" data-quick-add="table">▦ 表格</button>
              <button class="add-blk-chip" id="quick-add-img">🖼 图片/附件</button>
            </div>
          </div>
        </div>

        <!-- Raw Markdown Source View (Optional toggle) -->
        <div id="raw-mode-wrap" class="raw-mode-wrap hidden">
          <div class="raw-mode-bar">
            <span>Markdown 原文模式（直接编辑源文本，切回「块模式」自动按块渲染）</span>
            <button id="btn-raw-back" class="btn-primary" style="height:26px;padding:0 10px;font-size:12px">返回所见即所得块视图</button>
          </div>
          <textarea id="raw-ta" class="raw-ta" spellcheck="false"></textarea>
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
        <span id="stat-counts">0 块 · 0 字</span>
        <span>输入 / 呼出块菜单 · [[ 双链 · 悬停 HTML 块右上角 ✎ 独立编辑</span>
      </div>
    </div>

    <!-- File Vault -->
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

  <!-- Mobile Bottom 4-Tab Bar -->
  <nav id="mobile-tabbar" class="mobile-tabbar" aria-label="移动端主导航">
    <button class="mtab" data-mtab="nav"><span class="mi">🗂</span><span>目录</span></button>
    <button class="mtab active" data-mtab="list"><span class="mi">📄</span><span>列表</span></button>
    <button class="mtab" data-mtab="editor"><span class="mi">✍️</span><span>写作</span></button>
    <button class="mtab" data-mtab="files"><span class="mi">📦</span><span>文件</span></button>
  </nav>
</div>

<!-- Single-Block Dedicated Editor Modal (SiYuan HTML / Code / Table Block Editor - Matches Screenshot #2!) -->
<div id="be-mask" class="be-mask hidden">
  <div class="be-box">
    <div class="be-head">
      <div class="be-head-left">
        <span id="be-title" class="be-title">HTML 块编辑</span>
        <select id="be-lang" class="blk-code-lang hidden" style="height:28px">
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
        <div id="be-view-seg" class="seg-group">
          <button class="seg-btn active" data-beview="code">源码</button>
          <button class="seg-btn desktop-only" data-beview="split">分屏预览</button>
          <button class="seg-btn" data-beview="preview">预览</button>
        </div>
      </div>
      <div class="be-head-right">
        <button id="be-beautify" class="be-tool" title="一键美化缩进排版 (Shift+Alt+F)">✨ 美化</button>
        <button id="be-minify" class="be-tool" title="压缩为单行代码">🗜 压缩</button>
        <button id="be-find-btn" class="be-tool" title="查找替换 (Ctrl+F)">🔍 查找</button>
        <button id="be-wrap-btn" class="be-tool active" title="自动折行">↩ 换行</button>
        <button id="be-copy-btn" class="be-tool" title="复制本块代码">📋 复制</button>
        <button id="be-cancel-btn" class="btn-soft" style="height:29px;padding:0 10px;font-size:12px">取消</button>
        <button id="be-save-btn" class="btn-primary" style="height:29px;padding:0 12px;font-size:12px">✓ 保存完成</button>
      </div>
    </div>
    <div id="be-minify-tip" class="be-minify-tip hidden">
      <span>检测到当前块是单行压缩代码，推荐先一键美化成多行缩进后再修改</span>
      <button id="be-tip-beautify" class="btn-primary" style="height:25px;padding:0 10px;font-size:11.5px">✨ 一键美化</button>
    </div>
    <div id="be-findbar" class="be-findbar hidden">
      <input id="be-find-in" placeholder="查找内容 (Enter)">
      <span id="be-find-cnt" style="min-width:48px;text-align:center;color:var(--muted)">0 / 0</span>
      <button id="be-find-prev" class="be-tool" style="height:26px">↑</button>
      <button id="be-find-next" class="be-tool" style="height:26px">↓</button>
      <input id="be-rep-in" placeholder="替换为…">
      <button id="be-rep-one" class="be-tool" style="height:26px">替换</button>
      <button id="be-rep-all" class="btn-primary" style="height:26px;padding:0 9px;font-size:11.5px">全部替换</button>
      <button id="be-find-close" class="icon-btn" style="width:24px;height:24px">✕</button>
    </div>
    <div id="be-body" class="be-body mode-code">
      <div class="be-edit-col">
        <textarea id="be-ta" class="be-ta" spellcheck="false" placeholder="在此输入或粘贴本块 HTML / 代码…"></textarea>
      </div>
      <div class="be-prev-col">
        <div class="be-prev-bar">
          <span>单块实时预览（隔离沙盒）</span>
          <div style="display:flex;align-items:center;gap:6px">
            <button id="be-vp-desk" class="be-tool active" style="height:23px;padding:0 7px;font-size:11px">桌面</button>
            <button id="be-vp-mob" class="be-tool" style="height:23px;padding:0 7px;font-size:11px">手机</button>
            <label style="display:inline-flex;align-items:center;gap:3px;cursor:pointer;white-space:nowrap"><input id="be-allow-js" type="checkbox">脚本</label>
          </div>
        </div>
        <div class="be-prev-stage">
          <iframe id="be-prev-frame" class="be-prev-frame" sandbox="allow-scripts" referrerpolicy="no-referrer" title="单块实时预览"></iframe>
        </div>
      </div>
    </div>
    <div class="be-foot">
      <span id="be-stat">0 字 · 1 行</span>
      <span>Tab 缩进 · Shift+Alt+F 美化 · Ctrl+F 查找替换 · Ctrl+Enter 保存关闭</span>
    </div>
  </div>
</div>

<!-- Slash Command / WikiLink / Block Context Popover -->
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
let uidSeq=1;
const nextUid=()=>'b'+(uidSeq++);

let state={
  access:null,notebooks:[],notes:[],files:[],tags:[],
  view:'all',activeNotebook:null,activeTag:'',
  currentId:null,currentNote:null,currentFiles:[],backlinks:[],
  blocks:[],editingBlockId:null,rawMode:false,focusMode:false,locked:false,
  openTabs:[],batchMode:false,selectedNotes:new Set(),selectedFiles:new Set(),
  collapsedIds:new Set(),saveTimer:null,dirty:false,
  // Float menu (slash / wikilink / block-actions)
  floatMode:'',floatBlockId:null,floatTriggerPos:-1,floatItems:[],floatIdx:0,
  // Single-block dedicated modal editor
  beBlockId:null,beType:'',beView:'code',beWrap:true,beVp:'desktop',beFindMatches:[],beFindCur:-1,bePrevTimer:null,
  // Command palette
  cmdItems:[],cmdIdx:0
};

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
    $('#editor-view').classList.add('hidden');$('#empty-stage').classList.add('hidden');
    $('#vault-view').classList.remove('hidden');renderVault();
  }else if(pane==='editor'){
    $('#vault-view').classList.add('hidden');
    if(state.currentNote)$('#editor-view').classList.remove('hidden');
    else $('#empty-stage').classList.remove('hidden');
  }
}

function openModal(title,bodyHtml,buttons=[]){
  $('#modal-title').textContent=title;$('#modal-body').innerHTML=bodyHtml;
  const foot=$('#modal-foot');foot.innerHTML='';
  buttons.forEach(b=>{const btn=document.createElement('button');btn.className=b.cls||'btn-soft';btn.textContent=b.label;btn.onclick=()=>b.onClick?.();foot.appendChild(btn)});
  $('#modal-mask').classList.remove('hidden');
}
function closeModal(){$('#modal-mask').classList.add('hidden')}
$('#modal-close').onclick=closeModal;
$('#modal-mask').onclick=e=>{if(e.target===$('#modal-mask'))closeModal()};
function confirmDialog(title,msg,dangerLabel='确认'){
  return new Promise(resolve=>openModal(title,`<p style="margin:0;color:var(--ink-2)">${esc(msg)}</p>`,[
    {label:'取消',cls:'btn-soft',onClick:()=>{closeModal();resolve(false)}},
    {label:dangerLabel,cls:'btn-danger-soft',onClick:()=>{closeModal();resolve(true)}}
  ]));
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

// =========================================================================
// Code & HTML/CSS/JS/JSON/SQL Beautifier, Minifier & Single-Pass Highlighter
// =========================================================================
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
    if(url)return url;if(str)return `<span class="tok-str">${str}</span>`;
    if(com)return `<span class="tok-com">${com}</span>`;if(kw)return `<span class="tok-kw">${kw}</span>`;
    if(num)return `<span class="tok-num">${num}</span>`;return m;
  });
}

function formatCss(src,basePad=''){
  let s=String(src||'').replace(/\r\n/g,'\n').trim();if(!s)return '';
  let out='',ind=0,inStr='',inCom=false;const pad=n=>basePad+'  '.repeat(Math.max(0,n));
  for(let i=0;i<s.length;i++){
    const ch=s[i],nx=s[i+1]||'';
    if(inCom){out+=ch;if(ch==='*'&&nx==='/'){out+='/\n'+pad(ind);i++;inCom=false}continue}
    if(inStr){out+=ch;if(ch==='\\'&&nx){out+=nx;i++}else if(ch===inStr)inStr='';continue}
    if(ch==='/'&&nx==='*'){inCom=true;out+='/*';i++;continue}
    if(ch==='"'||ch==="'"){inStr=ch;out+=ch;continue}
    if(ch==='{'){out=out.replace(/[ \t]+$/,'')+' {\n';ind++;out+=pad(ind)}
    else if(ch==='}'){ind=Math.max(0,ind-1);out=out.replace(/[ \t\n]+$/,'')+'\n'+pad(ind)+'}\n'+pad(ind)}
    else if(ch===';'){out=out.replace(/[ \t]+$/,'')+';\n'+pad(ind)}
    else if(ch==='\n'){if(!out.endsWith('\n')&&!out.endsWith(pad(ind)))out+=' '}
    else if(ch===' '||ch==='\t'){if(!out.endsWith(' ')&&!out.endsWith('\n')&&!out.endsWith(pad(ind)))out+=' '}
    else out+=ch;
  }
  return out.replace(/[ \t]+\n/g,'\n').replace(/\n{3,}/g,'\n\n').trim();
}
function formatJs(src,basePad=''){
  let s=String(src||'').replace(/\r\n/g,'\n').trim();if(!s)return '';
  let out='',ind=0,inStr='',inLineCom=false,inBlkCom=false,paren=0;const pad=n=>basePad+'  '.repeat(Math.max(0,n));
  for(let i=0;i<s.length;i++){
    const ch=s[i],nx=s[i+1]||'';
    if(inLineCom){out+=ch;if(ch==='\n'){inLineCom=false;out+=pad(ind)}continue}
    if(inBlkCom){out+=ch;if(ch==='*'&&nx==='/'){out+='/';i++;inBlkCom=false}continue}
    if(inStr){out+=ch;if(ch==='\\'&&nx){out+=nx;i++}else if(ch===inStr)inStr='';continue}
    if(ch==='/'&&nx==='/'){inLineCom=true;out+='//';i++;continue}
    if(ch==='/'&&nx==='*'){inBlkCom=true;out+='/*';i++;continue}
    if(ch==='"'||ch==="'"||ch==='`'){inStr=ch;out+=ch;continue}
    if(ch==='(')paren++;else if(ch===')')paren=Math.max(0,paren-1);
    if(ch==='{'&&!paren){out=out.replace(/[ \t]+$/,'')+' {\n';ind++;out+=pad(ind)}
    else if(ch==='}'&&!paren){ind=Math.max(0,ind-1);out=out.replace(/[ \t\n]+$/,'')+'\n'+pad(ind)+'}';if(nx&&nx!==';'&&nx!==','&&nx!==')')out+='\n'+pad(ind)}
    else if(ch===';'&&!paren){out+=';\n'+pad(ind)}
    else if(ch==='\n'){if(!out.endsWith('\n'))out+='\n'+pad(ind)}
    else out+=ch;
  }
  return out.replace(/[ \t]+\n/g,'\n').replace(/\n{3,}/g,'\n\n').trim();
}
function formatHtml(src){
  let s=String(src||'').replace(/\r\n/g,'\n').trim();if(!s)return '';
  const VOID=new Set(['area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr']);
  const rawBlocks=[];
  s=s.replace(/<(style|script)(\b[^>]*)>([\s\S]*?)<\/\1>/gi,(m,tag,attrs,body)=>{
    const idx=rawBlocks.length;rawBlocks.push({tag:tag.toLowerCase(),attrs:attrs||'',body:body||''});
    return `<!--@@RAWBLK_${idx}@@-->`;
  });
  const tokens=s.match(/<!--[\s\S]*?-->|<!DOCTYPE[^>]*>|<\/?[a-zA-Z][^>]*>|[^<]+/g)||[];
  const out=[];let ind=0;const pad=n=>'  '.repeat(Math.max(0,n));
  for(let i=0;i<tokens.length;i++){
    const tr=tokens[i].trim();if(!tr)continue;
    const rawM=tr.match(/^<!--@@RAWBLK_(\d+)@@-->$/);
    if(rawM){
      const blk=rawBlocks[Number(rawM[1])],inner=blk.body.trim();
      if(!inner)out.push(`${pad(ind)}<${blk.tag}${blk.attrs}></${blk.tag}>`);
      else{const f=blk.tag==='style'?formatCss(inner,pad(ind+1)):formatJs(inner,pad(ind+1));out.push(`${pad(ind)}<${blk.tag}${blk.attrs}>\n${pad(ind+1)}${f}\n${pad(ind)}</${blk.tag}>`)}
      continue;
    }
    if(/^<!DOCTYPE/i.test(tr)||/^<!--/.test(tr)){out.push(pad(ind)+tr);continue}
    if(/^<\/([a-zA-Z0-9:-]+)\s*>$/.test(tr)){ind=Math.max(0,ind-1);out.push(pad(ind)+tr);continue}
    const om=tr.match(/^<([a-zA-Z0-9:-]+)(?:\s[^>]*)?(\/?)>$/);
    if(om){
      const tag=om[1].toLowerCase();
      if(om[2]||VOID.has(tag)){out.push(pad(ind)+tr);continue}
      const t1=(tokens[i+1]||'').trim(),t2=(tokens[i+2]||'').trim();
      if(t1&&!t1.startsWith('<')&&t2.toLowerCase()===`</${tag}>`&&t1.length<=90&&!t1.includes('\n')){out.push(pad(ind)+tr+t1+t2);i+=2;continue}
      if(t1.toLowerCase()===`</${tag}>`){out.push(pad(ind)+tr+t1);i+=1;continue}
      out.push(pad(ind)+tr);ind++;continue;
    }
    out.push(pad(ind)+tr.replace(/\s+/g,' '));
  }
  return out.join('\n').replace(/\n{3,}/g,'\n\n');
}
function formatCodeContent(src,type,lang){
  const t=String(src||'').trim();if(!t)return src;
  if(type==='html'||lang==='html'||lang==='xml')return formatHtml(src);
  if(lang==='json'||t.startsWith('{')||t.startsWith('[')){try{return JSON.stringify(JSON.parse(src),null,2)}catch(_){}}
  if(lang==='css')return formatCss(src);
  if(lang==='sql')return t.replace(/\s+/g,' ').replace(/\b(SELECT|FROM|WHERE|INNER JOIN|LEFT JOIN|JOIN|GROUP BY|ORDER BY|HAVING|LIMIT|UNION|INSERT INTO|VALUES|UPDATE|SET|DELETE FROM)\b/gi,'\n$1').replace(/^\n/,'');
  return formatJs(src);
}
function minifyCodeContent(src,type,lang){
  const s=String(src||'').trim();if(!s)return s;
  if(lang==='json'){try{return JSON.stringify(JSON.parse(s))}catch(_){}}
  if(type==='html'||lang==='html')return s.replace(/<!--[\s\S]*?-->/g,'').replace(/>\s+</g,'><').replace(/\s{2,}/g,' ').trim();
  if(lang==='css')return s.replace(/\/\*[\s\S]*?\*\//g,'').replace(/\s*([{}:;,])\s*/g,'$1').replace(/\s{2,}/g,' ').trim();
  return s.split('\n').map(l=>l.trim()).filter(Boolean).join(' ');
}

// =========================================================================
// Safe Bounded Auto-Height HTML Block Sandbox Renderer (Zero 100vh Loop!)
// =========================================================================
const HTML_MAX_COLLAPSED_H=640;
function buildHtmlSrcdoc(rawHtml,blockId,allowJs=false,isInlineBlock=true){
  let body=String(rawHtml||'');
  if(!allowJs){
    body=body.replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi,'').replace(/\son[a-z]+\s*=\s*(?:"[^"]*"|'[^']*'|[^\s>]+)/gi,'');
  }
  if(isInlineBlock){
    // Neutralize 100vh / 100dvh / 100svh full-viewport heights inside inline blocks to prevent ResizeObserver feedback loop!
    body=body.replace(/(min-height|height)\s*:\s*100[ds]?vh\b/gi,'$1: auto');
  }
  const hasDoc=/<!doctype|<html\b/i.test(body);
  const inlineGuardCss=isInlineBlock
    ?'<style id="__mc_guard">html,body{height:auto!important;min-height:0!important;max-height:none!important;margin:0!important;box-sizing:border-box!important;overflow-x:hidden!important}body{padding:16px 14px!important}</style>'
    :'<style id="__mc_guard">html,body{margin:0;box-sizing:border-box;overflow-x:hidden}</style>';
  // Accurate child-bounds measurement with finite convergence cap (never loops infinitely!)
  const autoHeightScript=isInlineBlock
    ?`<script>(function(){var id=${JSON.stringify(blockId)},last=0,runs=0;function measure(){try{var b=document.body;if(!b)return 0;var maxB=0,els=b.children;for(var i=0;i<els.length;i++){var el=els[i],t=el.tagName;if(t==='SCRIPT'||t==='STYLE'||t==='LINK')continue;var r=el.getBoundingClientRect();if(r.height>0){var bt=r.bottom+(parseFloat(getComputedStyle(el).marginBottom)||0);if(bt>maxB)maxB=bt;}}var padB=parseFloat(getComputedStyle(b).paddingBottom)||16;var h=maxB>0?Math.ceil(maxB+padB):Math.ceil(b.getBoundingClientRect().height);return Math.max(68,Math.min(2400,h));}catch(e){return 0;}}function post(){if(runs>=6)return;var h=measure();if(h>0&&Math.abs(h-last)>=6){last=h;runs++;parent.postMessage({type:'mc-html-h',id:id,h:h},'*');}}window.addEventListener('load',post);setTimeout(post,40);setTimeout(post,220);setTimeout(post,700);})();<\/script>`
    :'';
  if(hasDoc){
    let out=body;
    if(/<\/head>/i.test(out))out=out.replace(/<\/head>/i,inlineGuardCss+'</head>');
    else out=inlineGuardCss+out;
    if(autoHeightScript){
      if(/<\/body>/i.test(out))out=out.replace(/<\/body>/i,autoHeightScript+'</body>');
      else out+=autoHeightScript;
    }
    return out;
  }
  return `<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>html,body{margin:0;padding:0;background:transparent;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif}</style>${inlineGuardCss}</head><body>${body}${autoHeightScript}</body></html>`;
}

window.addEventListener('message',e=>{
  const d=e.data;
  if(!d||d.type!=='mc-html-h'||!d.id)return;
  const bid=String(d.id);
  const f=document.querySelector(`iframe.html-blk-frame[data-bid="${CSS.escape(bid)}"]`);
  if(!f)return;
  const b=state.blocks.find(x=>x.id===bid);
  const naturalH=Math.max(72,Math.min(2400,Number(d.h)+4));
  f.dataset.fullH=String(naturalH);
  const expanded=!!(b&&b.expanded);
  const appliedH=expanded?naturalH:Math.min(HTML_MAX_COLLAPSED_H,naturalH);
  f.style.height=appliedH+'px';
  const expBtn=document.querySelector(`[data-html-expand="${CSS.escape(bid)}"]`);
  if(expBtn){
    const needToggle=naturalH>HTML_MAX_COLLAPSED_H+20;
    expBtn.classList.toggle('hidden',!needToggle);
    expBtn.textContent=expanded?'⇕ 收起':'⇕ 展开';
  }
});

// =========================================================================
// Block Parser & Serializer (100% Compatible with All Existing Notes!)
// =========================================================================
function splitLegacyMultiHtml(src){
  // If user pasted multiple separate HTML cards separated by blank lines or </html> boundaries
  const s=String(src||'').replace(/\r\n/g,'\n').trim();
  if(!s)return [''];
  // Case A: multiple full documents or </html> followed by another block
  const byHtmlEnd=s.split(/(?<=<\/html>)\s*\n+\s*(?=<)/i).map(x=>x.trim()).filter(Boolean);
  if(byHtmlEnd.length>1)return byHtmlEnd;
  // Case B: blank-line separated top-level HTML cards (like Screenshot #5!)
  const chunks=s.split(/\n\s*\n+/).map(x=>x.trim()).filter(Boolean);
  if(chunks.length>1&&chunks.every(c=>c.startsWith('<')&&c.endsWith('>'))){
    return chunks;
  }
  return [s];
}

function parseDocToBlocks(content,docType,lang){
  const raw=String(content||'').replace(/\r\n/g,'\n');
  const trimmed=raw.trim();
  // Backward compatibility: legacy doc_type === 'html' without markdown fences
  if(docType==='html'&&trimmed&&!trimmed.includes('```siyuan-html')&&!trimmed.includes('```html-preview')){
    const parts=splitLegacyMultiHtml(raw);
    const blks=parts.map(p=>({id:nextUid(),type:'html',text:p,allowJs:false}));
    blks.push({id:nextUid(),type:'paragraph',text:''});
    return blks;
  }
  // Backward compatibility: legacy doc_type === 'code' without markdown fences
  if(docType==='code'&&trimmed&&!trimmed.startsWith('```')){
    return [
      {id:nextUid(),type:'code',language:lang||'javascript',text:raw},
      {id:nextUid(),type:'paragraph',text:''}
    ];
  }
  const lines=raw.split('\n');
  const blocks=[];
  let i=0;
  while(i<lines.length){
    const l=lines[i];
    if(!l.trim()){i++;continue}
    // Fenced code or siyuan-html block
    const fm=l.match(/^```([a-zA-Z0-9_-]*)\s*$/);
    if(fm){
      const fenceLang=(fm[1]||'').toLowerCase();
      const buf=[];i++;
      while(i<lines.length&&!/^```\s*$/.test(lines[i])){buf.push(lines[i]);i++}
      if(i<lines.length)i++;
      if(fenceLang==='siyuan-html'||fenceLang==='html-preview'){
        blocks.push({id:nextUid(),type:'html',text:buf.join('\n'),allowJs:false});
      }else{
        blocks.push({id:nextUid(),type:'code',language:fenceLang||'plaintext',text:buf.join('\n')});
      }
      continue;
    }
    if(/^---+$/.test(l.trim())){blocks.push({id:nextUid(),type:'divider',text:''});i++;continue}
    const hm=l.match(/^(#{1,4})\s+(.*)$/);
    if(hm){blocks.push({id:nextUid(),type:'h'+hm[1].length,text:hm[2]});i++;continue}
    const tm=l.match(/^\s*[-*]\s+\[([ xX])\]\s*(.*)$/);
    if(tm){blocks.push({id:nextUid(),type:'todo',checked:tm[1].toLowerCase()==='x',text:tm[2]});i++;continue}
    const cm=l.match(/^>\s*\[!(NOTE|TIP|WARNING|IMPORTANT)\]\s*(.*)$/i);
    if(cm){
      const kind=cm[1].toLowerCase();
      const buf=[];if(cm[2])buf.push(cm[2]);
      i++;
      while(i<lines.length&&/^>\s?/.test(lines[i])){buf.push(lines[i].replace(/^>\s?/,''));i++}
      blocks.push({id:nextUid(),type:'callout',kind,text:buf.join('\n')});
      continue;
    }
    if(/^>\s?/.test(l)){
      const buf=[l.replace(/^>\s?/,'')];i++;
      while(i<lines.length&&/^>\s?/.test(lines[i])){buf.push(lines[i].replace(/^>\s?/,''));i++}
      blocks.push({id:nextUid(),type:'quote',text:buf.join('\n')});
      continue;
    }
    const im=l.trim().match(/^!\[([^\]]*)\]\((\/notes\/api\/files\/\d+\/raw|https?:\/\/[^)\s]+)\)$/);
    if(im){blocks.push({id:nextUid(),type:'image',alt:im[1],url:im[2],text:im[1]});i++;continue}
    if(/^\|.*\|$/.test(l.trim())&&i+1<lines.length&&/^\|[\s:-]+\|$/.test((lines[i+1]||'').trim())){
      const tLines=[l.trim(),lines[i+1].trim()];i+=2;
      while(i<lines.length&&/^\|.*\|$/.test(lines[i].trim())){tLines.push(lines[i].trim());i++}
      blocks.push({id:nextUid(),type:'table',text:tLines.join('\n')});
      continue;
    }
    // Regular paragraph (group contiguous plain lines until blank or special block)
    const pLines=[l];i++;
    while(i<lines.length&&lines[i].trim()&&!/^(```|#{1,4}\s|---+|\s*[-*]\s+\[[ xX]\]|>\s?|\|.*\||!\[[^\]]*\]\()/.test(lines[i])){
      pLines.push(lines[i]);i++;
    }
    blocks.push({id:nextUid(),type:'paragraph',text:pLines.join('\n')});
  }
  if(!blocks.length)blocks.push({id:nextUid(),type:'paragraph',text:''});
  return blocks;
}

function serializeBlocksToMd(blocks){
  const chunks=[];
  blocks.forEach(b=>{
    if(b.type==='html'){
      chunks.push('```siyuan-html\n'+(b.text||'')+'\n```');
    }else if(b.type==='code'){
      chunks.push('```'+(b.language||'plaintext')+'\n'+(b.text||'')+'\n```');
    }else if(/^h[1-4]$/.test(b.type)){
      const n=Number(b.type[1]);
      chunks.push('#'.repeat(n)+' '+(b.text||''));
    }else if(b.type==='todo'){
      chunks.push(`- [${b.checked?'x':' '}] `+(b.text||''));
    }else if(b.type==='callout'){
      const body=(b.text||'').split('\n').map(x=>'> '+x).join('\n');
      chunks.push(`> [!${(b.kind||'tip').toUpperCase()}]\n${body}`);
    }else if(b.type==='quote'){
      chunks.push((b.text||'').split('\n').map(x=>'> '+x).join('\n'));
    }else if(b.type==='divider'){
      chunks.push('---');
    }else if(b.type==='image'){
      chunks.push(`![${b.alt||''}](${b.url||''})`);
    }else if(b.type==='table'){
      chunks.push(b.text||'');
    }else{
      if((b.text||'').trim())chunks.push(b.text);
    }
  });
  return chunks.join('\n\n');
}

function inferDocType(blocks,currentDocType){
  const nonEmpty=blocks.filter(b=>b.type!=='paragraph'||(b.text||'').trim());
  if(!nonEmpty.length)return currentDocType||'markdown';
  if(nonEmpty.some(b=>b.type==='html'))return 'html';
  if(nonEmpty.every(b=>b.type==='code'))return 'code';
  return 'markdown';
}

function renderInlineMd(text){
  let s=esc(text||'');
  s=s.replace(/!\[([^\]]*)\]\((\/notes\/api\/files\/\d+\/raw|https?:\/\/[^)\s]+)\)/g,'<img src="$2" alt="$1" style="max-width:100%;border-radius:8px;vertical-align:middle">');
  s=s.replace(/\[([^\]]+)\]\((https?:\/\/[^)\s]+|\/notes\/api\/files\/\d+\/raw(?:\?download=1)?)\)/g,'<a href="$2" target="_blank" rel="noreferrer noopener">$1</a>');
  s=s.replace(/\[\[([^\[\]]+?)\]\]/g,'<span class="wikilink" data-wikilink="$1">↗ $1</span>');
  s=s.replace(/`([^`]+)`/g,'<code class="md-inline-code">$1</code>');
  s=s.replace(/\*\*([^*]+)\*\*/g,'<strong>$1</strong>');
  s=s.replace(/\*([^*]+)\*/g,'<em>$1</em>');
  s=s.replace(/~~([^~]+)~~/g,'<del>$1</del>');
  return s;
}

function renderTableHtml(mdTable){
  const lines=String(mdTable||'').split('\n').filter(l=>/^\|.*\|$/.test(l.trim()));
  if(lines.length<2)return `<pre style="padding:10px;margin:0">${esc(mdTable)}</pre>`;
  const parseRow=l=>l.trim().slice(1,-1).split('|').map(c=>c.trim());
  const head=parseRow(lines[0]);
  const body=lines.slice(2).map(parseRow);
  return `<table><thead><tr>${head.map(c=>`<th>${renderInlineMd(c)}</th>`).join('')}</tr></thead><tbody>${body.map(r=>`<tr>${r.map(c=>`<td>${renderInlineMd(c)}</td>`).join('')}</tr>`).join('')}</tbody></table>`;
}

// =========================================================================
// Render Block Canvas
// =========================================================================
function autoSizeTa(ta){
  if(!ta)return;
  ta.style.height='auto';
  ta.style.height=Math.max(28,ta.scrollHeight)+'px';
}

function renderBlocks(focusBid=null,caretAtEnd=false){
  const root=$('#blocks-root');
  if(!state.blocks.length)state.blocks.push({id:nextUid(),type:'paragraph',text:''});
  root.innerHTML='';

  state.blocks.forEach((b,idx)=>{
    const wrap=document.createElement('div');
    wrap.className='blk blk-'+b.type;
    wrap.dataset.bid=b.id;

    // Desktop left gutter (+ insert below / ⋮ block menu)
    const gutter=document.createElement('div');
    gutter.className='blk-gutter';
    gutter.innerHTML=`<button class="gutter-btn" data-blk-add="${b.id}" title="在下方插入块">＋</button><button class="gutter-btn" data-blk-menu="${b.id}" title="块操作（移动/复制/删除）">⋮⋮</button>`;
    wrap.appendChild(gutter);

    if(b.type==='html'){
      const fbar=document.createElement('div');
      fbar.className='blk-float-bar';
      fbar.innerHTML=`<button class="bfb-btn" data-be-open="${b.id}" title="编辑此 HTML 块">✎ 编辑</button><button class="bfb-btn hidden" data-html-expand="${b.id}" title="展开或收起完整高度">${b.expanded?'⇕ 收起':'⇕ 展开'}</button><span class="bfb-sep"></span><button class="bfb-btn" data-blk-copy="${b.id}" title="复制此 HTML 源码">📋</button><button class="bfb-btn" data-blk-menu="${b.id}" title="更多操作（上移/下移/删除）">⋮</button>`;
      wrap.appendChild(fbar);
      if((b.text||'').trim()){
        const iframe=document.createElement('iframe');
        iframe.className='html-blk-frame';
        iframe.dataset.bid=b.id;
        iframe.setAttribute('sandbox','allow-scripts');
        iframe.setAttribute('referrerpolicy','no-referrer');
        iframe.title='独立 HTML 块预览';
        iframe.srcdoc=buildHtmlSrcdoc(b.text,b.id,!!b.allowJs,true);
        wrap.appendChild(iframe);
      }else{
        const empty=document.createElement('div');
        empty.className='html-blk-empty';
        empty.dataset.beOpen=b.id;
        empty.innerHTML='🧩 空白 HTML 块 — 点击此处或右上角 <b>✎ 编辑</b> 粘贴你的 HTML 代码';
        wrap.appendChild(empty);
      }
    }else if(b.type==='code'){
      const langs=['javascript','typescript','python','html','css','bash','sql','json','yaml','nginx','go','rust','php','c','dockerfile','diff','plaintext'];
      const curLang=langs.includes(b.language)?b.language:'plaintext';
      const lineCnt=(b.text||'').split('\n').length;
      const isEditingCode=!state.locked&&state.editingBlockId===b.id;
      const isWrap=b.wrap!==false;
      const head=document.createElement('div');
      head.className='blk-code-head';
      head.innerHTML=`<div class="blk-code-left">
          <button class="blk-code-btn" data-code-fold="${b.id}" title="${b.folded?'展开代码块':'折叠代码块'}">${b.folded?'▸ 展开':'▾'}</button>
          <select class="blk-code-lang" data-code-lang="${b.id}">${langs.map(lg=>`<option value="${lg}" ${lg===curLang?'selected':''}>${lg}</option>`).join('')}</select>
          <span class="blk-code-meta">${lineCnt} 行${b.folded?' · 已折叠':''}</span>
        </div>
        <div class="blk-code-acts">
          <button class="blk-code-btn ${isWrap?'active':''}" data-code-wrap="${b.id}" title="切换自动换行与行号模式">↩ 换行</button>
          <button class="blk-code-btn" data-code-fmt="${b.id}" title="一键美化本段代码">✨ 美化</button>
          <button class="blk-code-btn" data-blk-copy="${b.id}" title="复制本段代码">📋 复制</button>
          <button class="blk-code-btn" data-be-open="${b.id}" title="放大到弹窗编辑（含查找替换）">⤢ 弹窗</button>
          <button class="blk-code-btn" data-blk-menu="${b.id}" title="更多块操作">⋮</button>
        </div>`;
      const body=document.createElement('div');
      body.className='blk-code-body'+(b.folded?' collapsed':'');
      if(isEditingCode){
        const ta=document.createElement('textarea');
        ta.className='blk-code-inline-ta'+(isWrap?' wrap-on':'');
        ta.dataset.bid=b.id;
        ta.value=b.text||'';
        ta.spellcheck=false;
        ta.placeholder='在此直接编写代码（Tab 缩进 · Ctrl+/ 注释 · Esc 完成预览）…';
        setTimeout(()=>{ta.style.height='auto';ta.style.height=Math.max(96,ta.scrollHeight+8)+'px'},0);
        ta.addEventListener('input',()=>{
          b.text=ta.value;
          ta.style.height='auto';ta.style.height=Math.max(96,ta.scrollHeight+8)+'px';
          const meta=head.querySelector('.blk-code-meta');
          if(meta)meta.textContent=`${(b.text||'').split('\n').length} 行`;
          scheduleSave();
        });
        ta.addEventListener('keydown',e=>{
          if(e.key==='Escape'){e.preventDefault();state.editingBlockId=null;renderBlocks();return}
          if(e.key==='Tab'){
            e.preventDefault();const s=ta.selectionStart,en=ta.selectionEnd;
            if(e.shiftKey&&s>=2&&ta.value.slice(s-2,s)==='  '){ta.value=ta.value.slice(0,s-2)+ta.value.slice(en);ta.selectionStart=ta.selectionEnd=s-2}
            else{ta.value=ta.value.slice(0,s)+'  '+ta.value.slice(en);ta.selectionStart=ta.selectionEnd=s+2}
            b.text=ta.value;scheduleSave();return;
          }
          if((e.ctrlKey||e.metaKey)&&e.key==='/'){
            e.preventDefault();const s=ta.selectionStart,ls=ta.value.lastIndexOf('\n',s-1)+1;
            const pfx=(curLang==='python'||curLang==='bash'||curLang==='yaml'||curLang==='nginx'||curLang==='dockerfile')?'# ':'// ';
            if(ta.value.slice(ls,ls+pfx.length)===pfx){ta.value=ta.value.slice(0,ls)+ta.value.slice(ls+pfx.length);ta.selectionStart=ta.selectionEnd=Math.max(ls,s-pfx.length)}
            else{ta.value=ta.value.slice(0,ls)+pfx+ta.value.slice(ls);ta.selectionStart=ta.selectionEnd=s+pfx.length}
            b.text=ta.value;scheduleSave();
          }
        });
        ta.addEventListener('blur',()=>{setTimeout(()=>{if(state.editingBlockId===b.id){state.editingBlockId=null;renderBlocks()}},120)});
        body.appendChild(ta);
      }else{
        if(!isWrap&&!isMobile()&&lineCnt<=1000){
          const lns=document.createElement('div');
          lns.className='blk-code-lns';
          let buf='';for(let k=1;k<=lineCnt;k++)buf+=k+'\n';
          lns.textContent=buf;
          body.appendChild(lns);
        }
        const pre=document.createElement('pre');
        pre.className='blk-code-pre'+(isWrap?' wrap-on':'');
        pre.dataset.codeInline=b.id;
        pre.title=state.locked?'文档已锁定（点击右上角复制）':'点击此处直接原地编辑代码';
        pre.innerHTML=`<code>${(b.text||'').trim()?highlightCode(b.text,curLang):'<span style="color:var(--muted)">// 点击此处直接编写代码…</span>'}</code>`;
        body.appendChild(pre);
      }
      wrap.append(head,body);
    }else if(b.type==='divider'){
      wrap.innerHTML+=`<div class="blk-divider" data-blk-menu="${b.id}" title="点击管理分割线"><hr></div>`;
    }else if(b.type==='image'){
      const box=document.createElement('div');
      box.className='blk-img-box blk-img-wrap';
      box.innerHTML=`<div class="blk-float-bar"><button class="bfb-btn" data-blk-menu="${b.id}">⋮ 操作</button></div><img src="${esc(b.url)}" alt="${esc(b.alt||'')}"><div class="blk-img-cap">${esc(b.alt||'')}</div>`;
      wrap.appendChild(box);
    }else if(b.type==='table'){
      const box=document.createElement('div');
      box.className='blk-table-box blk-table-wrap';
      box.innerHTML=`<div class="blk-float-bar"><button class="bfb-btn" data-be-open="${b.id}">✎ 编辑表格</button><span class="bfb-sep"></span><button class="bfb-btn" data-blk-menu="${b.id}">⋮</button></div>${renderTableHtml(b.text)}`;
      wrap.appendChild(box);
    }else if(b.type==='todo'){
      const row=document.createElement('div');
      row.className='blk-todo-row'+(b.checked?' done':'');
      const chk=document.createElement('input');
      chk.type='checkbox';chk.checked=!!b.checked;chk.disabled=!!state.locked;
      chk.onchange=()=>{if(state.locked)return;b.checked=chk.checked;row.classList.toggle('done',b.checked);scheduleSave()};
      const inner=document.createElement('div');inner.style.flex='1';inner.style.minWidth='0';
      inner.appendChild(buildEditableTextNode(b,'待办事项…',focusBid===b.id));
      row.append(chk,inner);
      wrap.appendChild(row);
    }else if(b.type==='callout'){
      const box=document.createElement('div');
      box.className='blk-callout-box '+(b.kind||'tip');
      const kinds=[['tip','💡 提示 (TIP)'],['note','📌 说明 (NOTE)'],['warning','⚠️ 注意 (WARNING)'],['important','⭐ 重要 (IMPORTANT)']];
      box.innerHTML=`<div class="callout-head"><select class="callout-kind-sel" data-callout-kind="${b.id}">${kinds.map(([k,lb])=>`<option value="${k}" ${(b.kind||'tip')===k?'selected':''}>${lb}</option>`).join('')}</select><button class="mini-act" data-blk-menu="${b.id}" title="更多">⋮</button></div>`;
      box.appendChild(buildEditableTextNode(b,'输入提示卡片内容…',focusBid===b.id));
      wrap.appendChild(box);
    }else if(b.type==='quote'){
      const box=document.createElement('div');
      box.className='blk-quote-box';
      box.appendChild(buildEditableTextNode(b,'输入引用内容…',focusBid===b.id));
      wrap.appendChild(box);
    }else{
      // heading (h1..h4) or paragraph
      const ph=b.type==='h1'?'一级标题':b.type==='h2'?'二级标题':b.type==='h3'?'三级标题':b.type==='h4'?'四级标题':(idx===state.blocks.length-1?'输入正文，输入 / 呼出块菜单（HTML块 / 代码块 / 标题 / 待办），直接粘贴 HTML 自动成块…':'');
      wrap.appendChild(buildEditableTextNode(b,ph,focusBid===b.id));
    }

    root.appendChild(wrap);
  });

  if(focusBid){
    const ta=root.querySelector(`textarea[data-bid="${CSS.escape(focusBid)}"]`);
    if(ta){
      if(ta.classList.contains('blk-ta'))autoSizeTa(ta);
      ta.focus();
      const pos=caretAtEnd?ta.value.length:0;
      ta.setSelectionRange(pos,pos);
    }
  }
  updateOutlineAndStats();
}

function buildEditableTextNode(b,placeholder,isEditing){
  if(isEditing||state.editingBlockId===b.id){
    const ta=document.createElement('textarea');
    ta.className='blk-ta';
    ta.dataset.bid=b.id;
    ta.rows=1;
    ta.placeholder=placeholder;
    ta.value=b.text||'';
    ta.spellcheck=false;
    setTimeout(()=>autoSizeTa(ta),0);
    ta.addEventListener('input',()=>{
      b.text=ta.value;
      autoSizeTa(ta);
      // Markdown shortcuts at start of paragraph: # , ## , ### , - [ ] , > , --- , ```
      if(b.type==='paragraph'){
        const mH=b.text.match(/^(#{1,4}) $/);
        if(mH){b.type='h'+mH[1].length;b.text='';state.editingBlockId=b.id;renderBlocks(b.id,false);scheduleSave();return}
        if(b.text==='- [ ] '||b.text==='[] '){b.type='todo';b.checked=false;b.text='';state.editingBlockId=b.id;renderBlocks(b.id,false);scheduleSave();return}
        if(b.text==='> '){b.type='quote';b.text='';state.editingBlockId=b.id;renderBlocks(b.id,false);scheduleSave();return}
        if(b.text==='---'){b.type='divider';b.text='';insertBlockAfter(b.id,{id:nextUid(),type:'paragraph',text:''},true);scheduleSave();return}
      }
      // Slash command '/' or WikiLink '[[' trigger
      const pos=ta.selectionStart,before=ta.value.slice(0,pos);
      const wm=before.match(/\[\[([^\[\]\n]{0,30})$/);
      const sm=before.match(/(?:^|\s)(\/[^\s/]{0,20})$/);
      if(wm)openFloatMenu('wikilink',b.id,pos-wm[0].length,wm[1],ta);
      else if(sm)openFloatMenu('slash',b.id,pos-sm[1].length,sm[1].slice(1),ta);
      else closeFloatMenu();
      updateOutlineAndStats();scheduleSave();
    });
    ta.addEventListener('keydown',e=>{
      if(state.floatMode){
        if(e.key==='ArrowDown'){e.preventDefault();state.floatIdx=(state.floatIdx+1)%state.floatItems.length;renderFloatItems();return}
        if(e.key==='ArrowUp'){e.preventDefault();state.floatIdx=(state.floatIdx-1+state.floatItems.length)%state.floatItems.length;renderFloatItems();return}
        if(e.key==='Enter'||e.key==='Tab'){e.preventDefault();applyFloatItem(state.floatIdx);return}
        if(e.key==='Escape'){e.preventDefault();closeFloatMenu();return}
      }
      if(e.key==='Enter'&&!e.shiftKey){
        e.preventDefault();
        const pos=ta.selectionStart;
        const left=ta.value.slice(0,pos),right=ta.value.slice(pos);
        if(b.type==='todo'&&!b.text.trim()){
          // Exit todo list on empty Enter
          b.type='paragraph';b.checked=false;renderBlocks(b.id,false);scheduleSave();return;
        }
        b.text=left;
        const nextType=(b.type==='todo')?'todo':'paragraph';
        const nb={id:nextUid(),type:nextType,text:right,checked:false};
        insertBlockAfter(b.id,nb,true);
        scheduleSave();return;
      }
      if(e.key==='Backspace'&&ta.selectionStart===0&&ta.selectionEnd===0){
        if(b.type!=='paragraph'&&!b.text){
          e.preventDefault();b.type='paragraph';renderBlocks(b.id,false);scheduleSave();return;
        }
        const idx=state.blocks.findIndex(x=>x.id===b.id);
        if(idx>0){
          const prev=state.blocks[idx-1];
          if(['paragraph','h1','h2','h3','h4','todo','quote','callout'].includes(prev.type)){
            e.preventDefault();
            const joinPos=(prev.text||'').length;
            prev.text=(prev.text||'')+(b.text||'');
            state.blocks.splice(idx,1);
            state.editingBlockId=prev.id;
            renderBlocks(prev.id,false);
            const pTa=$(`textarea.blk-ta[data-bid="${CSS.escape(prev.id)}"]`);
            if(pTa)pTa.setSelectionRange(joinPos,joinPos);
            scheduleSave();
          }else if(!b.text){
            e.preventDefault();state.blocks.splice(idx,1);renderBlocks();scheduleSave();
          }
        }
      }
    });
    ta.addEventListener('paste',e=>{
      // 1. Pasted screenshot image -> upload & insert image block
      const imgs=[...(e.clipboardData?.items||[])].filter(it=>it.kind==='file').map(it=>it.getAsFile()).filter(Boolean);
      if(imgs.length&&state.currentId){e.preventDefault();uploadFiles(imgs,state.currentId,true,b.id);return}
      // 2. Smart HTML Paste -> if pasting full HTML block(s) into empty paragraph, auto-convert into independent HTML block(s)!
      const pasted=e.clipboardData?.getData('text/plain')||'';
      const pt=pasted.trim();
      if(b.type==='paragraph'&&!b.text.trim()&&pt.length>=40&&/^(?:<!doctype|<html|<div|<table|<section|<article|<header|<style)/i.test(pt)&&/<\/[a-z]+>/i.test(pt)){
        e.preventDefault();
        const parts=splitLegacyMultiHtml(pt);
        const idx=state.blocks.findIndex(x=>x.id===b.id);
        const newBlks=parts.map(p=>({id:nextUid(),type:'html',text:p.split('\n').length<=3?formatHtml(p):p,allowJs:false}));
        newBlks.push({id:nextUid(),type:'paragraph',text:''});
        state.blocks.splice(idx,1,...newBlks);
        state.editingBlockId=null;
        renderBlocks();
        scheduleSave();
        toast(parts.length>1?`已自动拆分为 ${parts.length} 个独立 HTML 块（各块可点右上角 ✎ 单独编辑）`:'已自动识别为独立 HTML 块（点右上角 ✎ 可随时编辑）','ok');
      }
    });
    ta.addEventListener('blur',()=>{
      setTimeout(()=>{
        if(state.floatMode)return;
        if(state.editingBlockId===b.id){state.editingBlockId=null;renderBlocks()}
      },120);
    });
    return ta;
  }
  const div=document.createElement('div');
  const empty=!(b.text||'').trim();
  div.className='blk-render'+(empty?' is-empty':'');
  div.dataset.editBlk=b.id;
  div.innerHTML=empty?esc(placeholder):renderInlineMd(b.text);
  return div;
}

function insertBlockAfter(anchorBid,newBlk,focusNew=true){
  const idx=anchorBid?state.blocks.findIndex(x=>x.id===anchorBid):state.blocks.length-1;
  state.blocks.splice(idx+1,0,newBlk);
  if(focusNew&&['paragraph','h1','h2','h3','h4','todo','quote','callout'].includes(newBlk.type)){
    state.editingBlockId=newBlk.id;
    renderBlocks(newBlk.id,false);
  }else{
    state.editingBlockId=null;
    renderBlocks();
  }
}

function createAndInsertBlock(kind,afterBid=null,replaceEmptyBid=null){
  const targetBid=afterBid||state.editingBlockId||(state.blocks[state.blocks.length-1]?.id||null);
  let blk=null;
  if(kind==='html'){
    blk={id:nextUid(),type:'html',text:'',allowJs:false};
  }else if(kind==='code'){
    blk={id:nextUid(),type:'code',language:'javascript',text:''};
  }else if(kind==='table'){
    blk={id:nextUid(),type:'table',text:'| 列 1 | 列 2 | 列 3 |\n| --- | --- | --- |\n| 内容 1 | 内容 2 | 内容 3 |'};
  }else if(kind==='callout'){
    blk={id:nextUid(),type:'callout',kind:'tip',text:''};
  }else if(kind==='todo'){
    blk={id:nextUid(),type:'todo',checked:false,text:''};
  }else if(kind==='quote'){
    blk={id:nextUid(),type:'quote',text:''};
  }else if(kind==='divider'){
    blk={id:nextUid(),type:'divider',text:''};
  }else if(/^h[1-4]$/.test(kind)){
    blk={id:nextUid(),type:kind,text:''};
  }else{
    blk={id:nextUid(),type:'paragraph',text:''};
  }

  if(replaceEmptyBid){
    const rIdx=state.blocks.findIndex(x=>x.id===replaceEmptyBid);
    if(rIdx>=0&&!(state.blocks[rIdx].text||'').trim()){
      state.blocks.splice(rIdx,1,blk);
      if(kind==='html'||kind==='code'||kind==='divider'||kind==='table'){
        // Ensure a trailing paragraph exists below so user can keep typing
        if(rIdx===state.blocks.length-1)state.blocks.push({id:nextUid(),type:'paragraph',text:''});
      }
      if(['paragraph','h1','h2','h3','h4','todo','quote','callout'].includes(blk.type)){
        state.editingBlockId=blk.id;renderBlocks(blk.id,false);
      }else{
        state.editingBlockId=null;renderBlocks();
      }
      scheduleSave();
      if(kind==='html'||kind==='code'||kind==='table')openBlockEditor(blk.id);
      return;
    }
  }
  insertBlockAfter(targetBid,blk,true);
  if((kind==='html'||kind==='code'||kind==='divider'||kind==='table')&&state.blocks[state.blocks.length-1]?.id===blk.id){
    state.blocks.push({id:nextUid(),type:'paragraph',text:''});
    renderBlocks();
  }
  scheduleSave();
  if(kind==='html'||kind==='code'||kind==='table')openBlockEditor(blk.id);
}

// =========================================================================
// Single-Block Dedicated Modal Editor (HTML / Code / Table - Screenshot #2!)
// =========================================================================
function updateBeStat(){
  const v=$('#be-ta').value||'';
  const lines=v?v.split('\n').length:1;
  $('#be-stat').textContent=`${v.length.toLocaleString()} 字符 · ${lines} 行`;
  const isMinified=(state.beType==='html'||state.beType==='code')&&v.length>=220&&v.split('\n').filter(x=>x.trim()).length<=3;
  $('#be-minify-tip').classList.toggle('hidden',!isMinified);
}

function updateBePreview(){
  if(state.beType!=='html'||state.beView==='code')return;
  const f=$('#be-prev-frame');
  f.className='be-prev-frame'+(state.beVp==='mobile'?' vp-mobile':'');
  f.srcdoc=buildHtmlSrcdoc($('#be-ta').value,'be-prev',$('#be-allow-js').checked,false);
}

function setBeView(v){
  if(isMobile()&&v==='split')v='code';
  state.beView=v;
  $$('#be-view-seg .seg-btn').forEach(b=>b.classList.toggle('active',b.dataset.beview===v));
  $('#be-body').className='be-body'+(v==='code'?' mode-code':v==='preview'?' mode-preview':'');
  if(v!=='code')updateBePreview();
}

function openBlockEditor(bid){
  const b=state.blocks.find(x=>x.id===bid);
  if(!b)return;
  state.beBlockId=bid;state.beType=b.type;state.beFindMatches=[];state.beFindCur=-1;
  $('#be-findbar').classList.add('hidden');
  $('#be-ta').value=b.text||'';
  $('#be-ta').classList.toggle('nowrap',!state.beWrap);
  $('#be-wrap-btn').classList.toggle('active',state.beWrap);
  $('#be-allow-js').checked=!!b.allowJs;

  if(b.type==='html'){
    $('#be-title').textContent='🧩 HTML 块编辑';
    $('#be-lang').classList.add('hidden');
    $('#be-view-seg').classList.remove('hidden');
    $('#be-beautify').classList.remove('hidden');
    $('#be-minify').classList.remove('hidden');
    setBeView(isMobile()?'code':'code');
  }else if(b.type==='code'){
    $('#be-title').textContent='💻 代码块编辑';
    $('#be-lang').classList.remove('hidden');
    $('#be-lang').value=b.language||'javascript';
    $('#be-view-seg').classList.add('hidden');
    $('#be-beautify').classList.remove('hidden');
    $('#be-minify').classList.add('hidden');
    setBeView('code');
  }else{
    $('#be-title').textContent='▦ Markdown 表格编辑';
    $('#be-lang').classList.add('hidden');
    $('#be-view-seg').classList.add('hidden');
    $('#be-beautify').classList.add('hidden');
    $('#be-minify').classList.add('hidden');
    setBeView('code');
  }
  $('#be-mask').classList.remove('hidden');
  updateBeStat();
  setTimeout(()=>$('#be-ta').focus(),30);
}

function closeBlockEditor(save=false){
  if(save&&state.beBlockId){
    const b=state.blocks.find(x=>x.id===state.beBlockId);
    if(b){
      b.text=$('#be-ta').value;
      if(b.type==='code')b.language=$('#be-lang').value;
      if(b.type==='html')b.allowJs=$('#be-allow-js').checked;
      renderBlocks();
      scheduleSave();
      toast('已更新该块内容','ok');
    }
  }
  state.beBlockId=null;
  $('#be-mask').classList.add('hidden');
}

// Single-block Find & Replace inside modal
function beComputeFind(){
  const q=$('#be-find-in').value;state.beFindMatches=[];
  if(!q){$('#be-find-cnt').textContent='0 / 0';state.beFindCur=-1;return}
  const src=$('#be-ta').value.toLowerCase(),nq=q.toLowerCase();
  let p=0;while((p=src.indexOf(nq,p))!==-1){state.beFindMatches.push([p,p+q.length]);p+=Math.max(1,q.length);if(state.beFindMatches.length>=2000)break}
  if(!state.beFindMatches.length){state.beFindCur=-1;$('#be-find-cnt').textContent='0 / 0'}
  else{if(state.beFindCur<0||state.beFindCur>=state.beFindMatches.length)state.beFindCur=0;$('#be-find-cnt').textContent=`${state.beFindCur+1} / ${state.beFindMatches.length}`}
}
function beJumpFind(d=0){
  beComputeFind();if(!state.beFindMatches.length)return;
  state.beFindCur=(state.beFindCur+d+state.beFindMatches.length)%state.beFindMatches.length;
  const [st,en]=state.beFindMatches[state.beFindCur],ta=$('#be-ta');
  ta.focus();ta.setSelectionRange(st,en);
  const lineIdx=(ta.value.slice(0,st).match(/\n/g)||[]).length;
  ta.scrollTop=Math.max(0,lineIdx*22-ta.clientHeight/3);
  $('#be-find-cnt').textContent=`${state.beFindCur+1} / ${state.beFindMatches.length}`;
}

$('#be-save-btn').onclick=()=>closeBlockEditor(true);
$('#be-cancel-btn').onclick=()=>closeBlockEditor(false);
$('#be-mask').onclick=e=>{if(e.target===$('#be-mask'))closeBlockEditor(true)};
$$('#be-view-seg .seg-btn').forEach(b=>b.onclick=()=>setBeView(b.dataset.beview));
$('#be-vp-desk').onclick=()=>{state.beVp='desktop';$('#be-vp-desk').classList.add('active');$('#be-vp-mob').classList.remove('active');updateBePreview()};
$('#be-vp-mob').onclick=()=>{state.beVp='mobile';$('#be-vp-mob').classList.add('active');$('#be-vp-desk').classList.remove('active');updateBePreview()};
$('#be-allow-js').onchange=updateBePreview;
$('#be-wrap-btn').onclick=()=>{state.beWrap=!state.beWrap;$('#be-wrap-btn').classList.toggle('active',state.beWrap);$('#be-ta').classList.toggle('nowrap',!state.beWrap)};
$('#be-copy-btn').onclick=()=>navigator.clipboard.writeText($('#be-ta').value).then(()=>toast('已复制本块代码','ok'));
function beRunBeautify(){
  const ta=$('#be-ta');
  const fmt=formatCodeContent(ta.value,state.beType,$('#be-lang').value);
  ta.value=fmt;ta.scrollTop=0;updateBeStat();updateBePreview();
  toast(`已美化缩进（共 ${fmt.split('\n').length} 行）`,'ok');
}
$('#be-beautify').onclick=beRunBeautify;
$('#be-tip-beautify').onclick=beRunBeautify;
$('#be-minify').onclick=()=>{
  const m=minifyCodeContent($('#be-ta').value,state.beType,$('#be-lang').value);
  $('#be-ta').value=m;updateBeStat();updateBePreview();toast('已压缩为单行','ok');
};
$('#be-find-btn').onclick=()=>{$('#be-findbar').classList.toggle('hidden');if(!$('#be-findbar').classList.contains('hidden')){$('#be-find-in').focus();beComputeFind()}};
$('#be-find-close').onclick=()=>{$('#be-findbar').classList.add('hidden');$('#be-ta').focus()};
$('#be-find-in').oninput=()=>{state.beFindCur=-1;beComputeFind()};
$('#be-find-in').onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();beJumpFind(e.shiftKey?-1:1)}else if(e.key==='Escape')$('#be-find-close').click()};
$('#be-find-prev').onclick=()=>beJumpFind(-1);
$('#be-find-next').onclick=()=>beJumpFind(1);
$('#be-rep-one').onclick=()=>{
  const q=$('#be-find-in').value;if(!q)return;if(!state.beFindMatches.length)beComputeFind();if(!state.beFindMatches.length)return;
  if(state.beFindCur<0)state.beFindCur=0;
  const [st,en]=state.beFindMatches[state.beFindCur],rep=$('#be-rep-in').value,ta=$('#be-ta');
  ta.value=ta.value.slice(0,st)+rep+ta.value.slice(en);updateBeStat();updateBePreview();beComputeFind();
  if(state.beFindMatches.length)beJumpFind(0);toast('已替换 1 处','ok');
};
$('#be-rep-all').onclick=()=>{
  const q=$('#be-find-in').value;if(!q)return;beComputeFind();const n=state.beFindMatches.length;if(!n)return;
  const rep=$('#be-rep-in').value,re=new RegExp(q.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'),'gi');
  $('#be-ta').value=$('#be-ta').value.replace(re,()=>rep);updateBeStat();updateBePreview();beComputeFind();toast(`已全部替换 ${n} 处`,'ok');
};
$('#be-ta').addEventListener('input',()=>{
  updateBeStat();
  if(!$('#be-findbar').classList.contains('hidden'))beComputeFind();
  clearTimeout(state.bePrevTimer);state.bePrevTimer=setTimeout(updateBePreview,240);
});
$('#be-ta').addEventListener('keydown',e=>{
  const ta=$('#be-ta');
  if((e.ctrlKey||e.metaKey)&&e.key==='Enter'){e.preventDefault();closeBlockEditor(true);return}
  if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='f'){e.preventDefault();$('#be-findbar').classList.remove('hidden');$('#be-find-in').focus();return}
  if(e.shiftKey&&e.altKey&&e.key.toLowerCase()==='f'){e.preventDefault();beRunBeautify();return}
  if(e.key==='Tab'){
    e.preventDefault();const s=ta.selectionStart,en=ta.selectionEnd;
    if(e.shiftKey&&s>=2&&ta.value.slice(s-2,s)==='  '){ta.value=ta.value.slice(0,s-2)+ta.value.slice(en);ta.selectionStart=ta.selectionEnd=s-2}
    else{ta.value=ta.value.slice(0,s)+'  '+ta.value.slice(en);ta.selectionStart=ta.selectionEnd=s+2}
    updateBeStat();
  }
});

// =========================================================================
// SiYuan '/' Slash Command Menu, '[[' WikiLink Menu & Block Action Menu
// =========================================================================
const SLASH_ITEMS=[
  {sec:'常用内容块'},
  {ic:'🧩',label:'HTML 块',hint:'独立卡片预览',kind:'html'},
  {ic:'💻',label:'代码块',hint:'```',kind:'code'},
  {ic:'H1',label:'一级标题',hint:'#',kind:'h1'},
  {ic:'H2',label:'二级标题',hint:'##',kind:'h2'},
  {ic:'H3',label:'三级标题',hint:'###',kind:'h3'},
  {ic:'H4',label:'四级标题',hint:'####',kind:'h4'},
  {ic:'☑',label:'待办事项',hint:'[ ]',kind:'todo'},
  {ic:'💡',label:'提示卡片 (Callout)',hint:'TIP',kind:'callout'},
  {ic:'❝',label:'引用块',hint:'>',kind:'quote'},
  {ic:'▦',label:'Markdown 表格',hint:'Table',kind:'table'},
  {ic:'—',label:'分割线',hint:'---',kind:'divider'},
  {sec:'资源与引用'},
  {ic:'🖼',label:'上传图片 / 附件',hint:'Upload',action:()=>$('#note-file-input').click()},
  {ic:'↗',label:'引用文档 [[双链]]',hint:'[[',ins:'[['},
  {ic:'📅',label:'插入当前日期时间',hint:'Date',ins:()=>new Date().toLocaleString('zh-CN',{hour12:false})}
];

function closeFloatMenu(){
  state.floatMode='';state.floatBlockId=null;state.floatTriggerPos=-1;
  $('#float-menu').classList.add('hidden');
  $$('.blk.menu-open').forEach(x=>x.classList.remove('menu-open'));
}
function positionFloatMenu(anchorEl){
  const menu=$('#float-menu');
  const rect=anchorEl?anchorEl.getBoundingClientRect():{left:window.innerWidth/2-140,bottom:120,top:120};
  const left=Math.min(window.innerWidth-290,Math.max(12,rect.left));
  const top=rect.bottom+360>window.innerHeight?Math.max(54,rect.top-340):rect.bottom+6;
  menu.style.left=left+'px';menu.style.top=top+'px';
}
function openFloatMenu(mode,bid,pos,query,anchorEl){
  state.floatMode=mode;state.floatBlockId=bid;state.floatTriggerPos=pos;state.floatIdx=0;
  const q=(query||'').toLowerCase();
  if(mode==='slash'||mode==='insert'){
    state.floatItems=SLASH_ITEMS.filter(it=>!it.sec&&(!q||it.label.toLowerCase().includes(q)||(it.hint||'').toLowerCase().includes(q)));
  }else if(mode==='wikilink'){
    state.floatItems=state.notes.filter(n=>!n.trashed&&n.id!==state.currentId&&(!q||String(n.title||'').toLowerCase().includes(q))).slice(0,12).map(n=>({ic:'↗',label:n.title,hint:n.doc_type.toUpperCase(),ins:`[[${n.title}]]`}));
  }else if(mode==='block'){
    const b=state.blocks.find(x=>x.id===bid),idx=state.blocks.findIndex(x=>x.id===bid);
    const arr=[];
    if(b&&(b.type==='html'||b.type==='code'||b.type==='table'))arr.push({ic:'✎',label:'编辑此块内容',hint:'弹窗',run:()=>openBlockEditor(bid)});
    if(b&&(b.type==='html'||b.type==='code'))arr.push({ic:'📋',label:'复制此块源码',hint:'Copy',run:()=>navigator.clipboard.writeText(b.text||'').then(()=>toast('已复制源码','ok'))});
    arr.push({ic:'＋',label:'在下方插入新块',hint:'/',run:()=>openFloatMenu('insert',bid,-1,'',anchorEl)});
    if(idx>0)arr.push({ic:'↑',label:'上移此块',hint:'',run:()=>{const [x]=state.blocks.splice(idx,1);state.blocks.splice(idx-1,0,x);renderBlocks();scheduleSave()}});
    if(idx>=0&&idx<state.blocks.length-1)arr.push({ic:'↓',label:'下移此块',hint:'',run:()=>{const [x]=state.blocks.splice(idx,1);state.blocks.splice(idx+1,0,x);renderBlocks();scheduleSave()}});
    if(b)arr.push({ic:'⧉',label:'复制一份到下方',hint:'',run:()=>{const clone=Object.assign({},b,{id:nextUid()});insertBlockAfter(bid,clone,false);scheduleSave();toast('已复制该块','ok')}});
    arr.push({ic:'🗑',label:'删除此块',hint:'Del',danger:true,run:()=>{state.blocks=state.blocks.filter(x=>x.id!==bid);if(!state.blocks.length)state.blocks.push({id:nextUid(),type:'paragraph',text:''});renderBlocks();scheduleSave();toast('已删除该块','ok')}});
    state.floatItems=arr;
  }
  if(!state.floatItems.length){closeFloatMenu();return}
  renderFloatItems();
  positionFloatMenu(anchorEl);
  $('#float-menu').classList.remove('hidden');
  const bEl=bid?document.querySelector(`.blk[data-bid="${CSS.escape(bid)}"]`):null;
  if(bEl)bEl.classList.add('menu-open');
}
function renderFloatItems(){
  $('#float-menu').innerHTML=state.floatItems.map((it,i)=>`<button class="float-item ${i===state.floatIdx?'active':''}" data-fidx="${i}" ${it.danger?'style="color:var(--danger)"':''}><span class="float-ic">${esc(it.ic||'·')}</span><span>${esc(it.label)}</span><small>${esc(it.hint||'')}</small></button>`).join('');
}
function applyFloatItem(idx){
  const item=state.floatItems[idx];if(!item)return;
  const mode=state.floatMode,bid=state.floatBlockId,trigPos=state.floatTriggerPos;
  closeFloatMenu();
  if(item.run){item.run();return}
  if(item.action){
    if(mode==='slash'&&bid){stripSlashTrigger(bid,trigPos)}
    item.action();return;
  }
  if(item.kind){
    if(mode==='slash'&&bid){
      stripSlashTrigger(bid,trigPos);
      createAndInsertBlock(item.kind,bid,bid);
    }else{
      createAndInsertBlock(item.kind,bid,null);
    }
    return;
  }
  if(item.ins!==undefined&&bid){
    const b=state.blocks.find(x=>x.id===bid);
    const ta=document.querySelector(`textarea.blk-ta[data-bid="${CSS.escape(bid)}"]`);
    if(b&&ta){
      const txt=typeof item.ins==='function'?item.ins():item.ins;
      const end=ta.selectionStart,start=trigPos>=0?trigPos:end;
      ta.value=ta.value.slice(0,start)+txt+ta.value.slice(end);
      b.text=ta.value;
      const np=start+txt.length;ta.selectionStart=ta.selectionEnd=np;ta.focus();autoSizeTa(ta);
      scheduleSave();
      if(txt==='[[')openFloatMenu('wikilink',bid,start,'',ta);
    }
  }
}
function stripSlashTrigger(bid,trigPos){
  const b=state.blocks.find(x=>x.id===bid);
  const ta=document.querySelector(`textarea.blk-ta[data-bid="${CSS.escape(bid)}"]`);
  if(b&&ta&&trigPos>=0){
    const end=ta.selectionStart;
    b.text=(ta.value.slice(0,trigPos)+ta.value.slice(end)).trimEnd();
    ta.value=b.text;
  }
}

// =========================================================================
// Tabs, Sidebar, Quota, Outline, Save & Note Lifecycle
// =========================================================================
function updateOutlineAndStats(){
  const md=state.rawMode?($('#raw-ta').value||''):serializeBlocksToMd(state.blocks);
  const words=md.replace(/\s+/g,'').length;
  const htmlCnt=state.blocks.filter(b=>b.type==='html').length;
  const codeCnt=state.blocks.filter(b=>b.type==='code').length;
  $('#stat-counts').textContent=`${state.blocks.length} 块${htmlCnt?` · ${htmlCnt} HTML`:''}${codeCnt?` · ${codeCnt} 代码`:''} · ${words.toLocaleString()} 字`;
  if(!$('#outline-drawer').classList.contains('hidden')){
    const hs=state.blocks.filter(b=>/^h[1-4]$/.test(b.type)&&(b.text||'').trim());
    $('#outline-list').innerHTML=hs.length?hs.map(h=>`<button class="outline-item" data-jump-bid="${h.id}" style="padding-left:${6+(Number(h.type[1])-1)*12}px">${esc(h.text)}</button>`).join(''):'<div style="color:var(--muted);padding:4px 6px">暂无标题大纲</div>';
    $('#backlink-list').innerHTML=state.backlinks.length?state.backlinks.map(b=>`<button class="backlink-card" data-open="${b.id}"><b>${esc(b.title)}</b><div style="font-size:11px;color:var(--muted);margin-top:2px">${fmtTime(b.updated_at).slice(5,16)}</div></button>`).join(''):'<div style="color:var(--muted);padding:4px 6px">暂无其他文档使用 [[本文标题]] 引用</div>';
  }
}

function renderTabs(){
  const bar=$('#doc-tabs');
  state.openTabs=state.openTabs.filter(id=>state.notes.some(n=>n.id===id));
  if(!state.openTabs.length){bar.classList.add('hidden');return}
  bar.classList.remove('hidden');
  const ic={markdown:'📝',code:'💻',html:'🧩'};
  bar.innerHTML=state.openTabs.map(id=>{
    const n=state.notes.find(x=>x.id===id);if(!n)return '';
    return `<div class="doc-tab ${state.currentId===id?'active':''}" data-tab-open="${id}"><span>${ic[n.doc_type]||'📄'}</span><span class="doc-tab-t">${esc(n.title||'无标题文档')}</span><button class="doc-tab-x" data-tab-close="${id}" title="关闭">×</button></div>`;
  }).join('');
}

function updateQuotaUI(acc){
  if(!acc)return;state.access=acc;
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
  const ic={markdown:'📄',code:'💻',html:'🧩'};
  function build(pid,depth){
    return (byParent.get(pid)||[]).map(n=>{
      const kids=byParent.get(n.id)||[],collapsed=state.collapsedIds.has(n.id);
      return `<div class="tree-row ${state.currentId===n.id?'active':''}" data-open="${n.id}" style="padding-left:${8+depth*14}px">
        <span class="tree-toggle" data-tree-toggle="${n.id}">${kids.length?(collapsed?'▸':'▾'):'·'}</span>
        <span>${ic[n.doc_type]||'📄'}</span>
        <span class="tree-title">${esc(n.title||'无标题文档')}</span>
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
  const labels={all:'全部文档',pinned:'置顶收藏',code:'代码笔记',html:'HTML 模板',trash:'回收站',search:'搜索结果',tag:'#'+state.activeTag};
  const nb=state.notebooks.find(x=>x.id===state.activeNotebook);
  $('#mid-title').textContent=state.view==='notebook'?(nb?nb.name:'笔记本'):(labels[state.view]||'文档');
  $('#trash-head').classList.toggle('hidden',state.view!=='trash'||!list.length);
  $('#batch-bar').classList.toggle('hidden',!state.batchMode);
  $('#batch-restore').classList.toggle('hidden',state.view!=='trash');
  const tl={markdown:'文档',code:'代码',html:'HTML'};
  $('#doc-list').innerHTML=list.length?list.map(n=>`<div class="doc-card ${state.currentId===n.id?'active':''}" data-card="${n.id}">
    ${state.batchMode?`<input type="checkbox" data-note-chk="${n.id}" ${state.selectedNotes.has(n.id)?'checked':''} style="margin-top:3px">`:''}
    <div class="doc-card-body">
      <div class="doc-card-title">${n.pinned?'<span style="color:var(--warn)">★</span>':''}<span>${esc(n.title||'无标题文档')}</span></div>
      <div class="doc-card-meta"><span class="type-pill ${esc(n.doc_type)}">${tl[n.doc_type]||'文档'}</span><span>${fmtTime(n.updated_at).slice(5,16)}</span>${n.tags?`<span>· ${esc(n.tags.split(',')[0])}</span>`:''}</div>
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
    <button data-ins-file="${f.id}" title="插入文档">＋</button>
    <button data-del-att="${f.id}" title="删除">✕</button>
  </span>`).join('');
}

function setRawMode(on){
  if(on&&!state.rawMode){
    $('#raw-ta').value=serializeBlocksToMd(state.blocks);
  }else if(!on&&state.rawMode){
    state.blocks=parseDocToBlocks($('#raw-ta').value,'markdown','');
    renderBlocks();
  }
  state.rawMode=on;
  $('#btn-raw-toggle').classList.toggle('active',on);
  $('#canvas-scroll').classList.toggle('hidden',on);
  $('#raw-mode-wrap').classList.toggle('hidden',!on);
  updateOutlineAndStats();
}

function getLockMap(){try{return JSON.parse(localStorage.getItem('mc-notes-locks')||'{}')}catch(_){return {}}}
function setDocLocked(locked,persist=true){
  state.locked=!!locked;
  if(state.locked){
    state.editingBlockId=null;
    if(state.rawMode)setRawMode(false);
    closeFloatMenu();
  }
  $('#editor-view').classList.toggle('doc-locked',state.locked);
  $('#lock-banner').classList.toggle('hidden',!state.locked);
  const btn=$('#btn-lock');
  if(btn){btn.textContent=state.locked?'🔒':'🔓';btn.classList.toggle('locked',state.locked);btn.title=state.locked?'已锁定（点击解锁编辑 Ctrl+L）':'锁定当前文档（防误改 Ctrl+L）'}
  $('#doc-title').readOnly=state.locked;
  $('#doc-tags').readOnly=state.locked;
  $('#doc-notebook').disabled=state.locked;
  if(persist&&state.currentId){
    const m=getLockMap();
    if(state.locked)m[String(state.currentId)]=1;else delete m[String(state.currentId)];
    try{localStorage.setItem('mc-notes-locks',JSON.stringify(m))}catch(_){}
  }
  renderBlocks();
}

async function openNote(id,autoSwitchMobile=true){
  if(state.dirty&&state.currentId&&state.currentId!==id)await saveCurrentNote();
  try{
    const j=await api('notes/'+id);
    state.currentId=j.note.id;state.currentNote=j.note;
    state.currentFiles=j.files||[];state.backlinks=j.backlinks||[];
    state.editingBlockId=null;
    if(state.rawMode)setRawMode(false);
    if(!state.openTabs.includes(j.note.id))state.openTabs.push(j.note.id);
    if(state.openTabs.length>10)state.openTabs.shift();
    $('#empty-stage').classList.add('hidden');$('#vault-view').classList.add('hidden');$('#editor-view').classList.remove('hidden');
    $('#doc-title').value=j.note.title||'';
    $('#doc-notebook').value=String(j.note.notebook_id||'');
    $('#doc-tags').value=j.note.tags||'';
    $('#doc-updated').textContent='更新于 '+fmtTime(j.note.updated_at).slice(5,16);
    $('#btn-pin').classList.toggle('active',!!j.note.pinned);
    $('#save-badge').textContent=j.note.trashed?'回收站':'已同步';
    $('#save-badge').className='save-badge ok';
    state.blocks=parseDocToBlocks(j.note.content||'',j.note.doc_type,j.note.language);
    const lockMap=getLockMap();
    setDocLocked(!!j.note.trashed||!!lockMap[String(j.note.id)],false);
    renderAttachments();renderTabs();renderTree();renderDocList();
    if(autoSwitchMobile&&isMobile())setMobilePane('editor');
  }catch(e){toast(e.message,'err')}
}

function scheduleSave(){
  if(!state.currentNote||state.currentNote.trashed||state.locked)return;
  state.dirty=true;
  $('#save-badge').textContent='编辑中…';$('#save-badge').className='save-badge saving';
  clearTimeout(state.saveTimer);
  state.saveTimer=setTimeout(()=>saveCurrentNote(),750);
}

async function saveCurrentNote(){
  if(!state.currentNote||!state.dirty)return;
  clearTimeout(state.saveTimer);state.dirty=false;
  $('#save-badge').textContent='保存中…';
  try{
    const mdContent=state.rawMode?$('#raw-ta').value:serializeBlocksToMd(state.blocks);
    const parsedForType=state.rawMode?parseDocToBlocks(mdContent,'markdown',''):state.blocks;
    const nextType=inferDocType(parsedForType,state.currentNote.doc_type);
    const firstCode=parsedForType.find(b=>b.type==='code');
    const payload={
      title:$('#doc-title').value.trim()||'无标题文档',
      notebook_id:Number($('#doc-notebook').value)||state.currentNote.notebook_id,
      doc_type:nextType,
      language:firstCode?firstCode.language:(state.currentNote.language||'markdown'),
      tags:$('#doc-tags').value,
      content:mdContent,
      pinned:!!state.currentNote.pinned
    };
    const j=await api('notes/'+state.currentId,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});
    state.currentNote=j.note;
    const idx=state.notes.findIndex(x=>x.id===j.note.id);
    if(idx>=0)state.notes[idx]=Object.assign(state.notes[idx],j.note);
    $('#doc-updated').textContent='更新于 '+fmtTime(j.note.updated_at).slice(5,16);
    $('#save-badge').textContent='已自动保存 ✓';$('#save-badge').className='save-badge ok';
    renderTabs();renderTree();renderDocList();updateCounts();
  }catch(e){
    $('#save-badge').textContent='保存失败';toast('保存失败：'+e.message,'err');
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
    markdown:'',
    code:'```javascript\n// 在此记录代码片段\nconsole.log("Hello Mailu Notes");\n```',
    html:'```siyuan-html\n<div style="max-width:480px;margin:0 auto;padding:22px;border-radius:12px;background:#18181b;color:#f4f4f5;font-family:\'PingFang SC\',\'Microsoft YaHei\',sans-serif;box-shadow:0 8px 24px rgba(0,0,0,.22);">\n  <h3 style="margin:0 0 8px;color:#f5d061;font-size:16px;">独立 HTML 卡片示例</h3>\n  <p style="margin:0;color:#a1a1aa;font-size:13px;line-height:1.6;">悬停此卡片右上角点击 <b>✎ 编辑</b> 即可单独修改本块 HTML，下方还可以继续添加更多独立的 HTML 块或文字说明。</p>\n</div>\n```'
  };
  const titles={markdown:'无标题文档',code:'未命名代码笔记',html:'HTML 卡片模板'};
  try{
    const nbId=state.view==='notebook'&&state.activeNotebook?state.activeNotebook:(state.notebooks[0]?.id||null);
    const j=await api('notes',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({
      title:customTitle||titles[docType],doc_type:docType,notebook_id:nbId,parent_id:parentId,content:templates[docType]||''
    })});
    state.notes.unshift(j.note);
    if(state.view==='files'||state.view==='trash'){state.view='all';highlightNav()}
    updateCounts();renderNotebooks();renderTree();renderDocList();
    await openNote(j.note.id);
    if(!isMobile()&&docType==='markdown'){$('#doc-title').focus();$('#doc-title').select()}
    toast('已新建文档','ok');
  }catch(e){toast(e.message,'err')}
}

// Ctrl+K Global Command Palette
function openCmdPalette(){$('#cmd-mask').classList.remove('hidden');$('#cmd-input').value='';renderCmdList('');setTimeout(()=>$('#cmd-input').focus(),20)}
function closeCmdPalette(){$('#cmd-mask').classList.add('hidden')}
function renderCmdList(q){
  const ql=(q||'').trim().toLowerCase();
  const quickActs=[
    {label:'🧩 在当前文档插入独立 HTML 块',hint:'块',run:()=>{if(state.currentId)createAndInsertBlock('html')}},
    {label:'💻 在当前文档插入独立代码块',hint:'块',run:()=>{if(state.currentId)createAndInsertBlock('code')}},
    {label:'📅 打开 / 新建今日日记',hint:'Ctrl+D',run:()=>openDailyNote()},
    {label:'📝 新建空白文档',hint:'新建',run:()=>createNewNote('markdown')},
    {label:'🌗 切换深色 / 浅色模式',hint:'主题',run:()=>$('#theme-btn').click()}
  ];
  const matched=state.notes.filter(n=>!n.trashed&&(!ql||String(n.title||'').toLowerCase().includes(ql)||String(n.tags||'').toLowerCase().includes(ql))).slice(0,12).map(n=>({
    label:n.title||'无标题文档',hint:`${n.doc_type.toUpperCase()} · ${fmtTime(n.updated_at).slice(5,16)}`,run:()=>openNote(n.id)
  }));
  state.cmdItems=[...matched,...quickActs.filter(a=>!ql||a.label.toLowerCase().includes(ql))];
  state.cmdIdx=0;
  $('#cmd-list').innerHTML=state.cmdItems.length?state.cmdItems.map((it,i)=>`<button class="cmd-row ${i===0?'active':''}" data-cidx="${i}"><span>${esc(it.label)}</span><small style="color:var(--muted)">${esc(it.hint)}</small></button>`).join(''):'<div style="padding:18px;text-align:center;color:var(--muted)">未找到匹配项</div>';
}

async function uploadFiles(fileList,noteId=null,insertIntoBlocks=false,afterBid=null){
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
        if(insertIntoBlocks){
          const isImg=(j.file.content_type||'').startsWith('image/');
          const url=`/notes/api/files/${j.file.id}/raw`;
          const nb=isImg?{id:nextUid(),type:'image',alt:j.file.filename,url:url,text:j.file.filename}:{id:nextUid(),type:'paragraph',text:`[${j.file.filename}](${url}?download=1)`};
          insertBlockAfter(afterBid||state.blocks[state.blocks.length-1]?.id,nb,false);
          scheduleSave();
        }
      }
      toast(`已上传 ${f.name}`,'ok');
    }catch(e){toast(`上传 ${f.name} 失败：${e.message}`,'err')}
  }
  updateCounts();if(state.view==='files')renderVault();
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
    $('#mid-pane').classList.add('collapsed');$('#editor-view').classList.add('hidden');
    $('#empty-stage').classList.add('hidden');$('#vault-view').classList.remove('hidden');
    renderVault();if(isMobile())setMobilePane('files');
  }else{
    $('#mid-pane').classList.remove('collapsed');$('#vault-view').classList.add('hidden');
    if(state.currentNote)$('#editor-view').classList.remove('hidden');else $('#empty-stage').classList.remove('hidden');
    renderDocList();if(isMobile())setMobilePane('list');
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
    state.notebooks=j.notebooks||[];state.notes=j.notes||[];state.files=j.files||[];state.tags=j.tags||[];
    updateQuotaUI(j.access);$('#app').classList.remove('hidden');
    updateCounts();renderNotebooks();renderTree();renderTags();renderDocList();renderTabs();
    const targetId=focusNoteId||(state.notes.find(n=>!n.trashed)?.id||null);
    if(targetId)await openNote(targetId,!!focusNoteId);
  }catch(e){
    $('#no-access').classList.remove('hidden');$('#no-access-msg').textContent=e.message;
  }
}

// =========================================================================
// Event Wiring
// =========================================================================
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
$('#btn-raw-toggle').onclick=()=>{if(state.locked){toast('文档已锁定，请先解锁');return}setRawMode(!state.rawMode)};
$('#btn-raw-back').onclick=()=>setRawMode(false);
$('#btn-lock').onclick=()=>{if(!state.currentId)return;setDocLocked(!state.locked,true);toast(state.locked?'文档已锁定（只读防误改）':'已解除锁定，可继续编辑','ok')};
$('#btn-unlock-banner').onclick=()=>{setDocLocked(false,true);toast('已解除锁定','ok')};
$('#raw-ta').oninput=()=>{scheduleSave();updateOutlineAndStats()};
$('#btn-focus').onclick=()=>{state.focusMode=!state.focusMode;$('#app').classList.toggle('focus-mode',state.focusMode);$('#btn-focus').classList.toggle('active',state.focusMode)};
$('#btn-insert-slash').onclick=e=>{e.stopPropagation();openFloatMenu('insert',state.editingBlockId||(state.blocks[state.blocks.length-1]?.id||null),-1,'',$('#btn-insert-slash'))};
$('#btn-outline').onclick=()=>{$('#outline-drawer').classList.toggle('hidden');$('#btn-outline').classList.toggle('active',!$('#outline-drawer').classList.contains('hidden'));updateOutlineAndStats()};
$('#close-outline').onclick=()=>{$('#outline-drawer').classList.add('hidden');$('#btn-outline').classList.remove('active')};
$('#quick-add-img').onclick=()=>$('#note-file-input').click();

$$('#mobile-tabbar .mtab').forEach(b=>b.onclick=()=>{
  const p=b.dataset.mtab;
  if(p==='files'){state.view='files';highlightNav();setMobilePane('files')}
  else setMobilePane(p);
});

document.addEventListener('click',async e=>{
  if(!e.target.closest('#float-menu')&&!e.target.closest('[data-blk-add]')&&!e.target.closest('[data-blk-menu]')&&!e.target.closest('#btn-insert-slash'))closeFloatMenu();

  const fi=e.target.closest('[data-fidx]');if(fi){applyFloatItem(Number(fi.dataset.fidx));return}
  const ci=e.target.closest('[data-cidx]');if(ci){const it=state.cmdItems[Number(ci.dataset.cidx)];closeCmdPalette();it?.run?.();return}
  const qa=e.target.closest('[data-quick-add]');if(qa){if(!state.locked)createAndInsertBlock(qa.dataset.quickAdd);return}
  const hExp=e.target.closest('[data-html-expand]');
  if(hExp){
    e.stopPropagation();
    const bid=hExp.dataset.htmlExpand;
    const b=state.blocks.find(x=>x.id===bid);
    const f=document.querySelector(`iframe.html-blk-frame[data-bid="${CSS.escape(bid)}"]`);
    if(b&&f){
      b.expanded=!b.expanded;
      const fullH=Number(f.dataset.fullH)||HTML_MAX_COLLAPSED_H;
      f.style.height=(b.expanded?fullH:Math.min(HTML_MAX_COLLAPSED_H,fullH))+'px';
      hExp.textContent=b.expanded?'⇕ 收起':'⇕ 展开';
    }
    return;
  }
  const cFold=e.target.closest('[data-code-fold]');
  if(cFold){e.stopPropagation();const b=state.blocks.find(x=>x.id===cFold.dataset.codeFold);if(b){b.folded=!b.folded;renderBlocks()}return}
  const cWrap=e.target.closest('[data-code-wrap]');
  if(cWrap){e.stopPropagation();const b=state.blocks.find(x=>x.id===cWrap.dataset.codeWrap);if(b){b.wrap=(b.wrap===false);renderBlocks()}return}
  const cInl=e.target.closest('[data-code-inline]');
  if(cInl){
    if(state.locked)return;
    const bid=cInl.dataset.codeInline;
    state.editingBlockId=bid;renderBlocks(bid,true);return;
  }
  const beOpen=e.target.closest('[data-be-open]');if(beOpen){e.stopPropagation();if(!state.locked)openBlockEditor(beOpen.dataset.beOpen);return}
  const bAdd=e.target.closest('[data-blk-add]');if(bAdd){e.stopPropagation();if(!state.locked)openFloatMenu('insert',bAdd.dataset.blkAdd,-1,'',bAdd);return}
  const bMenu=e.target.closest('[data-blk-menu]');if(bMenu){e.stopPropagation();if(!state.locked)openFloatMenu('block',bMenu.dataset.blkMenu,-1,'',bMenu);return}
  const bCopy=e.target.closest('[data-blk-copy]');if(bCopy){e.stopPropagation();const b=state.blocks.find(x=>x.id===bCopy.dataset.blkCopy);if(b)navigator.clipboard.writeText(b.text||'').then(()=>toast('已复制该块源码','ok'));return}
  const cFmt=e.target.closest('[data-code-fmt]');if(cFmt){e.stopPropagation();if(state.locked)return;const b=state.blocks.find(x=>x.id===cFmt.dataset.codeFmt);if(b){b.text=formatCodeContent(b.text,'code',b.language);renderBlocks();scheduleSave();toast('代码已美化缩进','ok')}return}

  const wl=e.target.closest('[data-wikilink]');
  if(wl){
    e.stopPropagation();
    const targetTitle=wl.dataset.wikilink.trim();
    const hit=state.notes.find(n=>!n.trashed&&(n.title||'').trim().toLowerCase()===targetTitle.toLowerCase());
    if(hit)openNote(hit.id);
    else{const ok=await confirmDialog('创建双链文档',`文档「${targetTitle}」尚不存在，是否立即创建？`,'创建文档');if(ok)createNewNote('markdown',null,targetTitle)}
    return;
  }
  const edBlk=e.target.closest('[data-edit-blk]');
  if(edBlk&&!e.target.closest('a')){
    if(state.locked)return;
    const bid=edBlk.dataset.editBlk;
    state.editingBlockId=bid;renderBlocks(bid,true);return;
  }
  const jb=e.target.closest('[data-jump-bid]');
  if(jb){const el=document.querySelector(`.blk[data-bid="${CSS.escape(jb.dataset.jumpBid)}"]`);if(el)el.scrollIntoView({behavior:'smooth',block:'start'});return}

  const cr=e.target.closest('[data-create]');if(cr){createNewNote(cr.dataset.create);return}
  const vw=e.target.closest('[data-view]');if(vw){switchView(vw.dataset.view);return}
  const tbClose=e.target.closest('[data-tab-close]');
  if(tbClose){e.stopPropagation();const id=Number(tbClose.dataset.tabClose);state.openTabs=state.openTabs.filter(x=>x!==id);if(state.currentId===id){const next=state.openTabs[state.openTabs.length-1];if(next)openNote(next,false);else{state.currentId=null;state.currentNote=null;$('#editor-view').classList.add('hidden');$('#empty-stage').classList.remove('hidden')}}renderTabs();return}
  const tbOpen=e.target.closest('[data-tab-open]');if(tbOpen){openNote(Number(tbOpen.dataset.tabOpen));return}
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
  const insF=e.target.closest('[data-ins-file]');
  if(insF){const f=state.currentFiles.find(x=>String(x.id)===insF.dataset.insFile);if(f){const isImg=(f.content_type||'').startsWith('image/');const url=`/notes/api/files/${f.id}/raw`;insertBlockAfter(state.blocks[state.blocks.length-1]?.id,isImg?{id:nextUid(),type:'image',alt:f.filename,url,text:f.filename}:{id:nextUid(),type:'paragraph',text:`[${f.filename}](${url}?download=1)`},false);scheduleSave()}return}
  const delA=e.target.closest('[data-del-att]');if(delA){const ok=await confirmDialog('删除附件','确定永久删除此附件？不可恢复。','永久删除');if(ok){try{const j=await api('files/'+delA.dataset.delAtt,{method:'DELETE'});state.currentFiles=state.currentFiles.filter(x=>String(x.id)!==delA.dataset.delAtt);state.files=state.files.filter(x=>String(x.id)!==delA.dataset.delAtt);if(j.access)updateQuotaUI(j.access);renderAttachments();updateCounts();toast('附件已删除','ok')}catch(err){toast(err.message,'err')}}return}
  const delF=e.target.closest('[data-file-del]');if(delF){const ok=await confirmDialog('删除文件','确定永久删除此文件并释放空间？','永久删除');if(ok){try{const j=await api('files/'+delF.dataset.fileDel,{method:'DELETE'});state.files=state.files.filter(x=>String(x.id)!==delF.dataset.fileDel);state.selectedFiles.delete(Number(delF.dataset.fileDel));if(j.access)updateQuotaUI(j.access);renderVault();updateCounts();toast('文件已删除','ok')}catch(err){toast(err.message,'err')}}return}
});

// Select change delegation inside blocks (code language & callout kind)
$('#blocks-root').addEventListener('change',e=>{
  const cl=e.target.closest('[data-code-lang]');
  if(cl){const b=state.blocks.find(x=>x.id===cl.dataset.codeLang);if(b){b.language=cl.value;renderBlocks();scheduleSave()}return}
  const ck=e.target.closest('[data-callout-kind]');
  if(ck){const b=state.blocks.find(x=>x.id===ck.dataset.calloutKind);if(b){b.kind=ck.value;renderBlocks();scheduleSave()}return}
});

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
  if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='l'&&state.currentId){e.preventDefault();setDocLocked(!state.locked,true);toast(state.locked?'文档已锁定（只读防误改）':'已解除锁定','ok');return}
  if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='s'&&state.currentId&&!state.locked){e.preventDefault();state.dirty=true;saveCurrentNote();return}
  if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='d'&&!e.shiftKey){e.preventDefault();openDailyNote();return}
  if(e.key==='Escape'&&!$('#be-mask').classList.contains('hidden')){closeBlockEditor(false);return}
});

$('#doc-title').oninput=scheduleSave;
$('#doc-tags').oninput=scheduleSave;
$('#doc-notebook').onchange=scheduleSave;
$('#btn-attach').onclick=()=>$('#note-file-input').click();
$('#note-file-input').onchange=e=>{if(e.target.files.length&&state.currentId)uploadFiles(e.target.files,state.currentId,true);e.target.value=''};
$('#btn-pin').onclick=()=>{if(!state.currentNote)return;state.currentNote.pinned=state.currentNote.pinned?0:1;$('#btn-pin').classList.toggle('active',!!state.currentNote.pinned);scheduleSave()};
$('#btn-copy-doc').onclick=()=>navigator.clipboard.writeText(state.rawMode?$('#raw-ta').value:serializeBlocksToMd(state.blocks)).then(()=>toast('已复制整篇文档','ok'));
$('#btn-download-doc').onclick=()=>{if(!state.currentNote)return;const txt=state.rawMode?$('#raw-ta').value:serializeBlocksToMd(state.blocks);const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([txt],{type:'text/markdown;charset=utf-8'}));a.download=(state.currentNote.title||'note')+'.md';a.click()};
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

$('#add-notebook-btn').onclick=async()=>{const name=await promptDialog('新建笔记本','例如：开发笔记、活动模板、日常备忘');if(!name)return;try{const j=await api('notebooks',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name})});state.notebooks.push(j.notebook);renderNotebooks();toast('笔记本已创建','ok')}catch(e){toast(e.message,'err')}};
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

bootstrap();
})();
</script>
</body>
</html>
"""
