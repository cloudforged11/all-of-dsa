# Stack

## Definition
A Stack is a linear data structure that follows the **LIFO (Last-In, First-Out)** principle, where elements are added (pushed) and removed (popped) exclusively from one end called the "top."

## Intuition
Think of a spring-loaded stack of cafeteria trays or a pile of plates. You can only place a new plate on top of the pile, and when you need one, you take the topmost plate off first. The very first plate placed at the bottom is the last one to be removed.

## Complexity
* **Time Complexity:**
  * **Push (insert):** $O(1)$ — Adds an element directly to the top.
  * **Pop (remove):** $O(1)$ — Removes the top element directly.
  * **Peek / Top:** $O(1)$ — Reads the top element without removing it.
  * **Search:** $O(n)$ — Requires popping elements one by one to find a specific item.
* **Space Complexity:** $O(n)$ — Stores $n$ elements in memory (backed by either an array or a linked list).

## Use cases
* **Function call management:** Programming languages use the Call Stack to track active functions, local variables, and return addresses.
* **Undo / Redo mechanisms:** Text editors and graphic tools push user actions onto a stack to reverse them in order.
* **Expression evaluation & syntax parsing:** Checking for balanced parentheses/brackets and converting infix expressions to postfix.
* **Backtracking algorithms:** Used explicitly or via recursion in Depth-First Search (DFS) and maze-solving algorithms.

## Common mistakes
* **Stack Underflow:** Calling `pop()` or `peek()` on an empty stack without checking `isEmpty()` first.
* **Stack Overflow:** Pushing onto a fixed-capacity stack that is already full, or writing infinite recursion without a base case.
* **Accessing middle elements:** Treating a stack like an array and trying to index into the middle, which violates the LIFO abstraction.