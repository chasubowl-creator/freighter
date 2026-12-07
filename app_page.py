"""The page the Freighter app shows in the browser (see app.py)."""

LOCKED_PAGE = """<!doctype html><meta charset=utf-8><title>Freighter</title>
<body style="font:16px/1.5 Tahoma,'Segoe UI',sans-serif;background:linear-gradient(#1d5fcf,#79b4f2);color:#fff;padding:40px;min-height:100vh;margin:0">
<p>This page only opens from Freighter's own window. Start Freighter again and use the address it shows.</p>"""

PAGE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Freighter</title>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%23171a1f'/%3E%3Crect x='6' y='20' width='20' height='5' fill='%233d8bff'/%3E%3C/svg%3E">
<style>
:root{--bg:#121418;--panel:#171a20;--panel2:#1e2229;--line:#2a2f37;--line2:#363c46;--ink:#f1f2f4;--muted:#a1a7b1;
--dim:#6f7682;--blue:#3d8bff;--blue2:#2f85ff;--fill:#1671f0;--warn:#f0b44b;--bad:#ff6b6b;--ok:#62d38f;color-scheme:dark}
*{box-sizing:border-box}html,body{margin:0;background:var(--bg);color:var(--ink)}
body{font:15px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
.mono{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
header{display:flex;align-items:center;gap:12px;padding:14px 20px;border-bottom:1px solid var(--line)}
.logo{font-weight:700;letter-spacing:.2px}.logo b{color:var(--blue)}
.ver{color:var(--muted);font-size:12px}header .sp{flex:1}
a.hdr{font-size:13px;color:var(--muted);text-decoration:none}a.hdr:hover{color:var(--ink)}
a.btn{display:inline-block;border-radius:7px;padding:8px 14px;background:var(--blue);color:#fff;font-weight:600;text-decoration:none}
a.btn:hover{background:var(--blue2)}
main{max-width:980px;margin:0 auto;padding:28px 16px 64px}
h1{font-size:30px;line-height:1.15;margin:6px 0 6px}h2{font-size:19px;margin:28px 0 10px}
.sub{color:var(--muted);margin:0 0 22px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:16px;display:flex;flex-direction:column;gap:8px}
.card h3{margin:0;font-size:16px}.card h3 b{color:var(--blue)}.card p{margin:0;color:var(--muted);font-size:14px;flex:1}
button{cursor:pointer}button:disabled{opacity:.45;cursor:default}
button.link{background:none;border:none;color:var(--blue);padding:0}
.soon{font-size:12px;color:var(--muted)}
.panel{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:16px;margin:12px 0}
.bar{height:8px;background:var(--panel2);border-radius:5px;overflow:hidden;margin:10px 0}
.bar i{display:block;height:100%;width:0;background:var(--blue);transition:width .3s}
.bar.indef i{width:30%;animation:slide 1.2s infinite ease-in-out}
@keyframes slide{0%{margin-left:-30%}100%{margin-left:100%}}
.log{color:var(--muted);font-size:12.5px;white-space:pre-wrap;max-height:130px;overflow:auto}
.big{font-size:34px;font-weight:700}.muted{color:var(--muted)}
.codebox{background:var(--night);color:#fff;padding:18px 20px;margin:4px 0 14px;border-left:6px solid var(--go)}
.codebox .muted{color:#aab3c0}.code{font:700 44px/1.1 var(--mono);letter-spacing:.12em;color:var(--lime);margin:4px 0 6px}
input.code-in[type=text]{font:700 26px var(--mono);letter-spacing:.14em;text-transform:uppercase;flex:0 1 15ch;width:15ch;min-width:0}
@media (max-width:600px){.code{font-size:34px}}
table{width:100%;border-collapse:collapse;font-size:14px}
th,td{text-align:left;padding:8px 6px;border-bottom:1px solid var(--line);vertical-align:top}
th{color:var(--muted);font-weight:500;font-size:12.5px}th.num{text-align:right}td.num{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
td .path{color:var(--muted);font-size:12px;word-break:break-all}
.note{border-left:3px solid var(--warn);background:var(--panel);padding:10px 14px;border-radius:4px;margin:10px 0}
.note.bad{border-color:var(--bad)}.note ul{margin:6px 0 0;padding-left:18px;color:var(--muted);font-size:13px;word-break:break-all}
.err{color:var(--bad)}.okc{color:var(--ok)}
.row{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.back{margin-bottom:6px}
.small{font-size:12.5px}.warnc{color:var(--warn)}
.steps{display:flex;gap:6px;list-style:none;padding:0;margin:4px 0 14px;flex-wrap:wrap;counter-reset:s}
.steps li{counter-increment:s;font-size:12.5px;color:var(--muted);padding:4px 10px;border:1px solid var(--line);border-radius:20px}
.steps li::before{content:counter(s) ". "}.steps li.now{color:var(--ink);border-color:var(--blue)}.steps li.done{color:var(--ok)}
.choices{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px}
.choice{text-align:left;display:flex;flex-direction:column;gap:3px;padding:14px;background:var(--panel)}
.choice:hover{border-color:var(--blue)}.choice.dim{opacity:.6}.choice-title{font-weight:600}
select{font:inherit;background:var(--panel2);color:var(--ink);border:1px solid var(--line);border-radius:7px;padding:5px 6px}
input[type=text]{font:inherit;background:var(--panel2);color:var(--ink);border:1px solid var(--line);border-radius:7px;padding:8px 10px;flex:1;min-width:220px}
input[type=checkbox],input[type=radio]{accent-color:var(--blue);width:16px;height:16px;vertical-align:-3px}
td.tick{width:28px}.actions{margin-top:18px}button.small{padding:3px 10px;font-size:12.5px}
label.radio{display:block;margin:8px 0}.note details,.plugin details{margin-top:6px}summary{cursor:pointer;color:var(--muted)}
/* plugins to install (issue #82) */
.pi-hero{display:flex;gap:18px;align-items:center;background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px 20px;margin:6px 0 8px;flex-wrap:wrap}
.pi-hero .t{font-size:20px;font-weight:700}.pi-ready{font-size:12.5px;color:var(--muted);margin:0 2px 18px}
.ring{width:72px;height:72px;border-radius:50%;background:conic-gradient(var(--ok) calc(var(--p) * 1%),var(--panel2) 0);display:grid;place-items:center;flex:none}
.ring>span{width:58px;height:58px;border-radius:50%;background:var(--panel);display:grid;place-items:center;font-weight:700;font-size:14px;font-variant-numeric:tabular-nums}
.brands{display:flex;flex-direction:column;gap:10px}
.brand{background:var(--panel);border:1px solid var(--line);border-radius:12px;overflow:hidden;transition:border-color .25s}
.brand.open{border-color:color-mix(in srgb,var(--c) 45%,var(--line))}
.bh{all:unset;box-sizing:border-box;display:grid;grid-template-columns:40px 1fr auto 14px;gap:12px;align-items:center;width:100%;padding:12px 14px;cursor:pointer}
.bh:hover .bn{color:#fff}.bh:focus-visible{outline:2px solid var(--blue);outline-offset:-2px;border-radius:12px}
.tile{width:40px;height:40px;border-radius:10px;display:grid;place-items:center;font-weight:800;font-size:14px;letter-spacing:.3px;color:var(--c);background:color-mix(in srgb,var(--c) 15%,transparent);border:1px solid color-mix(in srgb,var(--c) 38%,transparent)}
.bn{font-weight:650;transition:color .2s}.bs{font-size:12.5px;color:var(--muted)}
.pill{font-size:12px;padding:3px 10px;border-radius:20px;background:var(--panel2);white-space:nowrap}.pill.ok{color:var(--ok)}
.chev{color:var(--muted);font-size:18px;line-height:1;transition:transform .25s}.brand.open .chev{transform:rotate(90deg)}
.bp{height:2px;background:var(--panel2)}.bp i{display:block;height:100%;background:var(--c);transition:width .4s}
.bb{display:grid;grid-template-rows:0fr;transition:grid-template-rows .3s ease}.brand.open .bb{grid-template-rows:1fr}
.bb>div{overflow:hidden}.bi{padding:6px 16px 12px}
.how{display:flex;gap:8px;flex-wrap:wrap;list-style:none;padding:0;margin:8px 0 4px;counter-reset:h}
.how li{counter-increment:h;display:flex;align-items:center;gap:8px;font-size:13px;color:var(--muted);background:var(--panel2);border-radius:20px;padding:4px 12px 4px 4px}
.how li::before{content:counter(h);width:20px;height:20px;border-radius:50%;display:grid;place-items:center;background:color-mix(in srgb,var(--c) 22%,transparent);color:var(--c);font-weight:700;font-size:11.5px}
.how a{color:var(--ink);font-weight:600;text-decoration:none}.how a:hover{text-decoration:underline}
.tip{font-size:12.5px;color:var(--muted);margin:8px 0 2px}
.prow{display:grid;grid-template-columns:24px 1fr auto;gap:12px;align-items:center;padding:10px 0;border-top:1px solid var(--line)}
.prow:first-of-type{margin-top:10px}
.tickc{all:unset;cursor:pointer;width:20px;height:20px;border-radius:50%;border:1.5px solid var(--muted);display:grid;place-items:center;transition:background .2s,border-color .2s}
.tickc:hover{border-color:var(--ok)}.tickc:focus-visible{outline:2px solid var(--blue);outline-offset:2px}
.tickc.on{background:var(--ok);border-color:var(--ok);animation:pop .25s}.tickc:disabled{cursor:default}
.tickc.on::after{content:"";width:5px;height:9px;border:solid var(--bg);border-width:0 2px 2px 0;transform:translateY(-1px) rotate(45deg)}
@keyframes pop{50%{transform:scale(1.18)}}
.pname{font-weight:600}.prow.done .pname{color:var(--muted);text-decoration:line-through;text-decoration-color:color-mix(in srgb,var(--muted) 55%,transparent)}
.prow.gone{opacity:.55}
.meta{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-top:3px;font-size:12px;color:var(--muted)}
.chip{font-size:11px;padding:1px 8px;border-radius:20px;border:1px solid}
.found{color:var(--ok)}.why{color:var(--warn)}
.pa{display:flex;gap:14px;align-items:center;font-size:12.5px;white-space:nowrap}
.pa a{color:var(--blue);text-decoration:none}.pa a:hover{text-decoration:underline}
.pa button{all:unset;cursor:pointer;color:var(--muted)}.pa button:hover{color:var(--ink)}.pa button:focus-visible{outline:2px solid var(--blue)}
.more{all:unset;cursor:pointer;color:var(--blue);font-size:13px;padding:10px 0 2px;display:inline-block}
details.allb{margin-top:22px}details.allb summary{font-size:14px}
.bchips{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}
.bchip{all:unset;cursor:pointer;display:flex;gap:8px;align-items:center;padding:4px 12px 4px 4px;border-radius:20px;background:var(--panel);border:1px solid var(--line);font-size:13px;transition:border-color .2s}
.bchip .tile{width:24px;height:24px;border-radius:7px;font-size:10px}.bchip:hover,.bchip.on{border-color:var(--c)}
.pi-foot{margin-top:26px;font-size:13px;color:var(--muted)}
@media (max-width:600px){.prow{grid-template-columns:24px 1fr}.pa{grid-column:2}.bh{grid-template-columns:36px 1fr auto}.chev{display:none}}
ul.plain{list-style:none;padding:0;margin:8px 0}ul.plain>li{padding:10px 0;border-bottom:1px solid var(--line)}
ul.checks{list-style:none;padding:0}ul.checks li{padding:4px 0}a{color:var(--blue)}
ul.plain>li>.row{margin-top:6px}.stage{font-weight:600}.stage:empty{display:none}
.choice,.mono.small{min-width:0;overflow-wrap:anywhere}
@media (max-width:600px){h1{font-size:24px}.big{font-size:28px}}
/* ---------- the website's look, with an early-internet feel (fonts and photo bundled: assets/CREDITS.md) ---------- */
@font-face{font-family:"Sora";font-weight:700;font-display:swap;src:url(/assets/fonts/sora-700.woff2) format("woff2")}
@font-face{font-family:"Sora";font-weight:800;font-display:swap;src:url(/assets/fonts/sora-800.woff2) format("woff2")}
@font-face{font-family:"Inter";font-weight:400;font-display:swap;src:url(/assets/fonts/inter-400.woff2) format("woff2")}
@font-face{font-family:"Inter";font-weight:500;font-display:swap;src:url(/assets/fonts/inter-500.woff2) format("woff2")}
@font-face{font-family:"Inter";font-weight:600;font-display:swap;src:url(/assets/fonts/inter-600.woff2) format("woff2")}
@font-face{font-family:"JetBrains Mono";font-weight:400;font-display:swap;src:url(/assets/fonts/jetbrains-mono-400.woff2) format("woff2")}
@font-face{font-family:"JetBrains Mono";font-weight:700;font-display:swap;src:url(/assets/fonts/jetbrains-mono-700.woff2) format("woff2")}
html,body{background:#3d86c6}
body{font:15px/1.6 "Inter",-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ink);min-height:100vh;padding:30px 16px 170px}
.mono{font-family:"JetBrains Mono",ui-monospace,Menlo,Consolas,monospace}
::selection{background:var(--fill);color:#fff}
.desk{position:fixed;inset:0;z-index:0;background:#3d86c6 url(/assets/hills.jpg) center 70%/cover no-repeat}
#yard{position:fixed;left:0;right:0;bottom:0;width:100%;height:150px;z-index:0;pointer-events:none;image-rendering:pixelated}
.win{position:relative;z-index:1;max-width:1000px;margin:0 auto;background:rgba(13,15,18,.9);
  border:1px solid rgba(255,255,255,.14);border-radius:14px;box-shadow:0 30px 80px rgba(0,0,0,.45);
  -webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);overflow:hidden}
.win-bar{display:flex;align-items:center;gap:14px;padding:10px 14px;border-bottom:1px solid rgba(255,255,255,.08);
  font:13px "JetBrains Mono",ui-monospace,Menlo,monospace;color:var(--muted)}
.win-bar .logo{color:var(--ink);font-weight:500;font-size:13.5px}.win-bar .ver{color:var(--dim);font-size:12px}
.us{color:var(--blue)}.win-bar .logo .us{animation:blink 1.1s steps(1) infinite}
@keyframes blink{50%{opacity:0}}
.win-bar .sp{flex:1}.win-bar>*{white-space:nowrap}.win-bar a.hdr{color:var(--muted);font-size:12px;text-decoration:none}.win-bar a.hdr:hover{color:var(--ink)}
#quit{font:12px "JetBrains Mono",ui-monospace,monospace;border-radius:4px;padding:3px 10px;background:transparent;border:1px solid var(--line2);color:var(--muted)}
#quit:hover{color:#fff;border-color:var(--bad);background:rgba(255,107,107,.12)}
.win-dots{display:flex;gap:6px}.win-dots i{width:11px;height:11px;border-radius:3px;background:var(--line2);display:block}
.win-dots i:last-child{background:var(--blue)}
main{padding:28px 30px 34px}
.statusbar{display:flex;gap:18px;align-items:center;flex-wrap:wrap;padding:7px 14px;border-top:1px solid rgba(255,255,255,.08);
  font:11.5px "JetBrains Mono",ui-monospace,monospace;color:var(--dim);background:rgba(255,255,255,.02)}
.statusbar .sp{flex:1}.statusbar a{color:var(--dim)}.statusbar a:hover{color:var(--muted)}
.statusbar .st::before{content:"";display:inline-block;width:7px;height:7px;margin-right:7px;background:var(--ok);vertical-align:0}
.statusbar .busy-t{display:none}body.busy .statusbar .ready-t{display:none}body.busy .statusbar .busy-t{display:inline}
body.busy .statusbar .st::before{background:var(--blue);animation:blink .8s steps(1) infinite}
h1,h2,h3{font-family:"Sora","Segoe UI",system-ui,sans-serif}
h1{font-weight:800;font-size:clamp(30px,4.2vw,44px);letter-spacing:-.025em;line-height:1.05;margin:8px 0 10px}
h2{font-weight:700;font-size:20px;letter-spacing:-.01em;margin:30px 0 10px}
.sub{font-size:16px;color:var(--muted)}
a{color:var(--blue);text-underline-offset:3px}
input[type=text],select{background:#0d0f12;border:1px solid var(--line2);border-radius:8px}
input[type=text]:focus,select:focus{outline:none;border-color:var(--blue)}
.panel{background:rgba(255,255,255,.03);border:1px solid var(--line);border-radius:10px}
.card{background:rgba(255,255,255,.03);border:1px solid var(--line);border-radius:12px;padding:16px 16px 14px}
.card h3{display:flex;align-items:center;gap:10px;font:500 16px "JetBrains Mono",ui-monospace,monospace;color:var(--ink)}
.card h3 b{color:var(--blue);font-weight:500}.card h3 canvas{width:32px;height:32px;image-rendering:pixelated;flex:none}
.steps li{font:11.5px "JetBrains Mono",ui-monospace,monospace;text-transform:uppercase;letter-spacing:.06em;border-radius:6px}
.steps li.now{border-color:var(--blue);color:var(--ink)}
.bar{height:18px;background:#0b0d10;border:1px solid var(--line2);border-radius:4px;padding:3px}
.bar i{border-radius:1px;background:repeating-linear-gradient(90deg,var(--blue) 0 9px,transparent 9px 12px)}
.bar.indef i{width:22%}
.big{font-family:"Sora","Segoe UI",sans-serif;font-weight:800;letter-spacing:-.02em}
.note{background:rgba(255,255,255,.03);border:1px solid var(--line);border-left:3px solid var(--warn);border-radius:6px}
.note.bad{border-left-color:var(--bad)}
.choice{background:rgba(255,255,255,.03);border:1px solid var(--line);border-radius:10px}.choice:hover{border-color:var(--blue)}
td.num,.log{font-family:"JetBrains Mono",ui-monospace,monospace}
.pi-hero{background:rgba(255,255,255,.03)}.bn{font-family:"Sora","Segoe UI",sans-serif;font-weight:700}
.bs,.pill,.how li,.chip{font-family:"JetBrains Mono",ui-monospace,monospace}.bs{font-size:12px}
.brand{background:rgba(255,255,255,.02)}
/* ---------- the look: Freighter's colours (cargo blue, _Manifest mint, the near-black window) on light, flat blocks,
   with a bright lime mixed in. Square buttons with a dark bar on the left that grows when you point at one. ---------- */
:root{--bg:#f2f4f7;--panel:#fff;--panel2:#eceef2;--line:#e1e4ea;--line2:#cbd0d8;--ink:#111317;--muted:#5a606b;--dim:#8a909b;
  --blue:#1671f0;--blue2:#0f5fd0;--fill:#1671f0;--warn:#a86200;--bad:#d42a2a;--ok:#0b8549;color-scheme:light;
  --cargo:#3d8bff;--manifest:#7fd1c7;--go:#62d38f;--sample:#f4c542;--crate:#e2ae6e;--lime:#e0fb4a;--night:#0d0f12;
  --mono:"JetBrains Mono",ui-monospace,Menlo,Consolas,monospace}
::selection{background:var(--fill);color:#fff}
a{color:var(--blue)}
/* the window: Freighter's dark title and status bars around a light page */
.win{background:var(--bg);border:0;border-radius:0;box-shadow:0 0 0 1px rgba(0,0,0,.22),0 30px 80px rgba(4,20,45,.45);-webkit-backdrop-filter:none;backdrop-filter:none}
.win-bar{background:var(--night);border-bottom:3px solid var(--cargo);min-height:44px;color:#9aa0aa}
.win-bar .logo{color:#f1f2f4}.us{color:var(--cargo)}.win-bar .ver{color:#666d78}
.win-bar a.hdr{color:#9aa0aa}.win-bar a.hdr:hover{color:#fff}
#quit{font:700 11px var(--mono);text-transform:uppercase;letter-spacing:.06em;border:1px solid #2f343c;border-radius:0;padding:6px 11px;background:transparent;color:#9aa0aa}
#quit:hover{background:var(--bad);border-color:var(--bad);color:#fff}
.win-dots i{border-radius:0;width:12px;height:12px}.win-dots i:nth-child(1){background:var(--sample)}.win-dots i:nth-child(2){background:var(--manifest)}.win-dots i:last-child{background:var(--cargo)}
main{padding:30px 32px 36px}
.statusbar{background:var(--night);color:#9aa0aa;border-top:0}.statusbar a{color:#9aa0aa}.statusbar a:hover{color:#fff}
.statusbar .st::before{background:var(--go)}body.busy .statusbar .st::before{background:var(--cargo)}
h1{color:#0a0b0d}
h2{font:700 12.5px var(--mono);text-transform:uppercase;letter-spacing:.14em;color:#0a0b0d;margin:32px 0 12px}h2::before{content:"_";color:var(--blue)}
.big{color:#0a0b0d}
th{font:700 11px var(--mono);text-transform:uppercase;letter-spacing:.08em}
/* buttons */
:where(button){font:700 12px/1.2 var(--mono);letter-spacing:.02em;border-radius:0;padding:11px 16px 11px 14px;color:#0a0b0d;background:#e3e6eb;
  border:0;border-left:6px solid var(--night);transition:background .15s,border-left-width .15s,padding-left .15s}
:where(button:not(:disabled):hover){background:#d7dbe2;border-left-width:10px;padding-left:10px}
:where(button:not(:disabled):active){transform:translateY(1px)}
:where(button.primary){background:var(--fill);color:#fff}:where(button.primary:not(:disabled):hover){background:#2f85ff}
button.small{padding:6px 10px 6px 8px;font-size:11px;border-left-width:4px}
button.link{font-family:inherit;font-size:inherit;font-weight:500;letter-spacing:normal;background:none;border:0;padding:0;color:var(--blue);
  text-decoration:underline;text-underline-offset:3px}
button.link:hover{color:#0a0b0d}
a.btn{border-radius:0;font:700 12px/1.2 var(--mono);padding:11px 16px 11px 14px;color:#fff;background:var(--fill);border-left:6px solid var(--night)}
a.btn:hover{background:#2f85ff}
input[type=text],select{background:#fff;color:#0a0b0d;border:1px solid #b8bec8;border-radius:0}
input[type=text]:focus,select:focus{outline:2px solid var(--cargo);outline-offset:0;border-color:var(--night)}
input[type=checkbox],input[type=radio]{accent-color:var(--fill)}
/* surfaces: white blocks, square */
.panel,.card,.pi-hero,.brand,.note,.choice{border-radius:0;border:0;background:#fff;box-shadow:0 1px 0 rgba(10,20,40,.08)}
.panel{padding:18px 20px}
.card{padding:0;gap:12px;overflow:hidden}
.card h3{margin:0;padding:12px 16px;background:var(--k,var(--cargo));color:#0a0b0d;font:700 15px var(--mono)}.card h3 b{color:#0a0b0d}
.card>p{padding:0 16px;color:var(--muted)}.card>.row{padding:0 16px 16px}
.cards>.card:nth-child(4n+2){--k:var(--manifest)}.cards>.card:nth-child(4n+3){--k:var(--lime)}.cards>.card:nth-child(4n+4){--k:var(--crate)}
.note{border-left:6px solid var(--sample)}.note.bad{border-left-color:#ff6b6b}
.choice{font:15px/1.5 "Inter",-apple-system,"Segoe UI",sans-serif;letter-spacing:normal;color:var(--ink);padding:14px 16px;border-left:6px solid var(--cargo)}
.choice:hover{background:#fff;border-left-color:var(--night)}.choice-title{font:700 14px var(--mono)}
.steps li{border:0;border-radius:0;background:#e3e6eb;color:var(--muted);font:700 11px var(--mono);padding:6px 10px}
.steps li.now{background:var(--night);color:var(--cargo)}.steps li.done{background:var(--go);color:#0a0b0d}
.bar{height:12px;padding:0;border:0;border-radius:0;background:#e3e6eb}
.bar i{border-radius:0;background:linear-gradient(90deg,var(--cargo),var(--manifest))}
/* Plugins to install */
.pi-hero{padding:18px 20px;gap:20px}.pi-hero .t{font:700 18px/1.3 var(--mono);color:#0a0b0d}
.ring{position:relative;width:auto;min-width:96px;height:66px;padding:0 14px 6px;border-radius:0;background:var(--night);display:grid;place-items:center}
.ring>span{width:auto;height:auto;border-radius:0;background:none;font:700 26px/1 var(--mono);color:#fff}
.ring::after{content:"";position:absolute;left:0;bottom:0;height:6px;width:calc(var(--p) * 1%);background:var(--go)}
.pi-ready{color:var(--muted);font:12px var(--mono)}
.brands{gap:8px}.brand{overflow:hidden}
.bh{grid-template-columns:44px 1fr auto 28px;padding:12px 16px 12px 12px;transition:background .2s}
.bh:hover{background:#f6f7f9}.brand.open .bh{background:var(--c)}
.bh:focus-visible{outline:2px solid var(--night);outline-offset:-2px;border-radius:0}.bh:hover .bn{color:#0a0b0d}
.tile{width:44px;height:44px;border-radius:0;border:0;background:var(--c);color:#0a0b0d;font:700 14px var(--mono);letter-spacing:0}
.brand.open .tile{background:var(--night);color:var(--c)}
.bn{font:700 15px/1.25 var(--mono);color:#0a0b0d}
.bs{font:12px var(--mono);color:var(--muted);margin-top:2px}.brand.open .bs{color:rgba(0,0,0,.72)}
.pill{border-radius:0;background:var(--sample);color:#0a0b0d;font:700 11px/1 var(--mono);text-transform:uppercase;letter-spacing:.06em;padding:6px 8px}
.pill.ok{background:var(--go);color:#0a0b0d}
.brand.open .pill{background:var(--night);color:#fff}.brand.open .pill.ok{color:var(--go)}
.chev{width:28px;height:28px;display:grid;place-items:center;background:var(--night);color:#fff;font-size:0;transition:transform .3s}
.chev::before{content:"+";font:700 18px/1 var(--mono)}
.brand.open .chev{transform:rotate(180deg)}.brand.open .chev::before{content:"\2212"}
.bp{height:4px;background:#eceef2}
.bi{padding:14px 18px 18px}
.how{gap:6px}
.how li{border-radius:0;background:#eef0f3;color:#0a0b0d;font:700 11.5px var(--mono);padding:0 12px 0 0;gap:10px;min-height:30px}
.how li::before{width:30px;height:30px;border-radius:0;background:var(--night);color:var(--c);font:700 12px var(--mono)}
.how a{color:#0a0b0d;text-decoration:underline;text-underline-offset:3px}
.tip{color:var(--muted)}.prow{border-top:1px solid var(--line)}
.tickc{width:22px;height:22px;border-radius:0;border:2px solid var(--night);background:#fff}
.tickc:hover{border-color:var(--night);background:#e6f8ee}
.tickc.on{background:var(--go);border-color:var(--night)}.tickc.on::after{border-color:#0a0b0d}
.pname{color:#0a0b0d}.prow.done .pname{color:var(--muted)}
.chip{border:0;border-radius:0;background:var(--h,#e3e6eb);color:#0a0b0d;font:700 10.5px var(--mono);text-transform:uppercase;letter-spacing:.06em;padding:2px 6px}
.pa a{font:700 11px var(--mono);color:#0a0b0d;background:#eceef2;border-left:4px solid var(--night);padding:6px 9px 6px 8px;text-decoration:none}
.pa a:hover{background:var(--manifest);text-decoration:none}
.pa button{font:11px var(--mono);color:var(--muted);text-decoration:underline;text-underline-offset:3px}.pa button:hover{color:#0a0b0d}
.more{font:700 12px var(--mono);color:var(--blue);text-decoration:underline;text-underline-offset:3px}
details.allb summary{font:700 12.5px var(--mono);text-transform:uppercase;letter-spacing:.14em;color:#0a0b0d}
.bchip{border-radius:0;background:#fff;border:0;padding:0 12px 0 0;gap:10px;font:700 12px var(--mono);color:#0a0b0d;box-shadow:0 1px 0 rgba(10,20,40,.08)}
.bchip .tile{width:30px;height:30px;font-size:10.5px}
.bchip:hover{background:#f6f7f9}.bchip.on{background:var(--c)}.bchip.on .tile{background:var(--night);color:var(--c)}
@media (max-width:600px){.bh{grid-template-columns:40px 1fr auto}.tile{width:40px;height:40px}.chev{display:none}main{padding:22px 16px 28px}}
@media (max-width:760px){body{padding:0 0 120px}.win{border-radius:0;border-left:0;border-right:0}main{padding:22px 16px 28px}
  .win-bar .ver,.win-dots{display:none}#yard{height:110px}}
</style></head>
<body>
<div class="desk" aria-hidden="true"></div>
<canvas id="yard" aria-hidden="true"></canvas>
<div class="win">
<div class="win-bar"><span class="logo"><span class="us">_</span>freighter.exe</span><span class="ver">{{version}}</span><span class="sp"></span>
<a class="hdr" href="{{report}}" target="_blank" rel="noopener noreferrer" title="Opens a short form on GitHub">report a problem</a>
<button id="quit" title="Stop Freighter">quit</button><span class="win-dots" aria-hidden="true"><i></i><i></i><i></i></span></div>
<main id="view"></main>
<div class="statusbar"><span class="st"><span class="ready-t">Ready</span><span class="busy-t">Working…</span></span>
<span>nothing goes online</span><span class="sp"></span>
<a href="https://unsplash.com/photos/eNjvb3dAtnY" target="_blank" rel="noopener noreferrer">photo: Shai Pal / Unsplash</a></div>
</div>
<script>
"use strict";
const TOKEN = new URLSearchParams(location.search).get("t") || "";
const $view = document.getElementById("view");

/* ---------- small helpers ---------- */
function el(tag, attrs, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (k === "onclick") e.addEventListener("click", v);
    else if (k === "onchange") e.addEventListener("change", v);
    else if (k === "oninput") e.addEventListener("input", v);
    else if (k === "class") e.className = v;
    else if (k === "checked" || k === "disabled" || k === "value") e[k] = v;
    else if (v !== false && v != null) e.setAttribute(k, v === true ? "" : v);
  }
  for (const k of kids.flat()) if (k != null && k !== false) e.append(k instanceof Node ? k : String(k));
  return e;
}
function plural(n, one, many) { return `${Number(n).toLocaleString()} ${n === 1 ? one : (many || one + "s")}`; }
function size(n) {
  const u = ["B", "KB", "MB", "GB", "TB"]; let i = 0; n = Number(n) || 0;
  while (n >= 1024 && i < u.length - 1) { n /= 1024; i++; }
  return (i ? n.toFixed(1) : n.toFixed(0)) + " " + u[i];
}
function baseName(p) { return String(p).split(/[\\/]/).filter(Boolean).pop() || p; }   // "E:\\" stays "E:"
function timeLeft(s) {   // a rough guess, so rounded: "about 12 minutes"
  if (s < 60) return `about ${Math.max(5, Math.round(s / 5) * 5)} seconds`;
  const m = Math.round(s / 60);
  if (m < 60) return `about ${plural(m, "minute")}`;
  const h = Math.floor(m / 60), r = m % 60;
  return `about ${plural(h, "hour")}` + (r ? ` ${plural(r, "minute")}` : "");
}
function when(iso) { try { return new Date(iso).toLocaleString([], {dateStyle: "medium", timeStyle: "short"}); } catch (e) { return iso; } }
async function api(path, body) {
  const r = await fetch(path, {method: body ? "POST" : "GET", cache: "no-store",
    headers: {"X-Freighter-Token": TOKEN, "Content-Type": "application/json"},
    body: body ? JSON.stringify(body) : undefined});
  const data = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(data.error || ("Error " + r.status));
  return data;
}
const store = {   // per-viewer conveniences only (ticked plugins); never needed for anything to work
  get(k, d) { try { return JSON.parse(localStorage.getItem("freighter." + k)) ?? d; } catch (e) { return d; } },
  set(k, v) { try { localStorage.setItem("freighter." + k, JSON.stringify(v)); } catch (e) {} },
};
setInterval(() => api("/api/ping").catch(() => {}), 5000);
document.getElementById("quit").onclick = async () => {
  await api("/api/quit", {}).catch(() => {});
  document.body.replaceChildren(el("main", {}, el("h1", {}, "Freighter has stopped."),
    el("p", {class: "sub"}, "You can close this tab.")));
};

function show(...kids) {   // optional pieces come in as null/false: leave them out (replaceChildren would print "null")
  $view.replaceChildren(...kids.flat().filter(k => k != null && k !== false)); window.scrollTo(0, 0);
}
function backTo(fn, label) { return el("button", {class: "link back", onclick: fn}, "← " + (label || "Back")); }
function steps(names, at) {
  return el("ol", {class: "steps"}, names.map((n, i) => el("li", {class: i < at ? "done" : i === at ? "now" : ""}, n)));
}
function note(kind, title, ...body) { return el("div", {class: "note " + (kind || "")}, el("b", {}, title), ...body); }
function copyButton(text) {
  const b = el("button", {class: "small"}, "Copy");
  b.onclick = async () => { try { await navigator.clipboard.writeText(text); b.textContent = "Copied"; } catch (e) { b.textContent = "Select and copy it"; } };
  return b;
}

/* Runs a job, shows its progress, and calls render(result) when it's done. */
async function runJob(kind, params, head, render, opts) {
  opts = opts || {};
  const bar = el("div", {class: "bar indef"}, el("i"));
  const stage = el("div", {class: "stage"});   // "Step 2 of 4: …" for commands with stages (the rehearsal)
  const label = el("div", {class: "muted"}, "Starting…");
  const log = el("div", {class: "log mono"});
  const cancel = el("button", {}, opts.cancelLabel || "Cancel");
  const extra = el("div");   // what a job shows besides its bar (the receive code)
  const hint = el("div", {class: "muted small"});
  const box = el("div", {class: "panel"}, stage, extra, label, bar, hint, log, opts.noCancel ? null : el("div", {class: "row"}, cancel));
  show(...head, box);
  document.body.classList.add("busy");   // the courier carries crates while this runs
  try { return await watchJob(kind, params, head, render, opts, {bar, stage, label, log, cancel, box, extra, hint}); }
  finally { document.body.classList.remove("busy"); }
}

async function watchJob(kind, params, head, render, opts, ui) {
  const {bar, stage, label, log, cancel, box, extra, hint} = ui;
  const SIZED = ["Copying", "Checking", "Sending", "Receiving", "Moving"];
  let id, first = null;
  try { id = (await api("/api/jobs", Object.assign({kind}, params || {}))).id; }
  catch (e) { label.replaceChildren(el("span", {class: "err"}, e.message)); cancel.remove(); return; }
  cancel.onclick = () => { cancel.disabled = true; cancel.textContent = "Stopping…"; api(`/api/jobs/${id}/cancel`, {}); };
  while (true) {
    await new Promise(r => setTimeout(r, 400));
    let j;
    try { j = await api(`/api/jobs/${id}`); } catch (e) { label.textContent = "Lost contact with Freighter. Is its window still open?"; return; }
    stage.textContent = j.stage ? j.stage.replace(/^(\d+)\/(\d+)\s+/, "Step $1 of $2: ") : "";
    if (j.progress) {
      const p = j.progress, pct = p.total ? Math.min(100, 100 * p.done / p.total) : 0;
      bar.classList.toggle("indef", !p.total);
      bar.firstChild.style.width = pct.toFixed(1) + "%";
      if (opts.progress && extra) opts.progress(p, extra);
      if ((p.label === "Sending" || p.label === "Receiving") && hint) {   // slow Wi-Fi: say a cable helps
        const now = Date.now() / 1000;
        if (!first || p.done < first.done) first = {t: now, done: p.done};
        const rate = (p.done - first.done) / Math.max(1, now - first.t);
        hint.textContent = now - first.t > 20 && rate < 10e6 && p.done < p.total
          ? `About ${size(rate)} a second. A network cable (between the computers, or from each to the router) is much faster than Wi-Fi; plug one in any time.` : "";
      }
      label.textContent = !p.total ? p.label + "…" :
        (SIZED.includes(p.label) ? `${p.label}: ${pct.toFixed(0)}% (${size(p.done)} of ${size(p.total)}` +
          (p.files_total ? `, ${p.files.toLocaleString()} of ${plural(p.files_total, "file")}` : "") + ")" +
          (p.eta != null && p.done < p.total ? ` · ${timeLeft(p.eta)} left` : "") : `${p.label}: ${pct.toFixed(0)}%`);
    } else if (j.log.length) label.textContent = j.log[j.log.length - 1];
    log.textContent = j.log.join("\n");
    if (j.state === "running") continue;
    if (j.state === "done") return render(j.result, id);
    box.replaceChildren(...[el("p", {class: j.state === "cancelled" ? "muted" : "err"},
      j.state === "cancelled" ? (opts.cancelled || "Stopped. Nothing was changed.") : j.error || "Something went wrong."),
      j.crash ? el("p", {class: "muted"}, "Details were saved in ", el("span", {class: "mono"}, j.crash),
        ". Please report it, and drag that file into the form.") : null,
      j.crash ? el("div", {class: "row"},
        el("a", {class: "btn", href: document.querySelector("a.hdr").href, target: "_blank", rel: "noopener noreferrer"}, "Report this problem"),
        el("button", {onclick: () => api(`/api/jobs/${id}/open`, {file: "crash"}).catch(() => {})}, "Show the file")) : null,
      el("div", {class: "row"}, el("button", {onclick: () => opts.retry ? opts.retry() : runJob(kind, params, head, render, opts)}, "Try again"),
        el("button", {onclick: home}, "Home"))].filter(Boolean));
    return;
  }
}

/* ---------- the courier and pixel icons: the same pixel art as the website ---------- */
const PX = {k: "#1b1c20", c: "#2f8cff", C: "#1659c7", s: "#f2c39b", S: "#d79c74", e: "#1b1c20", b: "#eef1f5", B: "#c3cad3",
  p: "#3a3b46", o: "#7a4c22", O: "#c98c4f", L: "#e2ae6e", t: "#f1e4bb"};
const COURIER = ["...kkkkk....", "..kcccccck..", "..kccccccCCk", "..ksssssk...", "..ksssesk...", "..kSssssk...",
  "...kkkkk....", "..kbbbbbk...", ".kbbbbbbbk..", ".kbBbbbbbk..", ".kbbbbbbbk..", "..kpppppk..."];
const COURIER_LEGS = [["..kpk.kpk...", ".kpk...kpk..", ".kkk...kkk.."], ["...kpppk....", "...kp.pk....", "...kk.kk...."]];
const CRATE = ["oooooooo", "oLLttLLo", "oOOttOOo", "oOOttOOo", "oOOttOOo", "oooooooo"];
const KNOB = ["................", ".....kkkkkk.....", "...kkBBBBBBkk...", "..kBBbbbbbbBBk..", "..kBbbbcbbbbBk..",
  ".kBbbbbcbbbbbBk.", ".kBbbbbcbbbbbBk.", ".kBbbbbcbbbbbBk.", ".kBbbbbbbbbbbBk.", ".kBbbbbbbbbbbBk.", "..kBbbbbbbbbBk..",
  "..kBBbbbbbbBBk..", "...kkBBBBBBkk...", ".....kkkkkk.....", "......kkkk......", "....kkkkkkkk...."];

function pixels(c, rows, x, y, flip, scale) {
  const w = rows[0].length, n = scale || 1;
  rows.forEach((row, j) => { for (let i = 0; i < w; i++) {
    const ch = row[i];
    if (ch === ".") continue;
    c.fillStyle = PX[ch];
    c.fillRect((flip ? x + (w - 1 - i) * n : x + i * n), y + j * n, n, n);
  } });
}
function px(c, x, y, w, h, col) { c.fillStyle = col; c.fillRect(x, y, w, h); }
const PIXEL_ICONS = {   // 16x16, Freighter's own drawings
  pc(c) {
    px(c, 1, 1, 14, 10, "#1b1c20"); px(c, 2, 2, 12, 8, "#d8d1bc"); px(c, 3, 3, 10, 6, "#3d86c6"); px(c, 3, 7, 10, 2, "#4c9a3a");
    px(c, 5, 4, 2, 1, "#fff"); px(c, 6, 11, 4, 2, "#b9b19a"); px(c, 2, 13, 12, 2, "#1b1c20"); px(c, 3, 13, 10, 1, "#d8d1bc");
  },
  newpc(c) {
    px(c, 0, 2, 16, 10, "#1b1c20"); px(c, 1, 3, 14, 8, "#3d86c6"); px(c, 1, 3, 14, 2, "#7fb8ff"); px(c, 1, 8, 14, 3, "#4c9a3a");
    px(c, 3, 8, 6, 1, "#62b24a"); px(c, 11, 4, 2, 1, "#fff"); px(c, 7, 12, 2, 2, "#2a2d33"); px(c, 4, 14, 8, 1, "#2a2d33");
  },
  knob(c) { pixels(c, KNOB, 0, 0); },
  crate(c) { pixels(c, CRATE, 0, 2, false, 2); },
};
function iconCanvas(name) {
  const cv = document.createElement("canvas");
  cv.width = 16; cv.height = 16;
  PIXEL_ICONS[name](cv.getContext("2d"));
  return cv;
}

/* The yard at the bottom of the screen: the courier carries crates from the old computer to the new one while
   Freighter works, and stands by when it doesn't. He walks behind the window. */
const yard = (() => {
  const cv = document.getElementById("yard"), S = 4, still = matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!cv || !cv.getContext) return {};
  const c = cv.getContext("2d");
  const st = {x: null, dir: 1, carrying: true, frame: 0, timer: null};   // waits by the new computer, crate in hand
  const spots = () => {
    const w = cv.clientWidth, edge = Math.max(70, w * 0.07);
    return {from: edge, to: w - edge};
  };
  function draw() {
    const dpr = Math.min(2, window.devicePixelRatio || 1), w = cv.clientWidth, h = cv.clientHeight;
    if (cv.width !== Math.round(w * dpr)) { cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr); }
    c.setTransform(dpr, 0, 0, dpr, 0, 0); c.imageSmoothingEnabled = false; c.clearRect(0, 0, w, h);
    const {from, to} = spots(), ground = h - 26, I = 3;
    [[from, "pc", "Old computer"], [to, "newpc", "New computer"]].forEach(([x, name, label]) => {
      c.save(); c.translate(Math.round(x - 8 * I), ground - 16 * I); c.scale(I, I); PIXEL_ICONS[name](c); c.restore();
      c.font = "600 11.5px Inter, -apple-system, Segoe UI, sans-serif"; c.textAlign = "center";
      c.fillStyle = "rgba(0,0,0,.55)"; c.fillText(label, x + 1, ground + 15);
      c.fillStyle = "#fff"; c.fillText(label, x, ground + 14);
    });
    if (st.x == null) st.x = to - 70;
    const moving = !!st.timer, flip = st.dir < 0, x = Math.round(st.x), y = ground - 16 * S;
    pixels(c, COURIER, flip ? x + 4 * S : x, y, flip, S);
    pixels(c, COURIER_LEGS[moving ? st.frame : 1], flip ? x + 4 * S : x, y + 12 * S, flip, S);
    if (st.carrying) { pixels(c, CRATE, flip ? x : x + 7 * S, y + 6 * S, false, S); px(c, (flip ? x + 8 * S : x + 7 * S), y + 9 * S, S, S, PX.s); }
    else px(c, flip ? x + 6 * S : x + 8 * S, y + (8 + (moving ? st.frame : 0)) * S, S, 2 * S, PX.s);
  }
  function step() {
    const {from, to} = spots();
    st.x += st.dir * 7; st.frame = 1 - st.frame;
    if (st.dir > 0 && st.x >= to - 70) { st.carrying = false; st.dir = -1; }      // crate delivered
    if (st.dir < 0 && st.x <= from + 30) { st.carrying = true; st.dir = 1; }      // picks up the next one
    draw();
  }
  function busy(on) {
    if (on && !st.timer && !still) { st.dir = st.carrying ? 1 : -1; st.timer = setInterval(step, 120); }
    if (!on && st.timer) { clearInterval(st.timer); st.timer = null; draw(); }
  }
  new MutationObserver(() => busy(document.body.classList.contains("busy"))).observe(document.body, {attributes: true, attributeFilter: ["class"]});
  addEventListener("resize", draw);
  if (document.fonts) document.fonts.ready.then(draw);
  draw();
  return {draw};
})();

/* ---------- home ---------- */
function home() {
  const ICON = {"old computer": "pc", "new computer": "newpc", "plugins": "knob", "crate": "crate"};
  const card = (name, text, ...actions) => el("div", {class: "card"},
    el("h3", {}, iconCanvas(ICON[name]), el("span", {}, el("b", {}, "_"), name)), el("p", {}, text), el("div", {class: "row"}, ...actions));
  const here = el("div");
  api("/api/home").then(r => here.replaceChildren(...onThisComputer(r))).catch(() => {});
  show(
    el("h1", {}, "Move your studio to a new computer."),
    el("p", {class: "sub"}, "Projects, presets and every sample your projects use. Freighter never changes your original files, and nothing goes online: a Wi-Fi move goes straight to your other computer, encrypted."),
    el("div", {class: "cards"},
      card("old computer", "Send your FL Studio and Ableton folders, projects and the samples they use to the new computer over Wi-Fi, or pack them onto a drive. Or rehearse the whole move here first.",
        el("button", {class: "primary", onclick: () => moveList("send")}, "Send over Wi-Fi"),
        el("button", {onclick: () => moveList("pack")}, "Pack onto a drive"),
        el("button", {onclick: () => moveList("rehearse")}, "Rehearse first")),
      card("new computer", "Receive from the old computer over Wi-Fi, or unpack a bundle from a drive. Everything goes where it belongs and your projects are repaired.",
        el("button", {class: "primary", onclick: receive}, "Receive over Wi-Fi"),
        el("button", {onclick: pickBundle}, "Unpack from a drive"),
        el("button", {onclick: projectHealth}, "Check my projects")),
      card("plugins", "See which plugins your projects need, and which to install first on this computer.",
        el("button", {class: "primary", onclick: readiness}, "Check my plugins"),
        el("button", {onclick: pluginReport}, "Full plugin report")),
      card("crate", "Sort drum kits and sample packs into one library by genre, pack and sound type. Takes no extra space.",
        el("button", {class: "primary", onclick: crateStart}, "Sort my samples"))
    ),
    here,
    updateCheck()
  );
}

/* Never automatic: Freighter only asks GitHub when someone clicks (issue #40). */
function updateCheck() {
  const out = el("span", {});
  const b = el("button", {class: "link"}, "Check for updates");
  b.onclick = async () => {
    b.disabled = true; out.textContent = " Asking GitHub…";
    try {
      const r = await api("/api/update");
      out.replaceChildren(r.error ? el("span", {class: "err"}, " " + r.error)
        : r.newer ? el("span", {}, ` Freighter ${r.latest} is out. `, el("a", {href: r.url, target: "_blank", rel: "noopener noreferrer"}, "Download it"))
        : el("span", {class: "muted"}, !r.latest ? " No releases yet." : r.release_build ? ` You have the newest: ${r.latest}.` : ` The newest release is ${r.latest}.`));
    } catch (e) { out.textContent = " " + e.message; }
    b.disabled = false;
  };
  return el("p", {class: "muted small", style: "margin-top:36px"}, b, out,
    el("span", {class: "muted"}, " · only contacts GitHub when you click · "),
    el("button", {class: "link", onclick: selfCheck}, "Check this copy works"));
}

/* The self-check every build runs, from the app (#85): about a minute, in a stand-in home. */
function selfCheck() {
  runJob("selftest", {}, [backTo(home), el("h1", {}, "Checking this copy of Freighter"),
      el("p", {class: "sub"}, "Its photo and fonts, the app page, and a small move with a plugin in a stand-in folder. Your real files aren't touched.")],
    (r) => show(backTo(home),
      el("h1", {class: r.passed ? "okc" : "err"}, r.passed ? "This copy of Freighter works" : "Something isn't right"),
      r.passed ? el("p", {class: "sub"}, "Every check passed.")
        : note("bad", "Please report it", el("div", {class: "muted"}, "Use Report a problem at the top, and include the lines below.")),
      el("div", {class: "log", style: "max-height:none;margin-top:16px"},
        r.lines.map(l => el("div", {class: l.startsWith("FAIL") ? "err" : ""}, l))),
      el("div", {class: "row actions"}, el("button", {onclick: home}, "Home"))));
}

/* Unpacks that can still be repaired or undone, and rehearsals still taking up space: they outlast the app. */
function onThisComputer(r) {
  const received = r.received || [];
  if (!r.unpacks.length && !r.rehearsals.length && !received.length) return [];
  return [el("h2", {}, "On this computer"), el("ul", {class: "plain"},
    received.map(b => el("li", {},   // arrived over Wi-Fi and not unpacked yet: it takes up space (issue #51)
      el("b", {}, `Received from ${b.host}`),
      el("span", {class: "muted"}, ` · ${size(b.bytes)} · ${b.problems.length ? "not all of it arrived yet" : "ready to unpack"}`),
      el("div", {class: "muted mono small"}, b.path),
      el("div", {class: "row"}, el("button", {class: "small", onclick: () => confirmUnpack(b)}, "Unpack it"),
        el("button", {class: "small", onclick: () => deleteReceived(b)}, "Delete it")))),
    r.unpacks.map(u => el("li", {},
      el("b", {}, `Unpacked from ${u.host}`), el("span", {class: "muted"}, ` · ${when(u.when)} · ${plural(u.files, "file")}`),
      el("div", {class: "row"}, el("button", {class: "small", onclick: repairAgain}, "Repair projects again"),
        el("button", {class: "small", onclick: () => undoUnpack(u.host)}, "Undo this unpack")))),
    r.rehearsals.map(f => el("li", {},
      el("b", {}, "Rehearsal files"), el("span", {class: "muted"}, " · copies from a practice move"),
      el("div", {class: "muted mono small"}, f),
      el("div", {class: "row"}, el("button", {class: "small", onclick: () => deleteRehearsal(f)}, "Delete them")))))];
}

/* ---------- old computer: 1 what moves, 2 pick a drive, 3 pack ---------- */
const OLD_STEPS = ["What moves", "Pick a drive", "Pack"];
const REH_STEPS = ["What moves", "Where", "Rehearse"];
const SEND_STEPS = ["What moves", "Pick the computer", "Send"];
function stepNames(mode) { return mode === "rehearse" ? REH_STEPS : mode === "send" ? SEND_STEPS : OLD_STEPS; }
let move = null;   // {items, total, skip:Set, mode:"pack"|"rehearse", ...}

function moveList(mode, range) {   // range: {since: "2024-03", until: "2026-03"} for a time-range move (issue #76)
  const reh = mode === "rehearse";
  runJob("move_list", range || {}, [backTo(home), steps(stepNames(mode), 0), el("h1", {}, reh ? "Rehearse a move" : "What a move would take"),
    el("p", {class: "sub"}, range ? "Looking for the projects saved in that time, and the kits they use…" : "Looking through your music folders and every project for the files they use…")], (r) => {
    move = Object.assign(r, {skip: new Set(), include: new Set(), mode: mode === "rehearse" || mode === "send" ? mode : "pack", rangeParams: range || null});
    chooseItems();
  });
}

function rangeText(label) { return /^(since|until)/.test(label) ? label : "between " + label.replace(" – ", " and "); }

function rangePanel(r) {
  const now = new Date(), lastYear = now.getFullYear();
  const years = (r.projects && r.projects.years && r.projects.years.length) ? r.projects.years : [lastYear, lastYear];
  const firstYear = Math.min(years[0], lastYear);
  const cur = r.rangeParams || {};
  const pick = (t, fallback) => t ? [Number(t.slice(0, 4)), Number(t.slice(5, 7))] : fallback;
  const [fy, fm] = pick(cur.since, [Math.max(firstYear, lastYear - 2), now.getMonth() + 1]);
  const [ty, tm] = pick(cur.until, [lastYear, now.getMonth() + 1]);
  const names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  const monthSel = (v) => el("select", {"aria-label": "Month"}, names.map((m, i) => el("option", {value: i + 1, selected: i + 1 === v}, m)));
  const yearList = []; for (let y = Math.min(firstYear, fy); y <= Math.max(lastYear, ty); y++) yearList.push(y);
  const yearSel = (v) => el("select", {"aria-label": "Year"}, yearList.map(y => el("option", {value: y, selected: y === v}, y)));
  const fromM = monthSel(fm), fromY = yearSel(fy), toM = monthSel(tm), toY = yearSel(ty);
  const all = el("input", {type: "radio", name: "which", checked: !r.rangeParams});
  const some = el("input", {type: "radio", name: "which", checked: !!r.rangeParams});
  [fromM, fromY, toM, toY].forEach(x => x.addEventListener("change", () => { some.checked = true; }));
  const msg = el("span", {class: "err small"});
  const pad = (n) => String(n).padStart(2, "0");
  const go = el("button", {onclick: () => {
    if (all.checked) return moveList(r.mode, null);
    const since = `${fromY.value}-${pad(fromM.value)}`, until = `${toY.value}-${pad(toM.value)}`;
    if (until < since) { msg.textContent = "The end comes before the start."; return; }
    moveList(r.mode, {since, until});
  }}, "Show this move");
  return el("div", {class: "panel"}, el("b", {}, "Which projects?"),
    el("label", {class: "radio"}, all, " All of them"),
    el("label", {class: "radio"}, some, " Only projects last saved from ", fromM, " ", fromY, " to ", toM, " ", toY),
    el("div", {class: "row"}, go, msg),
    r.range ? el("p", {class: "muted", style: "margin:10px 0 0"},
      `${r.projects.in_range} of ${plural(r.projects.total, "project")} ${r.projects.in_range === 1 ? "was" : "were"} saved ${rangeText(r.range.label)}. ` +
      "The others stay on this computer. Each sample these projects use brings its whole kit, never the folder of other kits above it.") : null);
}

function optional() { return (move.big || []).concat(move.offered || [], move.libraries || []); }   // left out unless ticked
function inside(path, folder) {   // same folder, or inside it ("\\" on Windows, "/" on a Mac)
  return path === folder || path.startsWith(folder.replace(/[\\/]$/, "") + (folder.includes("\\") ? "\\" : "/"));
}
function chosenBytes() {   // what's ticked: the items, plus any big plugin content or library the person chose to take
  const taken = optional().filter(b => move.include.has(b.path));
  return move.items.filter(it => !move.skip.has(it.id) && !taken.some(b => inside(it.path, b.path)))   // a ticked library holds its kits
      .reduce((a, it) => a + it.bytes, 0) + taken.reduce((a, b) => a + b.bytes, 0);
}

function chooseItems() {
  const r = move;
  const totalEl = el("div", {class: "big"});
  const countEl = el("div", {class: "muted"});
  const reh = r.mode === "rehearse", wifi = r.mode === "send";
  const next = el("button", {class: "primary", onclick: reh ? rehearseWhere : wifi ? pickComputer : pickDrive},
    reh ? "Next: where to rehearse" : wifi ? "Next: pick the new computer" : "Next: pick a drive");
  const refresh = () => {
    const chosen = r.items.filter(it => !r.skip.has(it.id)).length + r.include.size;
    totalEl.textContent = size(chosenBytes());
    countEl.textContent = `${plural(chosen, "folder")} of ${r.items.length + optional().length} chosen. ` +
      (reh ? "A rehearsal needs about twice this much free space." : wifi ? "The new computer needs at least this much free space." : "Your drive needs at least this much free space.");
    next.disabled = !chosen;
  };
  const itemRow = (it) => {
    const box = el("input", {type: "checkbox", checked: !r.skip.has(it.id),
      onchange: (e) => { e.target.checked ? r.skip.delete(it.id) : r.skip.add(it.id); refresh(); }});
    return el("tr", {}, el("td", {class: "tick"}, box),
      el("td", {}, el("label", {}, it.label), el("div", {class: "path mono"}, it.path)),
      el("td", {class: "num"}, it.files.toLocaleString()), el("td", {class: "num"}, size(it.bytes)));
  };
  const rows = r.items.filter(it => !it.plugin_files).map(itemRow);
  const pluginRows = r.items.filter(it => it.plugin_files).map(itemRow);   // plugins that are only files (#80)
  const others = r.plugin_install || [];
  const optRow = (b, what) => el("tr", {},
    el("td", {class: "tick"}, el("input", {type: "checkbox", checked: r.include.has(b.path),
      onchange: (e) => { e.target.checked ? r.include.add(b.path) : r.include.delete(b.path); refresh(); }})),
    el("td", {}, el("label", {}, what), el("div", {class: "path mono"}, b.path)),
    el("td", {class: "num"}, ""), el("td", {class: "num"}, size(b.bytes)));
  const bigRows = (r.big || []).map(b => optRow(b, `Plugin content: ${b.label}`));
  const libRows = (r.offered || []).map(b => optRow(b, b.label.replace(/^FL Studio browser folder: /, "Sample library: ")));
  const soundRows = (r.libraries || []).map(b => optRow(b, `${b.name} (${b.maker})`));
  const notes = [];
  if (r.missing_count) notes.push(note("bad",
    `${plural(r.missing_count, "sample")} used by ${plural(r.missing_projects, "project")} ${r.missing_count === 1 ? "is" : "are"} already missing on this computer`,
    el("div", {class: "muted"}, "They can't be moved. If they're on a drive that isn't plugged in, plug it in and start again."),
    el("details", {}, el("summary", {}, "Show them"), el("ul", {}, r.missing.slice(0, 50).map(m => el("li", {class: "mono"}, m))))));
  if (r.cloud.files) notes.push(note("", `${plural(r.cloud.files, "file")} (${size(r.cloud.bytes)}) only ${r.cloud.files === 1 ? "lives" : "live"} in OneDrive's cloud`,
    el("div", {class: "muted"}, "Packing downloads them first, so stay online. To speed it up, right-click the folder in File Explorer and choose \"Always keep on this device\".")));
  if (r.installed) notes.push(note("", `${plural(r.installed, "sample")} ${r.installed === 1 ? "comes" : "come"} with installed programs`,
    el("div", {class: "muted"}, "For example FL Studio's or Ableton's own sounds. Installing those programs on the new computer brings them back.")));
  if (r.left_behind) notes.push(note("", `${plural(r.left_behind, "program or installer", "programs or installers")} will be left behind`,
    el("div", {class: "muted"}, "Reinstall software from its maker. Installers tucked into sample folders are a common way malware spreads.")));
  show(backTo(home), steps(stepNames(r.mode), 0), el("h1", {}, reh ? "What the rehearsal moves" : wifi ? "What to send" : "What a move would take"),
    el("div", {class: "panel"}, totalEl, countEl),
    rangePanel(r),
    reh ? null : el("p", {class: "muted small"}, "First time? ",
      el("button", {class: "link", onclick: () => { r.mode = "rehearse"; chooseItems(); }}, "Rehearse first"),
      ": a practice move on this computer that checks every sample, without changing your files."),
    ...notes,
    el("h2", {}, "What moves"),
    el("p", {class: "muted"}, "Untick anything you don't want to take. Your originals stay on this computer either way."),
    el("table", {}, el("thead", {}, el("tr", {}, el("th", {}), el("th", {}, "What"), el("th", {class: "num"}, "Files"), el("th", {class: "num"}, "Size"))),
      el("tbody", {}, rows)),
    pluginRows.length ? el("h2", {}, "Plugins that come along") : null,
    pluginRows.length ? el("p", {class: "muted"}, "These plugins are just files, so they go back in their plugin folders on the new computer: nothing to download. Your virus scanner checks them before packing, and the new computer checks them again. Some ask for their serial again the first time.") : null,
    pluginRows.length ? el("table", {}, el("tbody", {}, pluginRows)) : null,
    others.length ? el("p", {class: "muted small"}, `${plural(others.length, "other plugin")} install${others.length === 1 ? "s" : ""} from ${others.length === 1 ? "its" : "their"} maker on the new computer, because ${others.length === 1 ? "its" : "their"} app sets up licenses and sounds: ${others.join(", ")}.`) : null,
    (r.plugin_safety || []).length ? el("p", {class: "muted small"}, "Not copied, for safety (install a fresh copy from the maker): " + r.plugin_safety.map(x => `${x.name}: ${x.why}`).join("; ") + ".") : null,
    bigRows.length ? el("h2", {}, "Big plugin content, left out unless you tick it") : null,
    bigRows.length ? el("p", {class: "muted"}, "These are probably sound libraries. They usually come back faster by installing them again from the maker's app (Native Access, Spitfire, Arturia…). Tick one to take it anyway.") : null,
    bigRows.length ? el("table", {}, el("tbody", {}, bigRows)) : null,
    soundRows.length ? el("h2", {}, "Sound libraries, left out unless you tick them") : null,
    soundRows.length ? el("p", {class: "muted"}, "Kontakt, Omnisphere, Spitfire and other libraries your plugins play. They can be big; most makers' apps can also install them again on the new computer. After the move, Freighter shows how to reconnect each one you take.") : null,
    soundRows.length ? el("table", {}, el("tbody", {}, soundRows)) : null,
    libRows.length ? el("h2", {}, "Whole sample libraries, left out with a time range") : null,
    libRows.length ? el("p", {class: "muted"}, "Only the kits your projects use come from these. Tick one to take all of it.") : null,
    libRows.length ? el("table", {}, el("tbody", {}, libRows)) : null,
    el("div", {class: "row actions"}, next));
  refresh();
}

async function pickDrive() {
  const need = chosenBytes();
  const list = el("div", {class: "choices"}, el("p", {class: "muted"}, "Looking for drives…"));
  const other = el("input", {type: "text", class: "mono", placeholder: "Or type a folder, e.g. E:\\ or /Volumes/My Drive"});
  const otherMsg = el("div", {class: "muted small"});
  show(backTo(chooseItems), steps(OLD_STEPS, 1), el("h1", {}, "Pick a drive"),
    el("p", {class: "sub"}, `Plug in the drive you'll carry to the new computer. It needs about ${size(need)} free.`),
    list,
    el("h2", {}, "Somewhere else"),
    el("div", {class: "row"}, other, el("button", {onclick: async () => {
      otherMsg.textContent = "";
      try {
        const f = await api("/api/folder", {path: other.value});
        if (!f.exists) { otherMsg.textContent = "That folder doesn't exist."; return; }
        confirmPack({name: baseName(f.path), path: f.path, free: f.free, fs: f.fs}, need);
      } catch (e) { otherMsg.textContent = e.message; }
    }}, "Use this folder")), otherMsg,
    el("div", {class: "row actions"}, el("button", {onclick: pickDrive}, "Look again")));
  let drives;
  try { drives = (await api("/api/drives")).drives; } catch (e) { list.replaceChildren(el("p", {class: "err"}, e.message)); return; }
  list.replaceChildren(...drives.map(d => {
    const warn = driveWarning(d, need);
    return el("button", {class: "choice" + (warn && warn.block ? " dim" : ""), onclick: () => confirmPack(d, need)},
      el("div", {class: "choice-title"}, d.name),
      el("div", {class: "muted"}, `${size(d.free)} free of ${size(d.total)}` + (d.fs ? ` · ${d.fs.toUpperCase()}` : "")),
      warn ? el("div", {class: warn.block ? "err small" : "warnc small"}, warn.text) : null);
  }));
  if (!drives.length) list.replaceChildren(el("p", {class: "muted"}, "No drives found. Plug one in and choose Look again."));
  else if (!drives.some(d => d.removable !== false)) list.prepend(el("p", {class: "muted", style: "grid-column:1/-1;margin:0"},
    "No external drive found yet. Plug in the drive you'll carry to the new computer, then choose Look again."));
}

/* ---------- Wi-Fi moves (issue #51): the old computer sends, the new one receives ---------- */
async function pickComputer() {
  const need = chosenBytes();
  const list = el("div", {class: "choices"}, el("p", {class: "muted"}, "Looking for the new computer on this network…"));
  const other = el("input", {type: "text", class: "mono", placeholder: "Or type the address it shows, e.g. 192.168.1.20"});
  const otherMsg = el("div", {class: "muted small"});
  let thisOs = null;
  show(backTo(chooseItems), steps(SEND_STEPS, 1), el("h1", {}, "Pick the new computer"),
    el("p", {class: "sub"}, `On the new computer, open Freighter and choose Receive over Wi-Fi. It needs about ${size(need)} free.`),
    list,
    el("h2", {}, "Not listed?"),
    el("p", {class: "muted"}, "Both computers need to be on the same network (not a guest Wi-Fi), with any VPN turned off. Or type the address the new computer shows:"),
    el("div", {class: "row"}, other, el("button", {onclick: () => {
      const a = other.value.trim();
      otherMsg.textContent = "";
      if (!/^[A-Za-z0-9.\-:\[\]%]+$/.test(a)) { otherMsg.textContent = "Type it as the new computer shows it, like 192.168.1.20."; return; }
      enterCode({name: a, address: a, port: null}, thisOs);
    }}, "Use this address")), otherMsg,
    el("div", {class: "row actions"}, el("button", {onclick: pickComputer}, "Look again")));
  let r;
  try { r = await api("/api/peers"); } catch (e) { list.replaceChildren(el("p", {class: "err"}, e.message)); return; }
  thisOs = r.os;
  if (!r.available) { list.replaceChildren(note("bad", "This copy of Freighter can't make Wi-Fi moves", el("div", {class: "muted"}, r.why))); return; }
  const osName = (o) => o === "windows" ? "Windows" : o === "mac" ? "Mac" : "Computer";
  list.replaceChildren(...(r.peers.length ? r.peers.map(p => el("button", {class: "choice", onclick: () => enterCode(p, thisOs)},
      el("div", {class: "choice-title"}, p.name),
      el("div", {class: "muted"}, `${osName(p.os)} · ${p.address}` + (p.version ? ` · Freighter ${p.version}` : "")))) :
    [el("p", {class: "muted"}, "No computer is receiving yet. On the new computer, choose Receive over Wi-Fi and leave that screen open, then choose Look again.")]));
}

function enterCode(p, thisOs) {
  const code = el("input", {type: "text", class: "mono code-in", maxlength: 12, placeholder: "K7QM-4XPA", autocomplete: "off", spellcheck: false});
  const go = el("button", {class: "primary", disabled: true}, "Send");
  const clean = () => code.value.toUpperCase().replace(/[\s\-_.]/g, "").replace(/O/g, "0").replace(/[IL]/g, "1");
  const ok = () => /^[0-9A-HJKMNP-TV-Z]{8}$/.test(clean());
  code.oninput = () => { go.disabled = !ok(); };
  code.onkeydown = (e) => { if (e.key === "Enter" && ok()) send(p, clean(), thisOs); };
  go.onclick = () => send(p, clean(), thisOs);
  const plugins = move.items.filter(it => it.plugin_files && !move.skip.has(it.id)).length;
  show(backTo(pickComputer), steps(SEND_STEPS, 1), el("h1", {}, `Send to ${p.name}`),
    el("div", {class: "panel"},
      el("div", {}, el("b", {}, size(chosenBytes())), " from this computer to ", el("b", {}, p.name)),
      el("div", {class: "muted mono small"}, p.port && p.port !== 47321 ? `${p.address}:${p.port}` : p.address)),
    el("h2", {}, "Type the code the new computer shows"),
    el("div", {class: "row"}, code),
    plugins && p.os && thisOs && p.os !== thisOs ? note("", "Plugins stay here",
      el("div", {class: "muted"}, `The ${plural(plugins, "plugin folder")} you ticked only ${plugins === 1 ? "works" : "work"} on this kind of computer, so ${plugins === 1 ? "it isn't" : "they aren't"} sent. The new computer lists ${plugins === 1 ? "it" : "them"} to install.`)) : null,
    el("p", {class: "muted"}, "The connection is encrypted with this code and goes straight to the new computer, never through the internet. Keep both computers plugged in, with their lids open. If it stops, send again: it carries on where it stopped."),
    el("div", {class: "row actions"}, go));
  code.focus();
}

function send(p, code, thisOs) {
  const to = p.port ? `${p.address}:${p.port}` : p.address;
  runJob("send", Object.assign({to, code, skip: [...move.skip], include: [...move.include]}, move.rangeParams || {}),
    [steps(SEND_STEPS, 2), el("h1", {}, `Sending to ${p.name}`), el("p", {class: "sub"}, "Encrypted, straight to the new computer. Every file is checked as it arrives.")],
    (r) => sent(r),
    {cancelled: "Stopped. Your files are safe; send again and it carries on where it stopped.", retry: () => enterCode(p, thisOs)});
}

function sent(r) {
  show(steps(SEND_STEPS, 3), el("h1", {}, r.errors ? "Sent, with problems" : "Sent"),
    el("div", {class: "panel"}, el("div", {class: "big"}, size(r.bytes)),
      el("div", {class: "muted"}, `${plural(r.files, "file")} in ${plural(r.items, "folder")} arrived on ${r.to}, each checked.`),
      r.plugin_scan ? el("div", {class: "muted small"}, r.plugin_scan) : null),
    r.errors ? note("bad", `${plural(r.errors, "file")} couldn't be sent`,
      el("div", {class: "muted"}, "They're listed in pack-errors.txt on the new computer. Send again to retry; everything else is kept.")) : null,
    r.missing ? note("", `${plural(r.missing, "sample")} ${r.missing === 1 ? "was" : "were"} already missing on this computer`,
      el("div", {class: "muted"}, "Listed in already-missing.txt on the new computer.")) : null,
    r.plugins_other_os ? note("", `${plural(r.plugins_other_os, "plugin folder")} stayed here`,
      el("div", {class: "muted"}, "They only work on this kind of computer. The new computer lists them to install.")) : null,
    (r.plugins_not_copied || []).length ? note("", `${plural(r.plugins_not_copied.length, "plugin")} not copied, for safety`,
      el("div", {class: "muted"}, "Install a fresh copy of each from its maker on the new computer."),
      el("ul", {}, r.plugins_not_copied.map(x => el("li", {}, x)))) : null,
    el("h2", {}, "Next, on the new computer"),
    el("p", {}, "It goes straight to Unpack and repair. One click there, and your projects open with their samples."),
    el("h2", {}, "Before you wipe or sell this computer"),
    el("p", {class: "muted"}, "Free up your plugin licenses so they can move with you:"),
    licenseList(),
    note("", "Keep this computer as it is for now",
      el("div", {class: "muted"}, "Don't wipe or sell it until your projects open and play on the new one. Your files here weren't changed.")),
    el("div", {class: "row actions"}, el("button", {onclick: home}, "Home")));
}

const RECV_STEPS = ["Receive", "Unpack and repair", "Done"];
function receive() {
  const win = navigator.platform.startsWith("Win");
  const tips = el("details", {}, el("summary", {}, "If the old computer can't find this one"),
    el("ul", {},
      el("li", {}, win ? "If Windows asks whether Freighter may use networks, tick Private networks and choose Allow. If your Wi-Fi is set to Public, set it to Private (Settings → Network & internet → Wi-Fi → your network)."
        : "If macOS asks whether Freighter may accept incoming connections, choose Allow."),
      el("li", {}, win ? "Chose Cancel by mistake? Windows then blocks Freighter. Open Windows Security → Firewall & network protection → Allow an app through firewall → Change settings, and tick Private next to freighter."
        : "Chose Deny by mistake? Open System Settings → Network → Firewall → Options, and set freighter to Allow incoming connections."),
      el("li", {}, "Both computers on the same network: not a guest Wi-Fi, and any VPN turned off."),
      el("li", {}, "A security app with its own firewall (Norton, Bitdefender, McAfee…) may need to allow Freighter too."),
      el("li", {}, "Or type this computer's address on the old one (shown above).")));
  runJob("receive", {}, [backTo(home), steps(RECV_STEPS, 0), el("h1", {}, "Receive from the old computer"),
      el("p", {class: "sub"}, "Keep this screen open. On the old computer, choose Send over Wi-Fi, pick this computer and type the code. Keep both computers plugged in, with their lids open."), tips],
    (r) => r.bundle ? confirmUnpack(r.bundle) : home(),
    {cancelLabel: "Stop receiving",
     cancelled: "Stopped receiving. Anything that already arrived is kept: receive again and the old computer carries on where it stopped.",
     progress: (p, box) => {
       if (p.label !== "Waiting for the old computer") { if (box.firstChild) { box.replaceChildren(); delete box.dataset.code; } return; }
       const where = (p.addresses || []).map(a => p.port !== 47321 ? `${a}:${p.port}` : a).join(", ");
       if (box.dataset.code === p.code) return;
       box.dataset.code = p.code;
       box.replaceChildren(el("div", {class: "codebox"},
         el("div", {class: "muted small"}, "Code for the old computer"), el("div", {class: "code"}, p.code),
         el("div", {class: "muted"}, `This computer: ${p.name}` + (where ? ` · ${where}` : ""))));
     }});
}

function driveWarning(d, need) {
  const fs = (d.fs || "").toLowerCase();
  if (d.free < need) return {block: true, text: `Not enough room: needs ${size(need)}.`};
  if (["fat32", "fat", "msdos", "vfat"].includes(fs)) return {block: false, text: "FAT32 can't hold files over 4 GB. Freighter checks before copying; exFAT is better."};
  if (fs === "ntfs" && navigator.platform.startsWith("Mac")) return {block: true, text: "A Mac can only read NTFS drives. Format it as exFAT first."};
  if (d.removable === false) return {block: false, text: "This is the computer's own disk: you'd still need to copy the bundle to a drive."};
  return null;
}

function confirmPack(d, need) {
  const warn = driveWarning(d, need);
  show(backTo(pickDrive), steps(OLD_STEPS, 1), el("h1", {}, "Ready to pack"),
    el("div", {class: "panel"},
      el("div", {}, el("b", {}, size(need)), " from this computer onto ", el("b", {}, d.name)),
      el("div", {class: "muted mono small"}, d.path),
      warn ? el("div", {class: warn.block ? "err" : "warnc"}, warn.text) : null),
    el("p", {class: "muted"}, "Freighter only reads your files here and copies them into a new folder on the drive. You can stop at any time; starting again picks up where it stopped."),
    el("div", {class: "row actions"}, el("button", {class: "primary", onclick: () => pack(d)}, "Pack")));
}

function pack(d) {
  runJob("pack", Object.assign({to: d.path, skip: [...move.skip], include: [...move.include]}, move.rangeParams || {}),
    [steps(OLD_STEPS, 2), el("h1", {}, "Packing"), el("p", {class: "sub"}, `Copying onto ${d.name} and checking every file as it goes.`)],
    (r) => packed(r, d),
    {cancelled: "Stopped. Your files are safe; start packing again and it picks up where it stopped."});
}

function packed(r, d) {
  const notes = [];
  if (r.errors) notes.push(note("bad", `${plural(r.errors, "file")} couldn't be copied`,
    el("div", {class: "muted"}, "They're listed in pack-errors.txt on the drive. Pack again to retry; everything else is kept.")));
  if (r.missing) notes.push(note("", `${plural(r.missing, "sample")} ${r.missing === 1 ? "was" : "were"} already missing on this computer`,
    el("div", {class: "muted"}, "Listed in already-missing.txt on the drive.")));
  show(steps(OLD_STEPS, 3), el("h1", {}, r.errors ? "Packed, with problems" : "Packed"),
    el("div", {class: "panel"}, el("div", {class: "big"}, size(r.bytes)),
      el("div", {class: "muted"}, `${plural(r.files, "file")} in ${plural(r.items, "folder")}, each checked, on ${d.name}.` +
        (r.plugins_copied ? ` That includes ${plural(r.plugins_copied, "plugin")}, so the new computer needs no download for ${r.plugins_copied === 1 ? "it" : "them"}.` : "")),
      r.range ? el("div", {class: "muted"}, `Projects saved ${rangeText(r.range)}: ${r.projects.in_range} of ${r.projects.total}. The others stay on this computer (listed in projects-left-out.txt on the drive).`) : null,
      r.plugin_scan ? el("div", {class: "muted small"}, r.plugin_scan) : null,
      el("div", {class: "muted mono small"}, r.bundle)),
    (r.plugins_not_copied || []).length ? note("", `${plural(r.plugins_not_copied.length, "plugin")} not copied, for safety`,
      el("div", {class: "muted"}, "Install a fresh copy of each from its maker on the new computer."),
      el("ul", {}, r.plugins_not_copied.map(x => el("li", {}, x)))) : null,
    ...notes,
    el("h2", {}, "Check the drive"),
    el("p", {class: "muted"}, "Freighter reads every file back from the drive and compares it with the original, to catch a bad drive or cable while this computer still has your files. For the best check, eject the drive, plug it back in, then:"),
    el("div", {class: "row"}, el("button", {class: "primary", onclick: () => checkDrive(r.bundle, d)}, "Check the drive")),
    el("h2", {}, "Before you wipe or sell this computer"),
    el("p", {class: "muted"}, "Free up your plugin licenses so they can move with you:"),
    licenseList(),
    el("h2", {}, "Before you unplug the drive"),
    el("p", {class: "muted"}, navigator.platform.startsWith("Win")
      ? "Eject it first (the USB icon by the clock, then Eject), so every file is fully written."
      : "Eject it first (the eject button next to it in Finder), so every file is fully written."),
    el("h2", {}, "Next, on the new computer"),
    el("ol", {}, el("li", {}, "Install FL Studio or Ableton, and Freighter."),
      el("li", {}, "Plug in this drive, open Freighter and choose ", el("b", {}, "Unpack from a drive"), "."),
      el("li", {}, "Freighter repairs your projects and shows which plugins to install first.")),
    note("", "Keep this computer as it is for now",
      el("div", {class: "muted"}, "Don't wipe or sell it until your projects open and play on the new one. Your files here weren't changed.")),
    el("div", {class: "row actions"}, el("button", {onclick: home}, "Home")));
}

function checkDrive(bundle, d) {   // issue #77
  runJob("verify", {bundle}, [steps(OLD_STEPS, 3), el("h1", {}, "Checking the drive"),
      el("p", {class: "sub"}, "Reading every file back from the drive and comparing it with the original.")], (r) => {
    const ok = !r.bad_count;
    show(steps(OLD_STEPS, 3), el("h1", {class: ok ? "okc" : "err"}, ok ? "The drive is good" : `${plural(r.bad_count, "copy", "copies")} on the drive ${r.bad_count === 1 ? "was" : "were"} damaged`),
      el("div", {class: "panel"}, el("div", {class: "big"}, `${(r.files - r.bad_count).toLocaleString()} of ${r.files.toLocaleString()}`),
        el("div", {class: "muted"}, ok ? `files read back and match the originals (${size(r.bytes)}). It's safe to take this drive to the new computer.`
          : "files read back and match. The damaged copies were removed from the drive: pack again and Freighter copies just those, then check again.")),
      ok ? null : note("bad", "Damaged or missing", el("ul", {}, r.bad.map(b => el("li", {class: "mono"}, `${b.item}: ${b.file} (${b.problem})`))),
        el("div", {class: "muted"}, "If it keeps happening, try another USB port or cable, or another drive.")),
      el("div", {class: "row actions"}, ok ? null : (move ? el("button", {class: "primary", onclick: () => pack(d)}, "Pack again") : null),
        el("button", {onclick: home}, "Home")));
  }, {cancelled: "Stopped. Nothing on the drive was changed."});
}

function licenseList() {
  const items = ["iLok License Manager (any iLok plugins)", "Waves Central → Licenses", "Native Access (Native Instruments)",
    "Arturia Software Center", "Plugin Alliance Installation Manager", "Any other maker with an activation limit"];
  const done = store.get("licenses", {});
  return el("ul", {class: "checks"}, items.map(t => el("li", {}, el("label", {},
    el("input", {type: "checkbox", checked: !!done[t], onchange: (e) => { done[t] = e.target.checked; store.set("licenses", done); }}), " ", t))));
}

/* ---------- rehearsal: a whole practice move on this computer (the menu's option 3) ---------- */
async function rehearseWhere() {
  const need = 2 * chosenBytes();
  const list = el("div", {class: "choices"}, el("p", {class: "muted"}, "Checking free space…"));
  const other = el("input", {type: "text", class: "mono", placeholder: "Or type a drive or folder, e.g. E:\\ or /Volumes/My Drive"});
  const otherMsg = el("div", {class: "muted small"});
  show(backTo(chooseItems), steps(REH_STEPS, 1), el("h1", {}, "Where to rehearse"),
    el("p", {class: "sub"}, `A rehearsal needs about ${size(need)} free: a bundle plus an unpacked copy. You can delete it in one click afterwards.`),
    list,
    el("h2", {}, "Somewhere else"),
    el("div", {class: "row"}, other, el("button", {onclick: async () => {
      otherMsg.textContent = "";
      try {
        const f = await api("/api/folder", {path: other.value});
        if (!f.exists) { otherMsg.textContent = "That folder doesn't exist."; return; }
        confirmRehearse({name: baseName(f.path), to: f.path, path: f.path, free: f.free}, need);
      } catch (e) { otherMsg.textContent = e.message; }
    }}, "Use this folder")), otherMsg);
  let r;
  try { r = await api("/api/rehearsal"); } catch (e) { list.replaceChildren(el("p", {class: "err"}, e.message)); return; }
  const short = r.free < need;
  list.replaceChildren(el("button", {class: "choice" + (short ? " dim" : ""),
      onclick: () => confirmRehearse({name: "your Music folder", to: null, path: r.default, free: r.free}, need)},
    el("div", {class: "choice-title"}, "In your Music folder"),
    el("div", {class: "muted"}, `${size(r.free)} free`),
    short ? el("div", {class: "err small"}, `Not enough room: needs ${size(need)}. Use a bigger drive, or untick big folders.`) : null,
    el("div", {class: "muted mono small"}, r.default)));
}

function confirmRehearse(w, need) {
  const short = w.free < need;
  show(backTo(rehearseWhere), steps(REH_STEPS, 1), el("h1", {}, "Ready to rehearse"),
    el("div", {class: "panel"},
      el("div", {}, "A practice move of ", el("b", {}, size(need / 2)), " into ", el("b", {}, w.name)),
      el("div", {class: "muted mono small"}, w.path),
      w.to ? el("div", {class: "muted small"}, "Freighter makes a folder called “Freighter Rehearsal” there.") : null,
      short ? el("div", {class: "err"}, `Not enough room: needs about ${size(need)}, and ${size(w.free)} is free.`) : null),
    el("h2", {}, "What happens"),
    el("ol", {},
      el("li", {}, el("b", {}, "Pack: "), "copies everything into a bundle, as if onto your drive."),
      el("li", {}, el("b", {}, "Unpack: "), "into a pretend new computer next to it. Your real folders count as gone, so only the copies can pass."),
      el("li", {}, el("b", {}, "Repair: "), "points the copied projects at the copied samples."),
      el("li", {}, el("b", {}, "Check: "), "reads every copied project and compares each sample with the original, byte for byte.")),
    el("p", {class: "muted"}, "Your real files are only read, never changed. It takes about as long as packing twice, and you can stop at any time."),
    el("div", {class: "row actions"}, el("button", {class: "primary", disabled: short, onclick: () => rehearse(w)}, "Rehearse")));
}

function rehearse(w) {
  runJob("rehearse", Object.assign({to: w.to, skip: [...move.skip], include: [...move.include]}, move.rangeParams || {}),
    [steps(REH_STEPS, 2), el("h1", {}, "Rehearsing"),
      el("p", {class: "sub"}, "Packing, unpacking into a pretend new computer, repairing, then checking every sample. Your real files are only read.")],
    rehearsed, {cancelled: "Stopped. Your real files weren't touched. You can delete the rehearsal's files from the home screen."});
}

function rehearsed(r, id) {
  const t = r.totals, checked = t.kept + t.lost;
  const list = (items, total) => el("details", {}, el("summary", {}, "Show them"),
    el("ul", {}, items.map(x => el("li", {class: "mono"}, x))),
    total > items.length ? el("div", {class: "muted small"}, `…and ${(total - items.length).toLocaleString()} more in the report.`) : null);
  const parts = [steps(REH_STEPS, 3),
    el("h1", {class: r.passed ? "okc" : "err"}, r.passed ? "Passed: every sample survived the move" : `Failed: ${plural(t.lost, "sample")} lost in the move`),
    el("div", {class: "panel"}, el("div", {class: "big"}, `${t.kept.toLocaleString()} of ${checked.toLocaleString()}`),
      el("div", {class: "muted"}, `samples that worked before the move still work after it, checked byte for byte, across ${plural(t.projects, "project")}.` +
        (r.plugins ? ` ${plural(r.plugins, "plugin")} went into ${r.plugins === 1 ? "its plugin folder" : "their plugin folders"} too (inside the rehearsal).` : "")))];
  if (t.lost) parts.push(note("bad", `${plural(t.lost, "sample")} lost`,
    el("div", {class: "muted"}, "Please don't do your real move yet. ",
      el("a", {href: "https://github.com/chasubowl-creator/freighter/issues/new", target: "_blank", rel: "noopener"}, "Report a problem"),
      " and attach the report, so it can be fixed first."), list(r.lost, t.lost)));
  if (t.already) parts.push(note("", `${plural(t.already, "sample")} ${t.already === 1 ? "was" : "were"} already missing before the move`,
    el("div", {class: "muted"}, "Not something the move did. Fix them on this computer first, for example by plugging in the drive they were on."),
    list(r.already, t.already)));
  if (t.unchecked) parts.push(note("", `${plural(t.unchecked, "file")} couldn't be checked automatically`,
    el("div", {class: "muted"}, r.old_live === t.unchecked
      ? "They're Ableton racks and clips saved by Live 10 or older. Most came with sample packs and point at their maker's own library. Freighter checks sets that old, but not racks: open your own ones in Live after the real move."
      : "For example Ableton projects saved by Live 10 or older. Open them after the real move to check them."),
    list(r.unchecked, t.unchecked)));
  parts.push(el("div", {class: "row"}, el("button", {onclick: () => api(`/api/jobs/${id}/open`, {file: "report"}).catch(() => {})}, "Open the full report"),
      el("span", {class: "muted mono small"}, r.report)),
    el("h2", {}, "Clean up"),
    el("p", {class: "muted"}, "The rehearsal's files are copies, so deleting them is safe."),
    el("div", {class: "row"}, el("button", {onclick: () => deleteRehearsal(r.folder)}, "Delete the rehearsal files"),
      el("span", {class: "muted mono small"}, r.folder)),
    el("div", {class: "row actions"},
      r.passed ? el("button", {class: "primary", onclick: () => { move.mode = "pack"; chooseItems(); }}, "Pack for real") : null,
      el("button", {onclick: home}, "Home")));
  show(...parts);
}

function deleteRehearsal(folder) {
  if (!confirm(`Delete the rehearsal files in ${folder}? They're copies: your real files aren't touched.`)) return;
  runJob("rehearse_cleanup", {folder}, [el("h1", {}, "Deleting the rehearsal files")], (r) =>
    show(backTo(home), el("h1", {}, "Rehearsal files deleted"),
      el("div", {class: "panel"}, el("div", {class: "big"}, size(r.freed)), el("div", {class: "muted"}, "freed. Your real files weren't touched.")),
      el("div", {class: "row actions"}, el("button", {onclick: home}, "Home"))),
    {noCancel: true});
}

function deleteReceived(b) {
  if (!confirm(`Delete what arrived from ${b.host} (${size(b.bytes)})? Nothing has been unpacked from it, and the old computer still has everything.`)) return;
  runJob("received_cleanup", {bundle: b.path}, [el("h1", {}, "Deleting what arrived")], (r) =>
    show(backTo(home), el("h1", {}, "Deleted"),
      el("div", {class: "panel"}, el("div", {class: "big"}, size(r.freed)), el("div", {class: "muted"}, `freed. To move from ${b.host} later, send again.`)),
      el("div", {class: "row actions"}, el("button", {onclick: home}, "Home"))),
    {noCancel: true});
}

/* ---------- new computer: 1 pick bundle, 2 unpack and repair, 3 results ---------- */
const NEW_STEPS = ["Pick the bundle", "Unpack and repair", "Done"];

async function pickBundle() {
  const list = el("div", {class: "choices"}, el("p", {class: "muted"}, "Looking for Freighter bundles on your drives…"));
  const other = el("input", {type: "text", class: "mono", placeholder: "Or type where the bundle is, e.g. E:\\ or /Volumes/My Drive"});
  const otherMsg = el("div", {class: "muted small"});
  show(backTo(home), steps(NEW_STEPS, 0), el("h1", {}, "Pick the bundle"),
    el("p", {class: "sub"}, "Plug in the drive you packed onto. Freighter looks for Freighter-… folders on it."),
    list,
    el("h2", {}, "Somewhere else"),
    el("div", {class: "row"}, other, el("button", {onclick: async () => {
      otherMsg.textContent = "";
      try {
        const f = await api("/api/folder", {path: other.value});
        if (!f.exists) { otherMsg.textContent = "That folder doesn't exist."; return; }
        if (!f.bundles.length) { otherMsg.textContent = "No Freighter bundle there."; return; }
        f.bundles.length === 1 ? confirmUnpack(f.bundles[0]) : list.replaceChildren(...f.bundles.map(bundleChoice));
      } catch (e) { otherMsg.textContent = e.message; }
    }}, "Look there")), otherMsg,
    el("div", {class: "row actions"}, el("button", {onclick: pickBundle}, "Look again")));
  let drives;
  try { drives = (await api("/api/drives")).drives; } catch (e) { list.replaceChildren(el("p", {class: "err"}, e.message)); return; }
  const bundles = drives.flatMap(d => d.bundles);
  list.replaceChildren(...(bundles.length ? bundles.map(bundleChoice) :
    [el("p", {class: "muted"}, "No bundle found yet. Plug in the drive and choose Look again, or type where it is below.")]));
}

function bundleChoice(b) {
  return el("button", {class: "choice", onclick: () => confirmUnpack(b)},
    el("div", {class: "choice-title"}, `From ${b.host}`),
    el("div", {class: "muted"}, `Packed ${when(b.created)} · ${plural(b.items, "folder")}` + (b.bytes ? ` · ${size(b.bytes)}` : "")),
    b.range ? el("div", {class: "muted small"}, `Projects saved ${rangeText(b.range)}`) : null,
    b.problems.length ? el("div", {class: "err small"}, "Not finished packing") : el("div", {class: "okc small"}, "Complete"),
    el("div", {class: "muted mono small"}, b.path));
}

function confirmUnpack(b) {
  let together = false, anyway = false;
  const where = el("div", {}, el("p", {class: "muted"}, "Working out where everything goes…"));
  const preview = async () => {
    try {
      const r = await api("/api/unpack-preview", {bundle: b.path, keep_together: together, move: !!b.received});
      where.replaceChildren(el("table", {}, el("thead", {}, el("tr", {}, el("th", {}, "What"), el("th", {class: "num"}, "Size"), el("th", {}, "Goes to"))),
        el("tbody", {}, r.plan.map(x => el("tr", {}, el("td", {}, x.label), el("td", {class: "num"}, x.files || !x.note ? size(x.bytes) : ""),
          el("td", {}, el("div", {class: "mono path"}, x.dest), x.note ? el("div", {class: "muted small"}, x.note) : null))))));
    } catch (e) { where.replaceChildren(el("p", {class: "err"}, e.message)); }
  };
  const go = el("button", {class: "primary", disabled: !!b.problems.length, onclick: () => unpack(b, together, anyway)}, "Unpack and repair");
  const parts = [backTo(b.received ? home : pickBundle), steps(b.received ? RECV_STEPS : NEW_STEPS, b.received ? 1 : 0), el("h1", {}, `Unpack from ${b.host}`),
    b.received ? el("p", {class: "sub"}, "Everything arrived over Wi-Fi and was checked. Unpacking moves it into place, so it takes no extra space.") : null,
    b.range ? el("p", {class: "sub"}, `The projects saved ${rangeText(b.range)}, with the kits they use.`) : null,
    el("div", {class: "muted mono small"}, b.path)];
  if (b.problems.length) parts.push(note("bad", "This bundle isn't finished",
    el("ul", {}, b.problems.map(p => el("li", {}, p))),
    el("div", {class: "muted"}, b.received ? "Best: on the old computer, send again; it carries on where it stopped."
      : "Best: on the old computer, start packing onto this drive again; it picks up where it stopped."),
    el("label", {}, el("input", {type: "checkbox", onchange: (e) => { anyway = e.target.checked; go.disabled = !anyway; }}),
      " The old computer is gone: unpack what's there anyway")));
  if (b.same_os) parts.push(el("div", {class: "panel"},
    el("b", {}, "Where should the folders go?"),
    el("label", {class: "radio"}, el("input", {type: "radio", name: "where", checked: true, onchange: () => { together = false; preview(); }}),
      " Back where they were on the old computer ", el("span", {class: "muted"}, "(recommended: your DAW and plugins find everything where they expect it)")),
    el("label", {class: "radio"}, el("input", {type: "radio", name: "where", onchange: () => { together = true; preview(); }}),
      " All together in Music/Freighter")));
  else parts.push(el("p", {class: "muted"}, "This bundle comes from a different kind of computer, so your FL Studio and Ableton folders go where this computer expects them and everything else into Music/Freighter, then your projects are repaired to match."));
  parts.push(el("h2", {}, "Where everything will go"), where,
    el("p", {class: "muted"}, "Nothing already on this computer is overwritten: a different file with the same name is kept, and the moved one saved next to it. You can undo the whole unpack afterwards."),
    el("div", {class: "row actions"}, go));
  show(...parts);
  preview();
}

function unpack(b, together, anyway) {
  runJob("unpack", {bundle: b.path, keep_together: together, anyway, move: !!b.received},
    [steps(b.received ? RECV_STEPS : NEW_STEPS, 1), el("h1", {}, "Unpacking"), el("p", {class: "sub"}, b.received
      ? "Moving every file into place (no second copy), then repairing your projects."
      : "Copying every file into place, checking it against the original, then repairing your projects.")],
    unpacked, {cancelled: "Stopped. Start unpacking again and it skips what's already in place."});
}

function repairSummary(rep) {
  const parts = [];
  if (rep.fl_open) parts.push(note("bad", "FL Studio is open, so FL projects weren't changed",
    el("div", {class: "muted"}, "Close FL Studio, then repair again."),
    el("div", {class: "row"}, el("button", {onclick: repairAgain}, "Repair again"))));
  parts.push(el("div", {class: "panel"},
    el("div", {class: "big"}, plural(rep.repaired, "project")),
    el("div", {class: "muted"}, `repaired: ${plural(rep.samples_fixed, "sample")} now ` +
      (rep.samples_fixed === 1 ? "points to its moved copy. " : "point to their moved copies. ") +
      `${plural(rep.in_place, "sample")} ${rep.in_place === 1 ? "was" : "were"} already in place. Originals are kept in "Freighter backup" folders.`)));
  if (rep.missing_count) parts.push(note("bad", `${plural(rep.missing_count, "sample")} still missing`,
    el("div", {class: "muted"}, "Usually samples that were already missing on the old computer."),
    el("details", {}, el("summary", {}, "Show them"), el("ul", {}, rep.missing.map(m => el("li", {class: "mono"}, m))))));
  if (rep.old_format.length) parts.push(note("", `${plural(rep.old_format.length, "Ableton project")} from Live 10 or older`,
    el("div", {class: "muted"}, "Freighter can't rewrite these yet. Open each in Live, then File → Manage Files → Locate, and point it at the moved samples.")));
  if (rep.damaged.length) parts.push(note("", `${plural(rep.damaged.length, "project")} looked damaged and ${rep.damaged.length === 1 ? "was" : "were"} left unchanged`,
    el("div", {class: "muted"}, "Often an autosave caught mid-save."),
    el("ul", {}, rep.damaged.map(m => el("li", {class: "mono"}, m)))));
  return parts;
}

function unpacked(r) {
  const u = r.unpack || {};
  const rows = (u.entries || []).map(e => el("tr", {}, el("td", {}, e.label, el("div", {class: "path mono"}, "from " + e.old)),
    el("td", {class: "mono path"}, e.new)));
  const parts = [steps(NEW_STEPS, 2), el("h1", {}, (u.problems || []).length || (u.bad || []).length ? "Unpacked, with problems" : "Everything is in place"),
    u.range ? el("p", {class: "sub"}, `The projects saved ${rangeText(u.range)}, with the kits they use.`) : null];
  if ((u.problems || []).length) parts.push(note("bad", "The bundle wasn't complete", el("ul", {}, u.problems.map(p => el("li", {}, p)))));
  if ((u.bad || []).length) parts.push(note("bad", `${plural(u.bad.length, "file")} had a problem`,
    u.blocked_hint ? el("div", {}, u.blocked_hint) : null, el("ul", {}, u.bad.map(p => el("li", {class: "mono"}, p)))));
  parts.push(...repairSummary(r.repair));
  if ((u.fl_search || []).length) parts.push(el("h2", {}, "Add these in FL Studio"),
    el("p", {class: "muted"}, "FL keeps its settings per computer. In FL Studio, open Options → File settings and add each folder under Browser extra search folders:"),
    el("ul", {class: "plain"}, u.fl_search.map(p => el("li", {class: "row"}, el("span", {class: "mono"}, p), copyButton(p)))));
  if ((u.plugin_data || []).length) parts.push(el("h2", {}, "Your plugin presets"),
    el("p", {class: "muted"}, u.cross_os
      ? "Plugins look for presets in their own folders on this computer. Open each plugin's preset browser and import them from here, or copy them into its preset folder:"
      : "They went back where they were, so your plugins find them once they're installed:"),
    el("ul", {class: "plain"}, u.plugin_data.map(p => el("li", {class: "row"},
      el("span", {}, p.label.replace(/^Plugin presets and data: /, "")), el("span", {class: "mono small muted"}, p.new),
      u.cross_os ? copyButton(p.new) : null))));
  const pl = u.plugins || {placed: [], waiting: [], already: [], other_os: [], flagged: [], asks: []};
  const plugNames = (list) => list.flatMap(x => x.names);
  if (pl.placed.length) parts.push(el("h2", {}, "Plugins copied over"),
    el("p", {class: "muted"}, `${plural(plugNames(pl.placed).length, "plugin")} went back in ${pl.placed.length === 1 ? "its plugin folder" : "their plugin folders"}, with nothing to download. Let your DAW find them: in FL Studio, Options → Manage plugins → Find installed plugins; in Ableton Live, Settings → Plug-Ins → Rescan. If one asks for its serial or to sign in, enter it again; if one won't load, install it from its maker.`),
    el("ul", {class: "plain"}, pl.placed.map(x => el("li", {class: "row"}, el("span", {}, x.names.join(", ")), el("span", {class: "mono small muted"}, x.where)))));
  if (pl.waiting.length) parts.push(note("warn", `${plural(plugNames(pl.waiting).length, "plugin")} waiting to go in a plugin folder`,
    el("div", {class: "muted"}, pl.declined
      ? "Windows didn't get permission to put them in Program Files. Unpack again and choose Yes when Windows asks."
      : pl.waiting.some(x => x.final) ? "Freighter couldn't put them in their plugin folders. Copy each one into the folder it belongs in, or install them from each maker."
      : "This computer has no such plugin folder. Add the folder below to your DAW's plugin folders (FL Studio: Options → Manage plugins → Plugin search paths), or install them from each maker."),
    el("ul", {class: "plain"}, pl.waiting.map(x => el("li", {class: "row"}, el("span", {}, x.names.join(", ")), el("span", {class: "mono small muted"}, x.where), copyButton(x.where))))));
  if ((pl.asks || []).length) parts.push(note("", `macOS checks ${plural(pl.asks.length, "plugin")} the first time your DAW loads ${pl.asks.length === 1 ? "it" : "them"}`,
    el("div", {class: "muted"}, "Apple hasn't checked these before, so macOS scans each one for malware first. When it says it can't open one, go to System Settings → Privacy & Security and click Open Anyway (once for each)."),
    el("ul", {}, pl.asks.map(n => el("li", {}, n)))));
  if ((pl.flagged || []).length) parts.push(note("", `${plural(plugNames(pl.flagged).length, "plugin")} not copied, for safety`,
    el("div", {class: "muted"}, "This computer's virus scanner flagged them, so they never reached a plugin folder. Install a fresh copy of each from its maker."),
    el("ul", {}, pl.flagged.map(x => el("li", {}, `${x.names.join(", ")} (${x.threat})`)))));
  if (pl.scan && (pl.placed.length || (pl.flagged || []).length) && !((pl.asks || []).length && pl.scan.startsWith("macOS"))) parts.push(el("p", {class: "muted small"}, pl.scan));
  if (pl.already.length) parts.push(el("p", {class: "muted small"}, `Already installed here, so they weren't copied (yours were kept): ${plugNames(pl.already).join(", ")}.`));
  if ((pl.other_os || []).length) parts.push(el("p", {class: "muted small"}, `Plugins from the old computer that only run on ${u.source_os === "windows" ? "Windows" : "a Mac"}, so they weren't copied: ${pl.other_os.join(", ")}. Install their versions for this computer from each maker.`));
  const moved = (u.libraries || []).filter(l => l.moved), notMoved = (u.libraries || []).filter(l => !l.moved);
  if (moved.length) parts.push(el("h2", {}, "Reconnect your sound libraries"),
    el("p", {class: "muted"}, "Each maker's app needs to be told where a library is now. Install the maker's app first, then:"),
    el("ul", {class: "plain"}, moved.map(l => el("li", {},
      el("b", {}, l.name), el("span", {class: "muted"}, ` · ${l.maker}`),
      el("div", {class: "row"}, el("span", {class: "mono small muted"}, l.new), copyButton(l.new)),
      el("ol", {class: "small"}, l.steps.map(st => el("li", {}, st)))))));
  if (notMoved.length) parts.push(el("h2", {}, "Sound libraries to install again"),
    el("p", {class: "muted"}, "These stayed on the old computer. Install them from each maker's app:"),
    el("ul", {class: "plain"}, notMoved.map(l => el("li", {}, el("b", {}, l.name), el("span", {class: "muted"}, ` · ${l.maker} · ${l.steps[0]}`)))));
  (u.notes || []).forEach(n => parts.push(note("", "From the old computer", el("div", {class: "muted"}, n))));
  parts.push(el("h2", {}, "Where everything went"),
    u.back_in_place ? el("p", {class: "muted"}, "Same kind of computer, so your folders went back to the same places as on the old one.") : null,
    el("table", {}, el("thead", {}, el("tr", {}, el("th", {}, "What"), el("th", {}, "Now here"))), el("tbody", {}, rows)),
    el("p", {class: "muted small"}, "The full list is in ", el("span", {class: "mono"}, u.report || "unpack-report.txt"), "."),
    el("h2", {}, "Next: plugins"),
    el("p", {class: "muted"}, pl.placed.length ? "The rest install from each maker. See which ones your projects still need, most useful first." : "Plugins are installed from each maker. See which ones your projects need, most useful first."),
    el("div", {class: "row actions"}, el("button", {class: "primary", onclick: projectHealth}, "Check my projects"),
      el("button", {onclick: readiness}, "Check my plugins"), el("button", {onclick: home}, "Home")),
    el("h2", {}, "Changed your mind?"),
    el("p", {class: "muted"}, "Undo removes everything this unpack created and puts repaired projects back as they were. Files you've changed since are kept."),
    el("div", {class: "row"}, el("button", {onclick: () => undoUnpack(u.source_host)}, "Undo this unpack")));
  show(...parts);
}

function undoUnpack(host) {
  if (!confirm(`Remove everything the unpack from ${host} created, and put repaired projects back as they were?`)) return;
  runJob("undo", {host}, [el("h1", {}, "Undoing the unpack")], (r) =>
    show(backTo(home), el("h1", {}, "Undone"),
      el("div", {class: "panel"}, el("div", {class: "big"}, plural(r.removed, "file")),
        el("div", {class: "muted"}, `removed, and ${plural(r.restored, "project")} put back as ${r.restored === 1 ? "it was" : "they were"}.`)),
      r.kept.length ? note("", `Kept ${plural(r.kept.length, "file")} that changed since the unpack`,
        el("div", {class: "muted"}, "They're your work now, so Freighter left them alone."),
        el("details", {}, el("summary", {}, "Show them"), el("ul", {}, r.kept.map(k => el("li", {class: "mono"}, k))))) : null,
      (r.need_admin || []).length ? note("warn", `${plural(r.need_admin.length, "plugin file")} still in Program Files`,
        el("div", {class: "muted"}, "Windows didn't get permission to remove them. Undo again and choose Yes, or delete them yourself."),
        el("ul", {}, r.need_admin.map(k => el("li", {class: "mono"}, k)))) : null,
      el("div", {class: "row actions"}, el("button", {onclick: home}, "Home"))),
    {noCancel: true});
}

function repairAgain() {
  runJob("repair", {}, [backTo(home), el("h1", {}, "Repairing projects")], (rep) =>
    show(backTo(home), el("h1", {}, "Projects repaired"), ...repairSummary(rep),
      el("div", {class: "row actions"}, el("button", {class: "primary", onclick: readiness}, "Check my plugins"))));
}

/* ---------- project health: did the move work? (issue #78) ---------- */
function projectHealth() {
  runJob("health", {}, [backTo(home), el("h1", {}, "Your projects"),
      el("p", {class: "sub"}, "Checking every project's samples and plugins…")], (h) => {
    const bad = h.projects.filter(e => e.status === "attention" || e.status === "unreadable");
    const ready = h.projects.filter(e => e.status === "ready"), old = h.projects.filter(e => e.status === "unchecked");
    const row = (e) => el("li", {},
      el("b", {}, e.name), e.daw ? el("span", {class: "muted"}, ` · ${e.daw}${e.version ? " " + e.version : ""}`) : null,
      el("div", {class: "muted mono small"}, e.path),
      e.status === "unreadable" ? el("div", {class: "err small"}, "Couldn't be read. It may be damaged; open it in your DAW to check.") : null,
      e.missing_count ? el("details", {}, el("summary", {class: "err small"}, `${plural(e.missing_count, "sample")} missing`),
        el("ul", {class: "small"}, e.missing_samples.map(m => el("li", {class: "mono"}, m)))) : null,
      e.plugins_needed.length ? el("div", {class: "warnc small"}, "Needs: " + e.plugins_needed.join(", ")) : null);
    const allGood = !bad.length;
    show(backTo(home), el("h1", {class: allGood && h.total ? "okc" : ""}, !h.total ? "No projects found yet"
        : allGood ? `All ${plural(h.total, "project")} are ready` : `${h.ready} of ${plural(h.total, "project")} are ready`),
      el("p", {class: "sub"}, "Ready means every sample was found and every plugin is installed."),
      bad.length ? el("h2", {}, "Need attention") : null,
      bad.length ? el("ul", {class: "plain"}, bad.map(row)) : null,
      bad.some(e => e.missing_count) ? el("p", {class: "muted"}, "Missing samples: if you unpacked a bundle, try ",
        el("button", {class: "link", onclick: repairAgain}, "repairing projects again"), " (close FL Studio first). Samples that were already missing on the old computer can't come back this way.") : null,
      bad.some(e => e.plugins_needed.length) ? el("p", {class: "muted"}, "Plugins: ", el("button", {class: "link", onclick: readiness}, "see which to install first"), ".") : null,
      ready.length ? el("details", {}, el("summary", {}, `Show the ${plural(ready.length, "ready project")}`), el("ul", {class: "plain"}, ready.map(row))) : null,
      old.length ? el("p", {class: "muted small"}, `${plural(old.length, "Ableton set")} saved by Live 10 or older can't be checked automatically (often demo sets that came with sample packs). Open your own ones in Live to check them.`) : null,
      el("div", {class: "row actions"}, el("button", {onclick: projectHealth}, "Check again"), el("button", {onclick: home}, "Home")));
  });
}

/* ---------- plugins to install (issue #82) ---------- */
const TYPE_HUE = {Synth: "#b07cff", Sampler: "#5ad1ff", Drums: "#ff7a59", Bass: "#f08a24", Keys: "#ffd166",
  Orchestral: "#c9a46b", Guitar: "#ef6f6c", Vocal: "#ff6ad5", Mixing: "#3ec1d3", Mastering: "#4cc38a",
  Reverb: "#6c8cff", Delay: "#8fd16a", Effect: "#9aa4b2"};
const ROWS_SHOWN = 5;
let pi = null;   // the page's state: the job's answer, which card is open, what's unfolded

function readiness() {
  runJob("readiness", {}, [backTo(home), el("h1", {}, "Plugins to install"),
    el("p", {class: "sub"}, "Reading your projects and the old computer's plugin list, then checking what's installed here. Plugins are never loaded or run.")],
    (r) => {
      pi = {r, open: null, more: new Set(), showRemoved: false, extra: null};
      const first = r.brands.find(b => b.plugins.some(p => piState(p) === "todo"));
      pi.open = first ? first.id : null;
      renderPlugins(true);
    });
}

function piState(p) {
  const c = pi.r.checklist;
  return c.removed[p.key] ? "removed" : (p.found || c.done[p.key]) ? "done" : "todo";
}

async function piSet(p, state) {
  try { pi.r.checklist = await api("/api/checklist", {key: p.key, state}); } catch (e) { return; }
  renderPlugins();
}

function piToggle(card, id) {   // one card open at a time, animated in place
  const opening = !card.classList.contains("open");
  document.querySelectorAll(".brand.open").forEach(c => { c.classList.remove("open"); c.querySelector(".bh").setAttribute("aria-expanded", "false"); });
  if (opening) { card.classList.add("open"); card.querySelector(".bh").setAttribute("aria-expanded", "true"); }
  pi.open = opening ? id : null;
}

function piRow(p, b) {
  const st = piState(p), old = pi.r.mode === "old";
  const hue = TYPE_HUE[p.type];
  const meta = el("div", {class: "meta"},
    hue ? el("span", {class: "chip", style: `--h:${hue}`}, p.type) : null,
    el("span", {}, p.all ? "Every plugin your licenses cover" : p.used_in ? `Used in ${plural(p.used_in, "project")}` : "Not in your projects"),
    !b.app && p.maker ? el("span", {}, p.maker) : null,
    p.found ? el("span", {class: "found"}, "Found on this computer") : null,
    p.why ? el("span", {class: "why"}, "Not copied, for safety: " + p.why) : null);
  const tick = old ? el("span") : el("button", {class: "tickc" + (st === "done" ? " on" : ""), disabled: p.found,
    "aria-label": p.found ? `${p.name} is installed` : st === "done" ? `Untick ${p.name}` : `Tick off ${p.name}`,
    title: p.found ? "Found on this computer" : st === "done" ? "Untick" : "Tick it off once it's installed",
    onclick: () => piSet(p, st === "done" ? "todo" : "done")});
  const acts = el("div", {class: "pa"},
    el("a", {href: p.link, target: "_blank", rel: "noopener noreferrer"}, (p.all ? b.app : b.app ? "Product page" : "Maker's site") + " ↗"),
    old ? null : st === "removed" ? el("button", {onclick: () => piSet(p, "todo")}, "Put back")
      : p.found ? null : el("button", {title: "Take it off this list", onclick: () => piSet(p, "removed")}, "Not needed"));
  return el("div", {class: "prow" + (st === "done" ? " done" : "") + (st === "removed" ? " gone" : "")},
    tick, el("div", {}, el("div", {class: "pname"}, p.name), meta), acts);
}

function piCard(b, opts) {
  opts = opts || {};
  const old = pi.r.mode === "old";
  const items = b.plugins.filter(p => pi.showRemoved || piState(p) !== "removed");
  const todo = items.filter(p => piState(p) === "todo").length, done = items.filter(p => piState(p) === "done").length;
  const open = opts.open || pi.open === b.id;
  const card = el("section", {class: "brand" + (open ? " open" : ""), style: `--c:${b.color}`});
  const shown = pi.more.has(b.id) ? items : items.slice(0, ROWS_SHOWN);
  const how = b.steps ? el("ol", {class: "how"}, b.steps.map((s, i) => el("li", {},
      i === 0 ? el("a", {href: b.url, target: "_blank", rel: "noopener noreferrer"}, s + " ↗") : s)))
    : el("p", {class: "tip"}, "Each plugin links to its maker's website, or to a web search when Freighter doesn't know the maker.");
  const pill = opts.info ? null : old ? el("span", {class: "pill"}, plural(items.length, "plugin"))
    : todo ? el("span", {class: "pill"}, `${todo} to install`) : el("span", {class: "pill ok"}, "All done");
  card.append(...[
    el("button", {class: "bh", "aria-expanded": String(open), onclick: () => piToggle(card, b.id)},
      el("span", {class: "tile"}, b.initials),
      el("span", {}, el("div", {class: "bn"}, b.name), el("div", {class: "bs"}, b.app ? `via ${b.app.replace(/^(your|the) /, "")}` : "From each maker's website")),
      pill || el("span"), el("span", {class: "chev"}, "›")),
    old || opts.info ? null : el("div", {class: "bp"}, el("i", {style: `width:${items.length ? Math.round(100 * done / items.length) : 0}%`})),
    el("div", {class: "bb"}, el("div", {}, el("div", {class: "bi"},
      how, b.tip ? el("p", {class: "tip"}, b.tip) : null,
      opts.info ? el("p", {class: "tip"}, el("a", {href: b.products, target: "_blank", rel: "noopener noreferrer", style: "color:var(--blue)"}, `${b.name}'s plugins ↗`)) : null,
      ...shown.map(p => piRow(p, b)),
      items.length > shown.length ? el("button", {class: "more", onclick: () => { pi.more.add(b.id); renderPlugins(); }},
        `Show ${items.length - shown.length} more`) : null)))].filter(Boolean));   // append() would print a null
  return card;
}

function renderPlugins(top) {
  const r = pi.r, old = r.mode === "old", y = window.scrollY;
  const all = r.brands.flatMap(b => b.plugins).concat(r.other);
  const listed = all.filter(p => piState(p) !== "removed");
  const done = listed.filter(p => piState(p) === "done").length;
  const removed = all.length - listed.length;
  const other = {id: "other", name: "Other makers", initials: "+", color: "#9aa1ab", app: null, steps: null, plugins: r.other};
  const visible = (b) => b.plugins.some(p => pi.showRemoved || piState(p) !== "removed");
  const cards = r.brands.filter(visible).map(b => piCard(b)).concat(r.other.length && visible(other) ? [piCard(other)] : []);
  const extra = pi.extra && r.all_brands.find(b => b.id === pi.extra);
  const title = old ? (listed.length ? `${plural(listed.length, "plugin")} to install on the new computer` : "Every plugin comes along")
    : !listed.length ? "Nothing to install" : done === listed.length ? "Everything is installed" : `${done} of ${listed.length} installed`;
  show(backTo(home), el("h1", {}, old ? "Plugins for the new computer" : "Plugins to install"),
    el("div", {class: "pi-hero"},
      old || !listed.length ? null : el("div", {class: "ring", style: `--p:${Math.round(100 * done / listed.length)}`}, el("span", {}, `${done}/${listed.length}`)),
      el("div", {style: "flex:1;min-width:220px"}, el("div", {class: "t"}, title),
        el("div", {class: "muted small"}, old ? "These don't come along: each one installs from its maker's app or website. Open a brand to see how."
          : "The plugins Freighter couldn't bring. Open a brand to see where to get them, then tick each one off.")),
      old ? null : el("button", {class: "primary", onclick: readiness}, "Check again")),
    r.total && !old ? el("div", {class: "pi-ready"}, `${r.ready} of ${plural(r.total, "project")} already ${r.ready === 1 ? "has" : "have"} every plugin ${r.ready === 1 ? "it uses" : "they use"}.`) : null,
    cards.length ? el("div", {class: "brands"}, cards) : el("p", {class: "muted"}, "Nothing here: every plugin from the old computer is on this one."),
    el("details", {class: "allb", open: !!pi.extra},
      el("summary", {}, `All major brands (${r.all_brands.length})`),
      el("div", {class: "bchips"}, r.all_brands.map(b => el("button", {class: "bchip" + (pi.extra === b.id ? " on" : ""), style: `--c:${b.color}`,
        onclick: () => { pi.extra = pi.extra === b.id ? null : b.id; renderPlugins(); }}, el("span", {class: "tile"}, b.initials), b.name))),
      extra ? piCard(Object.assign({}, extra, {plugins: []}), {open: true, info: true}) : null),
    el("div", {class: "pi-foot"},
      removed ? el("p", {}, `${plural(removed, "plugin")} taken off the list · `,
        el("button", {class: "link", onclick: () => { pi.showRemoved = !pi.showRemoved; renderPlugins(); }}, pi.showRemoved ? "Hide them" : "Show them")) : null,
      ...r.versions.map(v => el("p", {}, `Needs ${v.daw} ${v.version} or newer `, el("span", {}, `(the newest that saved your projects, e.g. ${v.example})`))),
      ...r.warnings.map(w => el("p", {class: "warnc"}, w))),
    r.on_old_computer ? el("h2", {}, "Before you wipe this computer") : null,
    r.on_old_computer ? licenseList() : null,
    el("div", {class: "row actions"}, el("button", {onclick: pluginReport}, "Full plugin report"), el("button", {onclick: home}, "Home")));
  if (!top) window.scrollTo(0, y);
}

function pluginReport() {
  runJob("plugins", {}, [backTo(home), el("h1", {}, "Plugin report"), el("p", {class: "sub"}, "Reading plugin information files. Plugins are never loaded or run.")], (r, id) => {
    const makers = r.makers.map(([m, n]) => el("tr", {}, el("td", {}, m), el("td", {class: "num"}, n)));
    const flagged = r.flagged.map(f => el("tr", {}, el("td", {}, f.name, el("div", {class: "path"}, `${f.vendor} · ${f.format}`)),
      el("td", {}, f.flags.split(" | ").map(x => el("div", {}, x)))));
    show(backTo(home), el("h1", {}, "Plugin report"),
      el("div", {class: "panel row"},
        el("div", {style: "flex:1"}, el("div", {class: "big"}, r.plugins.toLocaleString()),
          el("div", {class: "muted"}, `${r.plugins === 1 ? "plugin" : "plugins"} from ${plural(r.maker_count, "maker")} (${plural(r.count, "file")} across formats)`)),
        el("button", {class: "primary", onclick: () => api(`/api/jobs/${id}/open`, {file: "report"})}, "Open the full report")),
      r.flagged.length ? note("bad", `${plural(r.flagged.length, "plugin")} ${r.flagged.length === 1 ? "needs" : "need"} a look`,
        el("div", {class: "muted"}, "Broken signatures, old 32-bit or Intel-only versions, or duplicates. Details are in the full report.")) :
        note("", "Nothing looks wrong."),
      r.flagged.length ? el("table", {}, el("thead", {}, el("tr", {}, el("th", {}, "Plugin"), el("th", {}, "What's wrong"))), el("tbody", {}, flagged)) : null,
      el("h2", {}, "By maker"),
      el("table", {}, el("thead", {}, el("tr", {}, el("th", {}, "Maker"), el("th", {class: "num"}, "Plugins"))), el("tbody", {}, makers)));
  });
}

/* ---------- crate ---------- */
const crateState = {folders: [], by: "genre"};

async function crateStart() {
  const list = el("ul", {class: "plain"});
  const suggest = el("div", {class: "row"});
  const input = el("input", {type: "text", class: "mono", placeholder: "Type a sample folder, e.g. D:\\Samples or /Users/you/Desktop/DrumKits"});
  const msg = el("div", {class: "muted small"});
  const go = el("button", {class: "primary", onclick: cratePreview}, "Preview");
  const redraw = () => {
    list.replaceChildren(...crateState.folders.map(f => el("li", {class: "row"}, el("span", {class: "mono", style: "flex:1"}, f),
      el("button", {class: "small", onclick: () => { crateState.folders = crateState.folders.filter(x => x !== f); redraw(); }}, "Remove"))));
    if (!crateState.folders.length) list.replaceChildren(el("li", {class: "muted"}, "No folders yet."));
    go.disabled = !crateState.folders.length;
  };
  const add = (f) => { if (f && !crateState.folders.includes(f)) crateState.folders.push(f); redraw(); };
  show(backTo(home), el("h1", {}, "Sort your samples"),
    el("p", {class: "sub"}, "Crate builds one tidy library out of your drum kits and sample packs, sorted by genre, pack and sound. It's made of links, so it takes no extra space, and your original folders stay exactly as they are."),
    el("h2", {}, "Folders to sort"), list, suggest,
    el("div", {class: "row"}, input, el("button", {onclick: async () => {
      msg.textContent = "";
      try { const f = await api("/api/folder", {path: input.value}); f.exists ? (add(f.path), input.value = "") : msg.textContent = "That folder doesn't exist."; }
      catch (e) { msg.textContent = e.message; }
    }}, "Add")), msg,
    el("h2", {}, "Sort by"),
    el("label", {class: "radio"}, el("input", {type: "radio", name: "by", checked: crateState.by === "genre", onchange: () => { crateState.by = "genre"; }}),
      " Genre, then pack, then sound ", el("span", {class: "muted"}, "(House/UNDRGRND Deep Grooves/Drums/Kicks)")),
    el("label", {class: "radio"}, el("input", {type: "radio", name: "by", checked: crateState.by === "type", onchange: () => { crateState.by = "type"; }}),
      " Sound only, every pack mixed ", el("span", {class: "muted"}, "(Drums/Kicks)")),
    el("div", {class: "row actions"}, go));
  redraw();
  try {
    const s = await api("/api/crate-suggestions");
    const fresh = s.folders.filter(f => !crateState.folders.includes(f));
    if (fresh.length) suggest.replaceChildren(el("span", {class: "muted small"}, "FL Studio's browser folders:"),
      ...fresh.map(f => el("button", {class: "small", onclick: (e) => { add(f); e.target.remove(); }}, "+ " + f.replace(/[\\/]+$/, "").split(/[\\/]/).pop())));
  } catch (e) {}
}

function cratePreview() {
  runJob("crate_preview", {folders: crateState.folders, by: crateState.by},
    [backTo(crateStart), el("h1", {}, "Sorting preview"), el("p", {class: "sub"}, "Reading every sound, finding duplicates and working out genres. Nothing is changed.")],
    (r, id) => show(backTo(crateStart), el("h1", {}, "Sorting preview"),
      el("div", {class: "panel row"},
        el("div", {style: "flex:1"}, el("div", {class: "big"}, r.unique.toLocaleString()),
          el("div", {class: "muted"}, `sounds to sort (${plural(r.duplicates, "duplicate")} skipped, ${r.guessed.toLocaleString()} sorted by how they sound)`)),
        el("button", {onclick: () => api(`/api/jobs/${id}/open`, {file: "report"})}, "Open the full preview")),
      r.library_exists ? note("", "You already have a Crate library", el("div", {class: "muted"}, "Building adds these sounds to it; nothing in it is removed.")) : null,
      el("h2", {}, "By genre"),
      el("table", {}, el("thead", {}, el("tr", {}, el("th", {}, "Genre"), el("th", {class: "num"}, "Packs"), el("th", {class: "num"}, "Sounds"))),
        el("tbody", {}, r.genres.map(([g, p, n]) => el("tr", {}, el("td", {}, g), el("td", {class: "num"}, p), el("td", {class: "num"}, n.toLocaleString()))))),
      el("p", {class: "muted"}, "Genres come from pack names; packs whose names don't say get a guess from their loops' tempo, marked in the full preview."),
      el("div", {class: "row actions"}, el("button", {class: "primary", onclick: crateBuild}, "Build the library")),
      el("p", {class: "muted small"}, "Goes to ", el("span", {class: "mono"}, r.library), ".")),
    {noCancel: true});
}

function crateBuild() {
  runJob("crate_build", {folders: crateState.folders, by: crateState.by},
    [el("h1", {}, "Building your library"), el("p", {class: "sub"}, "Making links to your sounds, sorted. Your originals aren't moved.")],
    (r, id) => show(backTo(home), el("h1", {}, "Your library is ready"),
      el("div", {class: "panel row"},
        el("div", {style: "flex:1"}, el("div", {class: "big"}, r.made.toLocaleString()),
          el("div", {class: "muted"}, `sounds added (${plural(r.skipped, "duplicate")} skipped)` +
            (r.copies ? `; ${plural(r.copies, "file")} had to be copied because ${r.copies === 1 ? "it's" : "they're"} on another drive` : "; no extra space used"))),
        el("button", {class: "primary", onclick: () => api(`/api/jobs/${id}/open`, {file: "library"})}, "Open the library")),
      el("p", {class: "muted mono small"}, r.library),
      el("p", {class: "muted"}, "Tip: add this folder to FL Studio's browser (Options → File settings → Browser extra search folders) or Ableton's Places."),
      el("h2", {}, "Changed your mind?"),
      el("p", {class: "muted"}, "Removing the library never touches your original sample folders."),
      el("div", {class: "row"}, el("button", {onclick: crateUndo}, "Remove the library"))),
    {noCancel: true});
}

function crateUndo() {
  if (!confirm("Remove the Crate library? Your original sample folders aren't touched.")) return;
  runJob("crate_undo", {}, [el("h1", {}, "Removing the library")], (r) =>
    show(backTo(home), el("h1", {}, "Library removed"), el("p", {class: "muted"}, `${plural(r.removed, "file")} removed. Your original folders are unchanged.`),
      el("div", {class: "row actions"}, el("button", {onclick: home}, "Home"))), {noCancel: true});
}

home();
</script>
</body></html>
"""
