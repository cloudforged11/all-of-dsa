from player import build_html

def _parse(op):
    parts = str(op).strip().split()
    if not parts:
        return "", None
    return parts[0].lower(), (parts[1] if len(parts) > 1 else None)

# ---------- Stack ----------
STACK_CODE = [
    "push(x):    items.append(x)",
    "pop():      return items.pop()",
    "peek():     return items[-1]",
    "is_empty(): return len(items) == 0",
]

def stack_steps(ops):
    items, steps = [], []
    stats = {"Size": 0, "Pushes": 0, "Pops": 0}

    def add(line, msg, hi=None, new=None, removed=None):
        stats["Size"] = len(items)
        steps.append({"line": line, "msg": msg, "stats": dict(stats),
                      "state": {"kind": "stack", "items": items[:], "hi": hi,
                                "new": new, "removed": removed}})

    add(3, "Start with an empty stack. Last in, first out (LIFO).")
    for op in ops:
        cmd, v = _parse(op)
        if cmd == "push" and v is not None:
            items.append(v)
            stats["Pushes"] += 1
            add(0, f"push({v}): put it on top of the stack", new=len(items) - 1)
        elif cmd == "pop":
            if not items:
                add(3, "pop(): the stack is empty, so there is nothing to remove (underflow)")
            else:
                x = items.pop()
                stats["Pops"] += 1
                add(1, f"pop(): remove the top item, {x}", removed=x)
        elif cmd == "peek":
            if not items:
                add(3, "peek(): the stack is empty")
            else:
                add(2, f"peek(): the top item is {items[-1]}. It stays on the stack.", hi=len(items) - 1)
        else:
            add(3, f"Skipped '{op}' (not a stack operation)")
    add(3, f"Done. Stack from bottom to top: {items}")
    return steps

# ---------- Queue ----------
QUEUE_CODE = [
    "enqueue(x): items.append(x)      # join at the rear",
    "dequeue():  return items.pop(0)  # leave from the front",
    "front():    return items[0]",
    "is_empty(): return len(items) == 0",
]

def queue_steps(ops):
    items, steps = [], []
    stats = {"Size": 0, "Enqueues": 0, "Dequeues": 0}

    def add(line, msg, hi=None, new=None, removed=None):
        stats["Size"] = len(items)
        steps.append({"line": line, "msg": msg, "stats": dict(stats),
                      "state": {"kind": "queue", "items": items[:], "hi": hi,
                                "new": new, "removed": removed}})

    add(3, "Start with an empty queue. First in, first out (FIFO).")
    for op in ops:
        cmd, v = _parse(op)
        if cmd == "enqueue" and v is not None:
            items.append(v)
            stats["Enqueues"] += 1
            add(0, f"enqueue({v}): join the queue at the rear", new=len(items) - 1)
        elif cmd == "dequeue":
            if not items:
                add(3, "dequeue(): the queue is empty, so there is nothing to remove (underflow)")
            else:
                x = items.pop(0)
                stats["Dequeues"] += 1
                add(1, f"dequeue(): the front item, {x}, leaves the queue", removed=x)
        elif cmd == "front":
            if not items:
                add(3, "front(): the queue is empty")
            else:
                add(2, f"front(): the next to leave is {items[0]}. It stays in the queue.", hi=0)
        else:
            add(3, f"Skipped '{op}' (not a queue operation)")
    add(3, f"Done. Queue from front to rear: {items}")
    return steps

# ---------- Linked list ----------
LL_CODE = [
    "insert_head(x): new.next = head; head = new",
    "insert_tail(x): walk to the last node; last.next = new",
    "delete(x):      walk to x; previous.next = x.next",
    "search(x):      walk until node.value == x",
]

def linked_list_steps(ops):
    items, steps = [], []
    stats = {"Length": 0, "Nodes visited": 0}

    def add(line, msg, hi=None, found=None, new=None, dele=None):
        stats["Length"] = len(items)
        steps.append({"line": line, "msg": msg, "stats": dict(stats),
                      "state": {"kind": "ll", "items": items[:], "hi": hi or [],
                                "found": found, "new": new, "dele": dele}})

    add(0, "Start with an empty list: HEAD points to NULL.")
    for op in ops:
        cmd, v = _parse(op)
        if cmd == "insert_head" and v is not None:
            items.insert(0, v)
            add(0, f"insert_head({v}): the new node points to the old head, then HEAD points to the new node", new=0)
        elif cmd == "insert_tail" and v is not None:
            for k in range(len(items)):
                stats["Nodes visited"] += 1
                more = ", it has a next node, keep going" if k < len(items) - 1 else ", this is the last node"
                add(1, f"Walk along the list: at {items[k]}{more}", hi=[k])
            items.append(v)
            add(1, f"insert_tail({v}): the last node now points to the new node", new=len(items) - 1)
        elif cmd == "delete" and v is not None:
            hit = None
            for k in range(len(items)):
                stats["Nodes visited"] += 1
                if items[k] == v:
                    hit = k
                    add(2, f"Found {v}. The node before it will skip over it", dele=k)
                    break
                add(2, f"Check {items[k]}: not {v}, move on", hi=[k])
            if hit is None:
                add(2, f"delete({v}): {v} is not in the list, nothing changes")
            else:
                items.pop(hit)
                add(2, f"Node {v} removed: the previous node (or HEAD) now points to the next one")
        elif cmd == "search" and v is not None:
            hit = None
            for k in range(len(items)):
                stats["Nodes visited"] += 1
                if items[k] == v:
                    hit = k
                    add(3, f"Found {v} at position {k}", found=k)
                    break
                add(3, f"Check {items[k]}: not {v}, move on", hi=[k])
            if hit is None:
                add(3, f"search({v}): reached NULL, {v} is not in the list")
        else:
            add(0, f"Skipped '{op}' (not a linked list operation)")
    add(0, f"Done. List from HEAD: {items}")
    return steps

STRUCTS = {
    "stack": (stack_steps, "Stack (LIFO)", STACK_CODE, "boxes", 350,
              ["push 5", "push 8", "push 3", "peek", "pop", "pop", "push 9"]),
    "queue": (queue_steps, "Queue (FIFO)", QUEUE_CODE, "boxes", 200,
              ["enqueue 5", "enqueue 8", "enqueue 3", "front", "dequeue", "enqueue 9", "dequeue"]),
    "linked_list": (linked_list_steps, "Singly Linked List", LL_CODE, "linkedlist", 260,
                    ["insert_head 5", "insert_tail 8", "insert_tail 3", "insert_head 1", "search 8", "delete 5"]),
}

def create_structure_animation(algorithm, operations=None):
    fn, title, code, renderer, height, default = STRUCTS[algorithm]
    ops = (operations or default)[:10]
    steps = fn(ops)
    data = {"title": title, "renderer": renderer, "values": [], "code": code,
            "stage_height": height, "steps": steps}
    path = f"frontend/{algorithm}.html"
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_html(data))
    return path, len(steps)

if __name__ == "__main__":
    for name in STRUCTS:
        path, n = create_structure_animation(name)
        print("Created", path, "with", n, "steps")