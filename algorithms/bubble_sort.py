import json

def bubble_sort_steps(arr):
    steps = []
    a = arr[:]
    for i in range(len(a)):
        for j in range(len(a) - i - 1):
            steps.append({"type": "compare", "i": j, "j": j + 1, "array": a[:]})
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                steps.append({"type": "swap", "i": j, "j": j + 1, "array": a[:]})
    steps.append({"type": "done", "array": a[:]})
    return steps

if __name__ == "__main__":
    steps = bubble_sort_steps([5, 2, 9, 1])
    print(json.dumps(steps, indent=2))
    print("Total steps:", len(steps))