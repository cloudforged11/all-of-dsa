# Breadth-First Search (BFS)

## Definition
Breadth-First Search (BFS) is a graph and tree traversal algorithm that starts at a root or source node and explores all neighboring nodes at the current depth level before moving on to nodes at the next depth level.

## Intuition
Think of ripples spreading outward when a pebble is dropped into calm water. BFS explores the graph in concentric rings—visiting everything 1 step away first, then everything 2 steps away, and so on—using a Queue (First-In, First-Out) to ensure nodes are processed in the exact order they are discovered.

## Complexity
* **Time Complexity:** $O(V + E)$ — Every vertex ($V$) is enqueued once, and every edge ($E$) is checked once (in an adjacency list representation).
* **Space Complexity:** $O(V)$ — In the worst case (such as a wide tree or star graph), the queue and the `visited` tracking set can hold up to all $V$ vertices simultaneously.

## Use cases
* **Shortest path in unweighted graphs:** Guaranteed to find the path with the fewest edges between two nodes because it explores layer by layer.
* **Level-order tree traversal:** Visiting or printing binary trees and $N$-ary trees one horizontal level at a time.
* **Social networks & web crawlers:** Finding "friends of friends" within $k$ connections or indexing web pages by link distance from a starting URL.
* **Connected components & bipartite checks:** Determining whether all nodes in a graph are reachable or if a graph can be 2-colored without conflicts.

## Common mistakes
* **Marking nodes as visited upon *dequeue* instead of *enqueue*:** Waiting until a node is popped from the queue allows the same unvisited neighbor to be added multiple times by different parent nodes, causing duplicate work or memory spikes.
* **Forgetting a `visited` set on graphs:** While trees don't have cycles, running BFS on a graph without tracking visited nodes will result in an infinite loop.
* **Using BFS for weighted shortest paths:** BFS assumes every edge has equal cost; using it on graphs with varying edge weights will not guarantee the shortest path (use Dijkstra's algorithm instead).