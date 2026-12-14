import json
from collections import deque

def bfs_steps(edges, start):
    graph = {}
    for a, b in edges:
        graph.setdefault(a, []).append(b)
        graph.setdefault(b, []).append(a)
    graph.setdefault(start, [])
    for k in graph:
        graph[k].sort()
    nodes = sorted(graph)

    steps = []
    visited = [start]
    queue = deque([start])
    done = []

    def snap(action, current=None, neighbor=None):
        steps.append({"action": action, "current": current, "neighbor": neighbor,
                      "queue": list(queue), "visited": visited[:], "done": done[:]})

    snap("start", start)
    while queue:
        cur = queue.popleft()
        snap("visit", cur)
        for nb in graph[cur]:
            if nb not in visited:
                visited.append(nb)
                queue.append(nb)
                snap("discover", cur, nb)
        done.append(cur)
    snap("done")
    return {"nodes": nodes, "edges": edges, "steps": steps}

TEMPLATE = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>BFS</title>
<style>
  body { font-family: sans-serif; text-align: center; margin-top: 10px; }
  svg { max-width: 100%; }
  button { margin: 8px 4px; padding: 8px 16px; font-size: 16px; }
  .legend span { display: inline-block; padding: 2px 8px; margin: 0 4px;
                 border-radius: 4px; font-size: 13px; }
</style>
</head>
<body>
  <h2>Breadth-First Search</h2>
  <div class="legend">
    <span style="background:#f5c518">current</span>
    <span style="background:#f5a623">in queue</span>
    <span style="background:#2ecc71">done</span>
    <span style="background:#eaf3fc;border:1px solid #4a90d9">not seen</span>
  </div>
  <svg id="graph" width="460" height="300" viewBox="0 0 460 300"></svg>
  <p id="queue"></p>
  <p id="label"></p>
  <button onclick="prev()">Prev</button>
  <button id="playBtn" onclick="togglePlay()">Play</button>
  <button onclick="next()">Next</button>
<script>
const data = __DATA__;
const steps = data.steps, nodes = data.nodes, edges = data.edges;
let idx = 0, timer = null;
const cx = 230, cy = 150, R = 110, pos = {};
nodes.forEach((n, k) => {
  const a = 2 * Math.PI * k / nodes.length - Math.PI / 2;
  pos[n] = { x: cx + R * Math.cos(a), y: cy + R * Math.sin(a) };
});

function render() {
  const s = steps[idx];
  let svg = '';
  edges.forEach(([a, b]) => {
    const hot = s.neighbor !== null && s.current !== null &&
      ((a === s.current && b === s.neighbor) || (b === s.current && a === s.neighbor));
    svg += '<line x1="' + pos[a].x + '" y1="' + pos[a].y + '" x2="' + pos[b].x +
           '" y2="' + pos[b].y + '" stroke="' + (hot ? '#e74c3c' : '#999') +
           '" stroke-width="' + (hot ? 4 : 2) + '"/>';
  });
  nodes.forEach(n => {
    let fill = '#eaf3fc';
    if (s.done.includes(n)) fill = '#2ecc71';
    else if (s.queue.includes(n)) fill = '#f5a623';
    if (n === s.current && s.action !== 'done') fill = '#f5c518';
    svg += '<circle cx="' + pos[n].x + '" cy="' + pos[n].y + '" r="22" fill="' + fill +
           '" stroke="#4a90d9" stroke-width="2"/>';
    svg += '<text x="' + pos[n].x + '" y="' + (pos[n].y + 6) +
           '" text-anchor="middle" font-size="16">' + n + '</text>';
  });
  document.getElementById('graph').innerHTML = svg;
  document.getElementById('queue').textContent = 'Queue: [' + s.queue.join(', ') + ']';
  let text;
  if (s.action === 'start') text = 'Start at ' + s.current + ': add it to the queue';
  else if (s.action === 'visit') text = 'Take ' + s.current + ' from the queue and visit it';
  else if (s.action === 'discover') text = 'From ' + s.current + ', found new neighbor ' + s.neighbor + ': add it to the queue';
  else text = 'Queue empty, BFS complete. Visit order: ' + s.visited.join(' > ');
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

def create_bfs_animation(edges, start, path="frontend/bfs.html"):
    data = bfs_steps(edges, start)
    html = TEMPLATE.replace("__DATA__", json.dumps(data))
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    return path, len(data["steps"])

if __name__ == "__main__":
    path, n = create_bfs_animation([[0, 1], [0, 2], [1, 3], [2, 3], [3, 4]], 0)
    print("Created", path, "with", n, "steps")