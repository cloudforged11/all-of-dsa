# Insertion Sort

## Definition
Insertion Sort is a simple comparison-based sorting algorithm that builds the final sorted list one element at a time by taking each unsorted element and inserting it into its proper position among the previously sorted elements.

## Intuition
Think of sorting a hand of playing cards. You keep the cards in your left hand sorted, pick up one new card at a time from the table with your right hand, and slide it past larger cards in your left hand until it sits in its exact sorted spot.

## Complexity
* **Time Complexity:**
  * **Best Case:** $O(n)$ — Occurs when the array is already sorted; each element is only compared once with its immediate neighbor.
  * **Average Case:** $O(n^2)$ — Elements are in random order, requiring roughly half the sorted portion to be shifted per insertion.
  * **Worst Case:** $O(n^2)$ — Occurs when the array is sorted in reverse order, requiring maximum comparisons and shifts.
* **Space Complexity:** $O(1)$ — Sorts the array in-place using only a single temporary variable for the current key.

## Use cases
* **Small datasets:** Outperforms more complex $O(n \log n)$ algorithms on very small arrays due to low overhead and strong cache locality.
* **Nearly sorted data:** Runs in near-linear $O(n)$ time when elements are already close to their final positions.
* **Online / streaming data:** Can sort a list as new elements arrive one by one without needing the entire dataset upfront.
* **Hybrid sorting algorithms:** Used as the base-case subroutine for small partitions in production algorithms like Timsort and Introsort.

## Common mistakes
* **Swapping repeatedly instead of shifting:** Performing full three-step swaps at every step instead of storing `key = arr[i]`, shifting larger elements right (`arr[j + 1] = arr[j]`), and placing `key` once at the end.
* **Starting the outer loop at index `0`:** Index `0` is trivially a sorted sub-array of size 1, so iteration should begin at index `1`.
* **Off-by-one condition in the inner `while` loop:** Checking `j > 0` instead of `j >= 0`, which leaves the very first element (`arr[0]`) unsorted.
