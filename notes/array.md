# Array

## Definition
An Array is a linear data structure that stores a fixed-size collection of elements of the same data type in contiguous (adjacent) memory locations, allowing direct access to any element via a numerical index.

## Intuition
Think of an array like a row of numbered lockers. Because every locker is the exact same size and placed right next to the previous one, if you know the starting point and the locker number (index), you can walk straight to it instantly without opening any of the others.

## Complexity
* **Time Complexity:**
  * **Access (by index):** $O(1)$ — Calculated directly using the base memory address plus the index offset.
  * **Search (unsorted):** $O(n)$ — May require scanning every element one by one.
  * **Insertion / Deletion:** $O(n)$ — Adding or removing elements in the middle or beginning requires shifting subsequent elements in memory (amortized $O(1)$ at the end for dynamic arrays).
* **Space Complexity:** $O(n)$ — Uses contiguous memory proportional to the number of elements $n$ (with minimal overhead).

## Use cases
* **Fast random access:** Lookups where elements are frequently retrieved by their index position.
* **Foundation for other structures:** Used under the hood to implement stacks, queues, heaps, hash tables, and matrices.
* **Cache-friendly iteration:** Contiguous memory layout allows CPU caches to prefetch adjacent elements efficiently during sequential scans.

## Common mistakes
* **Off-by-one errors:** Accessing `arr[n]` instead of `arr[n - 1]` in zero-indexed languages, causing index-out-of-bounds exceptions or undefined behavior.
* **Frequent insertions/deletions in the middle:** Using an array when a workload requires heavy middle insertions or deletions, leading to repeated $O(n)$ element shifts.
* **Forgetting resizing overhead:** Ignoring that dynamic arrays (like Python `list` or C++ `std::vector`) occasionally trigger an $O(n)$ memory reallocation and copy when their capacity fills up.