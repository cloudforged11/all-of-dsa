# Binary Sort (Binary Insertion Sort)

## Definition
Binary Insertion Sort is a variation of standard Insertion Sort that uses **Binary Search** to find the exact location to insert the current element into the already-sorted portion of the array, rather than scanning backward linearly.

## Intuition
Imagine sorting a hand of playing cards. Instead of comparing a new card one-by-one from right to left against the cards you've already sorted, you look directly at the middle of your sorted hand to see if the new card belongs to the left or right half. You keep halving the search space until you find the exact slot, then shift the cards over to make room.

## Complexity
* **Time Complexity:**
  * **Best Case:** $O(n \log n)$ — Even if the array is sorted, binary search still takes $O(\log n)$ comparisons for each of the $n$ elements.
  * **Average Case:** $O(n^2)$ — While comparisons drop to $O(n \log n)$, shifting elements in memory still requires $O(n^2)$ operations.
  * **Worst Case:** $O(n^2)$ — Occurs when the array is in reverse order, requiring maximum element shifts.
* **Space Complexity:** $O(1)$ — Sorts the array in-place without needing extra data structures.

## Use cases
* **Expensive comparisons:** Useful when comparing two elements is computationally heavy (e.g., comparing very long strings or complex objects), as it drastically reduces the total number of comparisons.
* **Small to medium datasets:** Works well for small arrays or as a hybrid sub-routine inside larger divide-and-conquer algorithms (similar to how Timsort uses Insertion Sort).

## Common mistakes
* **Assuming overall time complexity is $O(n \log n)$:** Beginners often forget that finding the position takes $O(\log n)$, but shifting elements in an array to insert the item still takes $O(n)$ per element, keeping total worst-case time at $O(n^2)$.
* **Infinite loops in binary search:** Incorrectly updating the `low` and `high` pointers (e.g., using `low = mid` instead of `low = mid + 1`) when narrowing down the insertion index.
* **Breaking stability:** Using `<=` instead of `<` during the binary search comparison, 