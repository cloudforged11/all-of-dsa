from player import build_html

class Rec:
    def __init__(self, arr):
        self.a = arr[:]
        self.n = len(arr)
        self.ids = list(range(self.n))
        self.sorted, self.pivot = [], []
        self.stats = {"Comparisons": 0, "Swaps": 0}
        self.steps = []

    def add(self, line, msg, compare=(), swap=()):
        self.steps.append({
            "line": line, "msg": msg, "stats": dict(self.stats),
            "state": {"order": self.ids[:], "compare": list(compare), "swap": list(swap),
                      "sorted": self.sorted[:], "pivot": self.pivot[:]},
        })

    def swap(self, i, j, line, msg):
        self.a[i], self.a[j] = self.a[j], self.a[i]
        self.ids[i], self.ids[j] = self.ids[j], self.ids[i]
        self.stats["Swaps"] += 1
        self.add(line, msg, swap=[i, j])

    def finish(self):
        self.pivot = []
        self.sorted = list(range(self.n))
        self.add(0, f"Sorted! Result: {self.a}")
        return self.steps

# ---------- Insertion sort ----------
INSERTION_CODE = [
    "for i in range(1, n):",
    "    j = i",
    "    while j > 0 and a[j - 1] > a[j]:",
    "        swap(a[j - 1], a[j])",
    "        j -= 1",
]

def insertion_sort_steps(arr):
    r = Rec(arr)
    r.add(0, f"Start with {r.a}. Grow a sorted part on the left, one value at a time.")
    for i in range(1, r.n):
        key = r.a[i]
        j = i
        r.pivot = [j]
        r.add(1, f"Take {key} and insert it into the left part")
        while j > 0:
            r.stats["Comparisons"] += 1
            r.add(2, f"Compare {r.a[j - 1]} and {key}", compare=[j - 1, j])
            if r.a[j - 1] > r.a[j]:
                r.pivot = [j - 1]
                r.swap(j - 1, j, 3, f"{r.a[j - 1]} > {key}, so move {key} one step left")
                j -= 1
            else:
                r.add(2, f"{r.a[j - 1]} <= {key}, so {key} stays here", compare=[j - 1, j])
                break
        r.pivot = []
    return r.finish()

# ---------- Selection sort ----------
SELECTION_CODE = [
    "for i in range(n - 1):",
    "    smallest = i",
    "    for j in range(i + 1, n):",
    "        if a[j] < a[smallest]:",
    "            smallest = j",
    "    swap(a[i], a[smallest])",
]

def selection_sort_steps(arr):
    r = Rec(arr)
    r.add(0, f"Start with {r.a}. Each pass picks the smallest remaining value and places it at the front.")
    for i in range(r.n - 1):
        m = i
        r.pivot = [m]
        r.add(1, f"Pass {i + 1}: assume {r.a[m]} (position {i}) is the smallest so far")
        for j in range(i + 1, r.n):
            r.stats["Comparisons"] += 1
            r.add(3, f"Compare {r.a[j]} with the smallest so far ({r.a[m]})", compare=[j])
            if r.a[j] < r.a[m]:
                m = j
                r.pivot = [m]
                r.add(4, f"{r.a[m]} is smaller: it is the new smallest", compare=[j])
        if m != i:
            r.swap(i, m, 5, f"Swap the smallest ({r.a[m]}) into position {i}")
        r.pivot = []
        r.sorted.append(i)
        r.add(0, f"Position {i} is final: {r.a[i]}")
    return r.finish()

# ---------- Quick sort ----------
QUICK_CODE = [
    "def quick_sort(a, lo, hi):",
    "    pivot = a[hi]; i = lo",
    "    for j in range(lo, hi):",
    "        if a[j] < pivot:",
    "            swap(a[i], a[j]); i += 1",
    "    swap(a[i], a[hi])",
    "    quick_sort(left); quick_sort(right)",
]

def quick_sort_steps(arr):
    r = Rec(arr)
    r.add(0, f"Start with {r.a}. Pick a pivot, put smaller values left and larger values right, repeat on each side.")

    def qs(lo, hi):
        if lo > hi:
            return
        if lo == hi:
            r.sorted.append(lo)
            r.add(6, f"{r.a[lo]} is alone, so it is in its final place")
            return
        pivot_val = r.a[hi]
        r.pivot = [hi]
        r.add(1, f"Positions {lo}-{hi}: choose the last value, {pivot_val}, as the pivot")
        i = lo
        for j in range(lo, hi):
            r.stats["Comparisons"] += 1
            r.add(3, f"Compare {r.a[j]} with pivot {pivot_val}", compare=[j])
            if r.a[j] < pivot_val:
                if i != j:
                    r.swap(i, j, 4, f"{r.a[j]} < {pivot_val}: move it to the left side")
                else:
                    r.add(4, f"{r.a[j]} < {pivot_val}: already on the left side", compare=[j])
                i += 1
        if i != hi:
            r.swap(i, hi, 5, f"Put the pivot {pivot_val} between the smaller and larger values")
        r.pivot = []
        r.sorted.append(i)
        r.add(5, f"Pivot {pivot_val} is in its final place (position {i})")
        qs(lo, i - 1)
        qs(i + 1, hi)

    qs(0, r.n - 1)
    return r.finish()

SORTS = {
    "insertion_sort": (insertion_sort_steps, "Insertion Sort", INSERTION_CODE, "key being inserted"),
    "selection_sort": (selection_sort_steps, "Selection Sort", SELECTION_CODE, "smallest so far"),
    "quick_sort": (quick_sort_steps, "Quick Sort", QUICK_CODE, "pivot"),
}

def create_sort_animation(algorithm, arr):
    fn, title, code, pivot_label = SORTS[algorithm]
    steps = fn(arr)
    data = {"title": title, "renderer": "bars", "values": arr, "code": code,
            "pivot_label": pivot_label, "steps": steps}
    path = f"frontend/{algorithm}.html"
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_html(data))
    return path, len(steps)

if __name__ == "__main__":
    for name in SORTS:
        path, n = create_sort_animation(name, [5, 2, 9, 1, 7, 3])
        print("Created", path, "with", n, "steps")