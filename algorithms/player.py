import json

TEMPLATE = r"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
:root { --bg:#ffffff; --panel:#f1f4f9; --text:#1f2937; --muted:#6b7280;
        --bar:#4a90d9; --cmp:#f5c518; --swap:#ef5350; --done:#2ecc71; --accent:#4a90d9; --pivot:#a78bfa; }
@media (prefers-color-scheme: dark) {
  :root { --bg:#0e1117; --panel:#1a1f2b; --text:#e5e7eb; --muted:#9ca3af; }
}
* { box-sizing: border-box; }
body { margin:0; padding:14px; font-family: system-ui, sans-serif; background:var(--bg); color:var(--text); }
h2 { margin:0 0 10px; font-size:20px; }
#stage { position:relative; height:250px; background:var(--panel); border-radius:12px; overflow:hidden; }
#msg { margin:12px 0; padding:10px 14px; background:var(--panel); border-left:4px solid var(--accent);
       border-radius:6px; min-height:42px; font-size:15px; }
.row { display:flex; align-items:center; gap:8px; flex-wrap:wrap; margin-bottom:8px; }
button { padding:7px 14px; font-size:15px; border:0; border-radius:8px; cursor:pointer; background:var(--accent); color:#fff; }
button.ghost { background:var(--panel); color:var(--text); }
input[type=range] { accent-color: var(--accent); }
#scrub { flex:1; min-width:140px; }
.muted { color:var(--muted); font-size:13px; }
.stat { background:var(--panel); padding:4px 10px; border-radius:20px; margin-right:6px; font-size:13px; }
pre { margin:8px 0 0; padding:10px 12px; background:var(--panel); border-radius:8px; font-size:13px; overflow-x:auto; }
.line { display:block; padding:1px 6px; border-radius:4px; white-space:pre; }
.line.active { background:var(--cmp); color:#222; }
.legend span { display:inline-block; width:10px; height:10px; border-radius:3px; margin:0 4px 0 10px; }

/* bars */
.bar { position:absolute; bottom:0; display:flex; justify-content:center; padding-top:5px; color:#fff; font-weight:600;
       background:var(--bar); border-radius:6px 6px 0 0; transition: left .35s ease, height .35s ease, background .2s; }
.bar.pivot { background:var(--pivot); }
.bar.compare { background:var(--cmp); color:#222; }
.bar.swap { background:var(--swap); }
.bar.sorted { background:var(--done); }

/* stack + queue */
@keyframes pop { from { transform:scale(.4); opacity:0; } to { transform:scale(1); opacity:1; } }
.wrap { min-height:100%; display:flex; align-items:center; justify-content:center; gap:28px; padding:12px; }
.col { display:flex; flex-direction:column; align-items:center; justify-content:flex-end; gap:3px; }
.box { position:relative; min-width:110px; height:28px; padding:0 12px; display:flex; align-items:center; justify-content:center;
       background:var(--bar); color:#fff; font-weight:600; border-radius:6px; }
.box.hi { background:var(--cmp); color:#222; }
.box.new { background:var(--done); animation:pop .4s ease; }
.box.gone { background:var(--swap); }
.tag { position:absolute; left:calc(100% + 10px); font-size:12px; color:var(--muted); white-space:nowrap; font-weight:600; }
.floor { width:140px; height:6px; background:var(--muted); border-radius:3px; margin-top:2px; }
.side { font-size:13px; color:var(--muted); display:flex; flex-direction:column; align-items:center; gap:6px; min-width:80px; }
.qrow { display:flex; flex-wrap:wrap; gap:6px; justify-content:center; }
.qitem { display:flex; flex-direction:column; align-items:center; gap:4px; }
.qitem .box { min-width:52px; height:44px; }
.qlabel { font-size:11px; color:var(--muted); height:14px; font-weight:600; }

/* linked list */
.llrow { display:flex; flex-wrap:wrap; align-items:center; justify-content:center; gap:6px; row-gap:26px; padding:20px 10px; }
.llwrap { display:flex; flex-direction:column; align-items:center; gap:4px; }
.headtag { font-size:12px; font-weight:700; color:var(--accent); height:16px; }
.llnode { display:flex; border:2px solid var(--bar); border-radius:8px; overflow:hidden; }
.llnode .v { padding:8px 14px; background:var(--bar); color:#fff; font-weight:600; min-width:40px; text-align:center; }
.llnode .p { padding:8px 10px; background:var(--panel); color:var(--muted); }
.llnode.hi { border-color:var(--cmp); } .llnode.hi .v { background:var(--cmp); color:#222; }
.llnode.found, .llnode.new { border-color:var(--done); } .llnode.found .v, .llnode.new .v { background:var(--done); }
.llnode.new { animation:pop .4s ease; }
.llnode.gone { border-color:var(--swap); } .llnode.gone .v { background:var(--swap); }
.arrow { font-size:22px; color:var(--muted); }
.nullbox { font-size:13px; color:var(--muted); border:2px dashed var(--muted); padding:6px 10px; border-radius:8px; }
</style>
</head>
<body tabindex="0">
  <h2 id="title"></h2>
  <div id="stage"></div>
  <div id="msg"></div>
  <div class="row">
    <button class="ghost" onclick="restart()" title="Restart">&#x23EE;</button>
    <button class="ghost" onclick="prev()">&#9664; Prev</button>
    <button id="playBtn" onclick="togglePlay()">&#9654; Play</button>
    <button class="ghost" onclick="next()">Next &#9654;</button>
    <span class="muted">Speed</span>
    <input id="speed" type="range" min="1" max="5" value="3" oninput="speedChanged()">
  </div>
  <div class="row">
    <input id="scrub" type="range" min="0" value="0" oninput="jump(this.value)">
    <span id="count" class="muted"></span>
  </div>
  <div class="row"><div id="stats"></div></div>
  <div class="muted legend" id="legend"></div>
  <pre id="code"></pre>
<script>
const D = __DATA__;
const steps = D.steps;
let idx = 0, timer = null;
const $ = id => document.getElementById(id);
const esc = t => String(t).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));

const renderers = {
  bars: {
    legend: [['var(--bar)', 'unsorted'], ['var(--cmp)', 'comparing'],
             ['var(--swap)', 'swapping'], ['var(--done)', 'sorted']],
    init() {
      const stage = $('stage');
      stage.innerHTML = '';
      this.els = {};
      this.max = Math.max(1, ...D.values);
      D.values.forEach((v, id) => {
        const b = document.createElement('div');
        b.className = 'bar';
        b.textContent = v;
        stage.appendChild(b);
        this.els[id] = b;
      });
    },
    draw(s) {
      const stage = $('stage');
      const n = D.values.length;
      const W = stage.clientWidth;
      const stride = Math.max(18, Math.min(80, Math.floor((W - 20) / Math.max(n, 1))));
      const bw = Math.max(stride - 8, 10);
      const offset = (W - stride * n) / 2;
      const H = stage.clientHeight - 20;
      s.order.forEach((id, pos) => {
        const el = this.els[id];
        el.style.width = bw + 'px';
        el.style.height = Math.max(24, D.values[id] / this.max * H) + 'px';
        el.style.left = (offset + pos * stride) + 'px';
        el.className = 'bar';
        if (s.sorted.includes(pos)) el.classList.add('sorted');
        if (s.pivot && s.pivot.includes(pos)) el.classList.add('pivot');
        if (s.compare.includes(pos)) el.classList.add('compare');
        if (s.swap.includes(pos)) el.classList.add('swap');
      });
    }
  },
  boxes: {
    legend: [['var(--bar)', 'item'], ['var(--cmp)', 'being checked'],
             ['var(--done)', 'just added'], ['var(--swap)', 'just removed']],
    init() { $('stage').style.overflow = 'auto'; },
    draw(s) {
      const gone = (s.removed !== null && s.removed !== undefined)
        ? '<div class="box gone">' + esc(s.removed) + '</div>' : '';
      const n = s.items.length;
      let html;
      if (s.kind === 'stack') {
        const col = s.items.map((v, k) => {
          const cls = k === s.new ? ' new' : (k === s.hi ? ' hi' : '');
          return '<div class="box' + cls + '">' + esc(v) +
                 (k === n - 1 ? '<span class="tag">&#9664; TOP</span>' : '') + '</div>';
        }).reverse().join('');
        html = '<div class="wrap"><div class="col">' + col + '<div class="floor"></div></div>' +
               '<div class="side">' + (gone ? '<div>removed</div>' + gone : '') + '</div></div>';
      } else {
        const items = s.items.map((v, k) => {
          const cls = k === s.new ? ' new' : (k === s.hi ? ' hi' : '');
          const lab = n === 1 ? 'FRONT / REAR' : (k === 0 ? 'FRONT' : (k === n - 1 ? 'REAR' : ''));
          return '<div class="qitem"><div class="box' + cls + '">' + esc(v) + '</div><div class="qlabel">' + lab + '</div></div>';
        }).join('');
        html = '<div class="wrap"><div class="side">' + (gone ? '<div>dequeued</div>' + gone : '&larr; OUT') + '</div>' +
               '<div class="qrow">' + (items || '<span class="muted">(empty)</span>') + '</div>' +
               '<div class="side">&larr; IN</div></div>';
      }
      $('stage').innerHTML = html;
    }
  },
  linkedlist: {
    legend: [['var(--bar)', 'node'], ['var(--cmp)', 'visiting'],
             ['var(--done)', 'new / found'], ['var(--swap)', 'to delete']],
    init() { $('stage').style.overflow = 'auto'; },
    draw(s) {
      let html;
      if (!s.items.length) {
        html = '<div class="llwrap"><div class="headtag">HEAD</div></div><div class="arrow">&rarr;</div><div class="nullbox">NULL</div>';
      } else {
        html = s.items.map((v, k) => {
          const cls = k === s.dele ? ' gone' : k === s.new ? ' new' : k === s.found ? ' found'
                    : (s.hi || []).includes(k) ? ' hi' : '';
          return '<div class="llwrap"><div class="headtag">' + (k === 0 ? 'HEAD' : '') + '</div>' +
                 '<div class="llnode' + cls + '"><div class="v">' + esc(v) + '</div><div class="p">&#9679;</div></div></div>' +
                 '<div class="arrow">&rarr;</div>';
        }).join('') + '<div class="nullbox">NULL</div>';
      }
      $('stage').innerHTML = '<div class="llrow">' + html + '</div>';
    }
  }
};
const R = renderers[D.renderer];

function render() {
  const s = steps[idx];
  R.draw(s.state);
  $('msg').textContent = s.msg;
  $('count').textContent = 'Step ' + (idx + 1) + ' / ' + steps.length;
  $('scrub').value = idx;
  document.querySelectorAll('.line').forEach((el, k) => el.classList.toggle('active', k === s.line));
  $('stats').innerHTML = Object.entries(s.stats)
    .map(([k, v]) => '<span class="stat"><b>' + v + '</b> ' + k + '</span>').join('');
}
function delay() { return [1400, 1000, 700, 400, 200][$('speed').value - 1]; }
function next() { if (idx < steps.length - 1) { idx++; render(); } else stop(); }
function prev() { if (idx > 0) { idx--; render(); } }
function jump(v) { idx = parseInt(v); render(); }
function restart() { stop(); idx = 0; render(); }
function stop() { clearInterval(timer); timer = null; $('playBtn').innerHTML = '&#9654; Play'; }
function togglePlay() {
  if (timer) { stop(); return; }
  if (idx === steps.length - 1) idx = 0;
  $('playBtn').innerHTML = '&#10074;&#10074; Pause';
  timer = setInterval(next, delay());
}
function speedChanged() { if (timer) { clearInterval(timer); timer = setInterval(next, delay()); } }

document.addEventListener('keydown', e => {
  if (e.code === 'Space') { e.preventDefault(); togglePlay(); }
  if (e.code === 'ArrowRight') next();
  if (e.code === 'ArrowLeft') prev();
});
window.addEventListener('resize', render);

$('title').textContent = D.title;
$('stage').style.height = (D.stage_height || 250) + 'px';
$('scrub').max = steps.length - 1;
$('code').innerHTML = D.code.map(l => '<span class="line"></span>').join('');
document.querySelectorAll('.line').forEach((el, k) => el.textContent = D.code[k]);
$('legend').innerHTML = (D.pivot_label ? R.legend.concat([['var(--pivot)', D.pivot_label]]) : R.legend)
  .map(([c, t]) => '<span style="background:' + c + '"></span>' + t).join('');
R.init();
render();
</script>
</body>
</html>
"""

def build_html(data):
    return TEMPLATE.replace("__DATA__", json.dumps(data))