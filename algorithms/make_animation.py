from player import build_html

CODE = [
    "for i in range(n - 1):",
    "    for j in range(n - 1 - i):",
    "        if a[j] > a[j + 1]:",
    "            swap(a[j], a[j + 1])",
]

def bubble_sort_steps(arr):
    a = arr[:]
    n = len(a)
    ids = list(range(n))        # tracks each bar so swaps can glide
    steps, sorted_pos = [], []
    stats = {"Comparisons": 0, "Swaps": 0}

    def add(line, msg, compare=(), swap=()):
        steps.append({
            "line": line, "msg": msg, "stats": dict(stats),
            "state": {"order": ids[:], "compare": list(compare),
                      "swap": list(swap), "sorted": sorted_pos[:]},
        })

    add(0, f"Start with {a}. Each pass pushes the largest remaining value to the end.")
    for i in range(n - 1):
        for j in range(n - 1 - i):
            stats["Comparisons"] += 1
            add(2, f"Compare {a[j]} and {a[j + 1]}", compare=[j, j + 1])
            if a[j] > a[j + 1]:
                x, y = a[j], a[j + 1]
                a[j], a[j + 1] = y, x
                ids[j], ids[j + 1] = ids[j + 1], ids[j]
                stats["Swaps"] += 1
                add(3, f"{x} > {y}, so swap them", swap=[j, j + 1])
            else:
                add(2, f"{a[j]} <= {a[j + 1]}, already in order", compare=[j, j + 1])
        sorted_pos.append(n - 1 - i)
        add(0, f"Pass {i + 1} done: {a[n - 1 - i]} is now in its final place")
    sorted_pos[:] = list(range(n))
    add(0, f"Sorted! Result: {a}")
    return steps

def create_animation(arr, path="frontend/bubble_sort.html"):
    steps = bubble_sort_steps(arr)
    data = {"title": "Bubble Sort", "renderer": "bars", "values": arr,
            "code": CODE, "steps": steps}
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_html(data))
    return path, len(steps)

if __name__ == "__main__":
    path, n = create_animation([5, 2, 9, 1, 7, 3])
    print("Created", path, "with", n, "steps")