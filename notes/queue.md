# Queue

## Definition
A Queue is a linear data structure that follows the **FIFO (First-In, First-Out)** principle, where elements are inserted at one end called the **rear** (enqueue) and removed from the opposite end called the **front** (dequeue).

## Intuition
Think of a checkout line at a grocery store. The first person to step into line is the first person to get served and leave, while every new person arriving must join at the very back of the line.

## Complexity
* **Time Complexity:**
  * **Enqueue (insert at rear):** $O(1)$ — Adds an element directly to the back of the queue.
  * **Dequeue (remove from front):** $O(1)$ — Removes the front element directly (using a linked list or circular buffer).
  * **Peek / Front:** $O(1)$ — Reads the front element without removing it.
  * **Search:** $O(n)$ — Requires scanning elements sequentially from front to rear.
* **Space Complexity:** $O(n)$ — Stores $n$ elements in memory (backed by either a circular array or a linked list).

## Use cases
* **Breadth-First Search (BFS):** Tracks which nodes to visit next in level-order graph and tree traversals.
* **Task & CPU scheduling:** Operating systems and thread pools use queues to manage processes waiting for execution in fair arrival order.
* **Asynchronous buffering:** Handles data streams, print spoolers, and message brokers (like Kafka or RabbitMQ) where producers and consumers operate at different speeds.
* **Rate limiting & request handling:** Web servers queue incoming HTTP requests during traffic spikes so requests are processed sequentially without dropping them.

## Common mistakes
* **Using a standard dynamic array with `shift()` / `pop(0)`:** Removing from index `0` of a regular array shifts every remaining element left, turning dequeue from $O(1)$ into $O(n)$ (use a circular buffer or doubly linked list/deque instead).
* **Queue Underflow:** Calling `dequeue()` or `peek()` on an empty queue without checking `isEmpty()` first.
* **Wasted space in linear array implementations:** Advancing `front` and `rear` pointers linearly without wrapping around via modulo arithmetic (`(rear + 1) % capacity`), causing the queue to report "full" even when empty slots exist at the front.