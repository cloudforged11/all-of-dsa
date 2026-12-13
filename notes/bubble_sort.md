# Bubble Sort

## Definition
Bubble Sort is a simple comparison-based sorting algorithm that repeatedly steps through a list, compares adjacent elements, and swaps them if they are in the wrong order. This process repeats until no swaps are needed, indicating the list is sorted.

## Intuition
Think of air bubbles rising to the surface of water. With every complete pass through the array, the largest unsorted element "bubbles up" to its correct position at the end of the list. Once it settles there, the algorithm ignores it in future passes and repeats the process for the remaining unsorted elements.

## Complexity
* **Time Complexity:**
  * **Best Case:** $O(n)$ — Occurs when the array is already sorted (with an early-exit flag).
  * **Average Case:** $O(n^2)$ — Elements are in random order.
  * **Worst Case:** $O(n^2)$ — Occurs when the array is sorted in reverse order.
* **Space Complexity:** $O(1)$ — It is an in-place sorting algorithm that requires no extra memory beyond temporary swap variables.

## Use cases
* **Educational purposes:** Ideal for teaching beginners basic sorting concepts, nested loops, and algorithm analysis.
* **Tiny datasets:** Acceptable when sorting very small arrays where overhead from complex algorithms isn't worth it.
* **Nearly sorted data:** Performs well if the input is already almost sorted and the algorithm includes a flag to stop early when no swaps occur.

## Common mistakes
* **Omitting the swap flag:** Forgetting to track whether a swap happened during a pass prevents the algorithm from achieving $O(n)$ best-case time on already-sorted arrays.
* **Index out-of-bounds errors:** Looping up to `n` instead of `n - 1` when comparing `arr[j]` and `arr[j + 1]`.
* **Redundant comparisons:** Failing to reduce the inner loop's range by `i` (`n - i - 1`), causing the algorithm to re-check elements that are already sorted at the end of the array.