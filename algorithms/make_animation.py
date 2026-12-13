import json
from bubble_sort import bubble_sort_steps

TEMPLATE = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Bubble Sort</title>
<style>
  body { font-family: sans-serif; text-align: center; margin-top: 40px; }
  #chart { display: flex; align-items: flex-end; justify-content: center;
           gap: 8px; height: 220px; }
  .bar { width: 50px; background: #4a90d9; color: white; padding-top: 4px;
         transition: height 0.3s; }
  .bar.compare { background: #f5c518; color: black; }
  .bar.swap { background: #e74c3c; }
  .bar.done { background: #2ecc71; }
  button { margin: 16px 4px; padding: 8px 16px; font-size: 16px; }
</style>
</head>
<body>
  <h2>Bubble Sort</h2>
  <div id="chart"></div>
  <p id="label"></p>
  <button onclick="prev()">Prev</button>
  <button id="playBtn" onclick="togglePlay()">Play</button>
  <button onclick="next()">Next</button>
<script>
const steps = __STEPS__;
let idx = 0, timer = null;
const chart = document.getElementById('chart');
const label = document.getElementById('label');

function render() {
  const s = steps[idx];
  const max = Math.max(...s.array);
  chart.innerHTML = '';
  s.array.forEach((v, k) => {
    const bar = document.createElement('div');
    bar.className = 'bar';
    bar.style.height = (v / max * 200) + 'px';
    bar.textContent = v;
    if (s.type === 'done') bar.classList.add('done');
    else if (k === s.i || k === s.j) bar.classList.add(s.type);
    chart.appendChild(bar);
  });
  label.textContent = 'Step ' + (idx + 1) + '/' + steps.length + ': ' +
    (s.type === 'done' ? 'Sorted!' : s.type + ' index ' + s.i + ' and ' + s.j);
}
function next() { if (idx < steps.length - 1) { idx++; render(); } else stop(); }
function prev() { if (idx > 0) { idx--; render(); } }
function stop() { clearInterval(timer); timer = null;
                  document.getElementById('playBtn').textContent = 'Play'; }
function togglePlay() {
  if (timer) { stop(); return; }
  if (idx === steps.length - 1) idx = 0;
  document.getElementById('playBtn').textContent = 'Pause';
  timer = setInterval(next, 700);
}
render();
</script>
</body>
</html>
"""

def create_animation(arr, path="frontend/bubble_sort.html"):
    steps = bubble_sort_steps(arr)
    html = TEMPLATE.replace("__STEPS__", json.dumps(steps))
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    return path, len(steps)

if __name__ == "__main__":
    path, n = create_animation([5, 2, 9, 1, 7, 3])
    print("Created", path, "with", n, "steps")