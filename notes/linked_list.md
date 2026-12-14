# Linked List

## Definition
A Linked List is a linear data structure made up of a sequence of **nodes**, where each node contains data and a reference (pointer) to the next node in the sequence, allowing non-contiguous storage in memory.

## Intuition
Think of a treasure hunt where each clue tells you two things: a secret word (the data) and the location of the next clue (the pointer). Unlike an array, the clues don't need to be hidden next to each other—they can be scattered anywhere, as long as each clue points to the next one.

## Complexity
* **Time Complexity:**
  * **Access / Search:** $O(n)$ — Must traverse sequentially from the `head` node to reach the $k$-th element.
  * **Insertion / Deletion (at head):** $O(1)$ — Only requires updating the `head` pointer.
  * **Insertion / Deletion (given node reference):** $O(1)$ — Only requires rewiring adjacent pointers (no shifting needed).
* **Space Complexity:** $O(n)$ — Requires extra memory per node to store one pointer (singly linked) or two pointers (doubly linked) alongside the data.

## Use cases
* **Frequent insertions and deletions:** Ideal when adding or removing elements at the beginning or middle without shifting large blocks of memory.
* **Unknown or rapidly changing sizes:** Grows and shrinks dynamically without needing contiguous memory blocks or costly array resizes.
* **Implementing advanced structures:** Used to build queues, deques, LRU caches (doubly linked list + hash map), and adjacency lists for graphs.

## Common mistakes
* **Losing the `head` reference:** Overwriting the `head` pointer before saving a reference to the rest of the list, causing memory leaks or losing access to all subsequent nodes.
* **Null pointer dereferencing:** Attempting to access `node.next.data` when `node` or `node.next` is `null` (especially at the tail of the list).
* **Wrong pointer update order during insertion:** Pointing `prev.next = newNode` *before* setting `newNode.next = prev.next`, which cuts off the remainder of the list.