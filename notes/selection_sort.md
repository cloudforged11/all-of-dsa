# Selection Sort

## Definition
Selection Sort is an in-place comparison sorting algorithm that divides the list into a sorted left portion and an unsorted right portion, repeatedly finding the minimum element from the unsorted portion and swapping it with the leftmost unsorted element.

## Intuition
Imagine scanning a messy row of numbered boxes to find the smallest number, dragging it all the way to the first spot, then scanning the remaining boxes for the next smallest number and placing it in the second spot—repeating until no unsorted boxes remain.

## Complexity
* **Time Complexity:**
  * **Best Case:** $O(n^2)$ — Always scans the entire remaining unsorted portion to confirm the minimum, even if already sorted.
  * **Average Case:** $O(n^2)$ — Performs $\frac{n(n-1)}{2}$ comparisons regardless of input order.
  * **Worst Case:** $O(n^2)$ — Same number of comparisons as best and average cases.
* **Space Complexity:** $O(1)$ — Sorts in-place using only a few index variables.

## Use cases
* **Expensive memory writes:** Performs at most $O(n)$ swaps total (one per pass), making it useful when writing to memory (like flash storage or EEPROM) is costly compared to reading.
* **Small lists with simple logic:** Useful when code simplicity and minimal memory footprint matter more than execution speed.

## Common mistakes
* **Swapping inside the inner loop:** Swapping every time a smaller value is found instead of tracking `min_idx` throughout the pass and performing a single swap at the end of the outer loop.
* **Assuming it is stable by default:** Standard Selection Sort is **not stable** because swapping a non-adjacent minimum element over equal elements changes their relative order.
* **Expecting early exit on sorted input:** Unlike Bubble Sort or Insertion Sort, Selection Sort has no mechanism to detect an already-sorted array and still takes $O(n^2)$ time.
