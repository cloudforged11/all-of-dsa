import json

def binary_search_steps(arr, target):
    arr = sorted(arr)
    steps = []
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        base = {"lo": lo, "hi": hi, "mid": mid, "array": arr, "target": target}
        if arr[mid] == target:
            steps.append({**base, "action": "found"})
            return steps
        elif arr[mid] < target:
            steps.append({**base, "action": "right"})
            lo = mid + 1
        else:
            steps.append({**base, "action": "left"})
            hi = mid - 1
    steps.append({"action": "not_found", "lo": lo, "hi": hi, "mid": -1,
                  "array": arr, "target": target})
    return steps

TEMPLATE = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Binary Search</title>
<style>
  body { font-family: sans-serif; text-align: center; margin-top: 40px; }
  #row { display: flex; justify-content: center; gap: 6px; flex-wrap: wrap; }
  .cell { width: 52px; height: 52px; border: 2px solid #4a90d9; border-radius: 6px;
          display: flex; flex-direction: column; align-items: center;
          justify-content: center; font-size: 18px; background: #eaf3fc; }
  .cell small { font-size: 11px; color: #666; }
  .cell.out { background: #ddd; border-color: #bbb; color: #999; }
  .cell.mid { background: #f5c518; border-color: #c9a000; }
  .cell.found { background: #2ecc71; border-color: #1e9c54; color: white; }
  button { margin: 16px 4px; padding: 8px 16px; font-size: 16px; }
</style>
</head>
<body>
  <h2>Binary Search</h2>
  <p id="target"></p>
  <div id="row"></div>
  <p id="label"></p>
  <button onclick="prev()">Prev</button>
  <button id="playBtn" onclick="togglePlay()">Play</button>
  <button onclick="next()">Next</button>
<script>
const steps = __STEPS__;
let idx = 0, timer = null;
document.getElementById('target').textContent = 'Searching for: ' + steps[0].target;

function render() {
  const s = steps[idx];
  const row = document.getElementById('row');
  row.innerHTML = '';
  s.array.forEach((v, k) => {
    const c = document.createElement('div');
    c.className = 'cell';
    if (k < s.lo || k > s.hi) c.classList.add('out');
    if (k === s.mid) c.classList.add(s.action === 'found' ? 'found' : 'mid');
    c.textContent = v;
    const small = document.createElement('small');
    small.textContent = k;
    c.appendChild(small);
    row.appendChild(c);
  });
  let text;
  if (s.action === 'found') text = 'Middle value ' + s.array[s.mid] + ' equals target. Found at index ' + s.mid + '!';
  else if (s.action === 'right') text = 'Middle value ' + s.array[s.mid] + ' < ' + s.target + ': search the right half';
  else if (s.action === 'left') text = 'Middle value ' + s.array[s.mid] + ' > ' + s.target + ': search the left half';
  else text = s.target + ' is not in the array';
  document.getElementById('label').textContent = 'Step ' + (idx + 1) + '/' + steps.length + ': ' + text;
}
function next() { if (idx < steps.length - 1) { idx++; render(); } else stop(); }
function prev() { if (idx > 0) { idx--; render(); } }
function stop() { clearInterval(timer); timer = null;
                  document.getElementById('playBtn').textContent = 'Play'; }
function togglePlay() {
  if (timer) { stop(); return; }
  if (idx === steps.length - 1) idx = 0;
  document.getElementById('playBtn').textContent = 'Pause';
  timer = setInterval(next, 1000);
}
render();
</script>
</body>
</html>
"""

def create_binary_animation(arr, target, path="frontend/binary_search.html"):
    steps = binary_search_steps(arr, target)
    html = TEMPLATE.replace("__STEPS__", json.dumps(steps))
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    return path, len(steps)

if __name__ == "__main__":
    path, n = create_binary_animation([1, 3, 5, 7, 9, 11, 13, 15], 11)
    print("Created", path, "with", n, "steps")