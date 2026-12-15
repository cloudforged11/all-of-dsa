# Quick Sort

## Definition
Quick Sort is a divide-and-conquer sorting algorithm that selects a **pivot** element, partitions the array so that all elements smaller than the pivot come before it and all larger elements come after it, and then recursively sorts the resulting sub-arrays.

## Intuition
Think of organizing a stack of exam papers alphabetically. You pick one random paper (the pivot), put every paper that comes before it in a pile on the left, and every paper that comes after it in a pile on the right. That single paper is now in its final spot—you just repeat the exact same trick on the left and right piles until every pile has one paper.

## Complexity
* **Time Complexity:**
  * **Best Case:** $O(n \log n)$ — Occurs when the pivot consistently divides the array into two roughly equal halves.
  * **Average Case:** $O(n \log n)$ — Random or well-chosen pivots produce balanced partitions on average.
  * **Worst Case:** $O(n^2)$ — Occurs when the smallest or largest element is repeatedly chosen as the pivot (such as on an already-sorted array with a naive first/last pivot).
* **Space Complexity:**
  * **Average Case:** $O(\log n)$ — Due to the recursion call stack depth on balanced partitions.
  * **Worst Case:** $O(n)$ — Unbalanced partitions degrade recursion depth to $n$ stack frames.

## Use cases
* **General-purpose in-memory sorting:** Often the fastest sorting algorithm in practice for large arrays because its sequential memory scans are highly CPU cache-friendly.
* **Memory-constrained environments:** Unlike Merge Sort, it sorts in-place without needing an $O(n)$ auxiliary array.
* **Finding $k$-th order statistics:** Its partitioning logic powers **Quickselect**, which finds the $k$-th smallest/largest element in $O(n)$ average time.

## Common mistakes
* **Naive pivot selection on sorted inputs:** Always picking the first or last element as the pivot causes $O(n^2)$ worst-case runtime and potential stack overflow on already-sorted or reverse-sorted data (use randomized pivots or median-of-three instead).
* **Infinite recursion from improper partition bounds:** Including the pivot in both recursive calls or failing to advance pointers when elements equal the pivot.
* **Assuming stability:** Standard in-place Quick Sort is **not stable**; if preserving the original order of equal elements is required, Merge Sort or Timsort should be used instead.