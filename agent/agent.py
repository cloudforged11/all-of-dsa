import os, sys, json
from dotenv import load_dotenv
from groq import Groq
import subprocess, tempfile

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "algorithms"))
from knowledge import search_notes
from make_animation import create_animation
from groq import RateLimitError
from groq import RateLimitError, BadRequestError
from binary_search import create_binary_animation
from bfs import create_bfs_animation
from sorting import create_sort_animation, SORTS
from structures import create_structure_animation, STRUCTS

load_dotenv()
def get_key():
    key = os.getenv("GROQ_API_KEY")
    if key:
        return key
    try:
        import streamlit as st
        return st.secrets["GROQ_API_KEY"]
    except Exception:
        return None

client = Groq(api_key=get_key())

MODELS = ["openai/gpt-oss-20b", "openai/gpt-oss-120b", "qwen/qwen3.8-27b"]   # same model that worked in test_llm.py
LAST_ANIMATION = {"path": None}
TOOL_LOG = []

# ---- the tool ----
def visualize(algorithm, array=None, target=None, edges=None, start=None, operations=None):
    if algorithm == "bubble_sort":
        if not array:
            return "bubble_sort needs an array."
        path, n = create_animation(array)
    elif algorithm == "binary_search":
        if not array or target is None:
            return "binary_search needs an array and a target."
        path, n = create_binary_animation(array, target)
    elif algorithm == "bfs":
        if not edges or start is None:
            return "bfs needs edges and a start node."
        path, n = create_bfs_animation(edges, start)
    elif algorithm in SORTS:
        if not array:
            return f"{algorithm} needs an array."
        if len(array) > 15:
            return "Use at most 15 values so the animation stays readable."
        path, n = create_sort_animation(algorithm, array)
    elif algorithm in STRUCTS:
        path, n = create_structure_animation(algorithm, operations)
    else:
        return "Not supported. Supported algorithms: bubble_sort, binary_search, bfs, insertion_sort, selection_sort, quick_sort ."
    LAST_ANIMATION["path"] = path
    return f"Animation saved to {path} with {n} steps."

def run_code(code, tests):
    full = code + "\n\n" + tests + "\nprint('ALL TESTS PASSED')"
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8") as f:
        f.write(full)
        path = f.name
    try:
        r = subprocess.run([sys.executable, path], capture_output=True, text=True, timeout=5)
        out = (r.stdout + r.stderr).strip()
        return out[-1500:] if out else "No output"
    except subprocess.TimeoutExpired:
        return "Timed out after 5 seconds"
    finally:
        os.remove(path)

TOOL_FUNCTIONS = {"visualize": visualize, "search_notes": search_notes, "run_code": run_code}

# ---- tool description the LLM reads ----
TOOLS = [
        {
        "type": "function",
        "function": {
            "name": "visualize",
            "description": "Create an animation of a DSA algorithm or data structure. Use whenever the user asks to show, visualize or animate one. Supported: bubble_sort, insertion_sort, selection_sort, quick_sort (need array), binary_search (array and target), bfs (edges and start), stack, queue, linked_list (optional operations; a demo is used if none given).",
            "parameters": {
                "type": "object",
                "properties": {
                    "algorithm": {"type": "string"},
                    "array": {"type": "array", "items": {"type": "integer"}},
                    "target": {"type": "integer", "description": "Value to search for (binary_search only)"},
                    "edges": {"type": "array", "items": {"type": "array", "items": {"type": "integer"}},
                              "description": "Graph edges as [a, b] pairs (bfs only)"},
                    "start": {"type": "integer", "description": "Start node (bfs only)"},
                    "operations": {"type": "array", "items": {"type": "string"},
                                   "description": "stack: 'push 5', 'pop', 'peek'. queue: 'enqueue 5', 'dequeue', 'front'. linked_list: 'insert_head 5', 'insert_tail 7', 'delete 5', 'search 7'."},
                },
                "required": ["algorithm"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_notes",
            "description": "Search the DSA notes for definitions, intuition, complexity and common mistakes of an algorithm or data structure.",
            "parameters": {
                "type": "object",
                "properties": {"query": {"type": "string"}},
                "required": ["query"],
            },
        },
    },
        {
        "type": "function",
        "function": {
            "name": "run_code",
            "description": "Run Python code together with assert-based tests and return the result. Use this to verify any code before showing it to the user.",
            "parameters": {
                "type": "object",
                "properties": {
                    "code": {"type": "string", "description": "The Python function to test"},
                    "tests": {"type": "string", "description": "Python assert statements that test the code"},
                },
                "required": ["code", "tests"],
            },
        },
    },
]

if os.getenv("ENABLE_RUN_CODE", "false").lower() != "true":
    TOOLS = [t for t in TOOLS if t["function"]["name"] != "run_code"]

messages = [{"role": "system",
             "content": "You are a DSA tutor. For concept questions, call search_notes first and answer from the notes. When the user asks to show, visualize, animate or see an algorithm run, you MUST call the visualize tool and must not write a manual trace yourself. After visualize succeeds, tell the user to open the saved HTML file. Keep explanations short.When the user asks for code, write it in Python, call run_code with assert tests, and if it fails, fix it and call run_code again. Only show code that passed. Keep explanations short. If visualize says an algorithm is not supported, tell the user that. Never animate a different algorithm instead. When you use search_notes, mention the note name you used, like (source: array.md). If the notes don't cover the question, say so, then answer from general knowledge. If the user asks to explain AND show/animate, call search_notes first, then visualize. Use exactly the values the user gave and never change or invent them. If they gave none, pick a small example and say which one you used. When calling run_code, put the function in 'code' and the assert statements in 'tests'; never use 'pass' as tests."}]

def call_llm():
    for model in MODELS:
        for attempt in range(2):
            try:
                return client.chat.completions.create(
                    model=model, messages=messages, tools=TOOLS,
                    max_tokens=700, temperature=0.3,
                )
            except RateLimitError:
                print(f"[rate limited on {model}, trying next model]")
                break
            except BadRequestError:
                print(f"[invalid tool call on {model}, retrying]")
    raise RateLimitError("All models are rate limited", response=None, body=None)


def trim_history(keep=6):
    system = messages[:1]
    rest = [m for m in messages[1:]
            if isinstance(m, dict) and m["role"] in ("user", "assistant") and m.get("content")]
    messages[:] = system + rest[-keep:]

# ---- the agent loop ----
def run_agent(question):
    trim_history()
    messages.append({"role": "user", "content": question})
    while True:
        resp = call_llm()
        msg = resp.choices[0].message

        if msg.tool_calls:
            messages.append(msg)
            for call in msg.tool_calls:
                args = json.loads(call.function.arguments)
                print(f"[agent used tool: {call.function.name} {args}]")
                TOOL_LOG.append(call.function.name)
                result = TOOL_FUNCTIONS[call.function.name](**args)
                messages.append({"role": "tool", "tool_call_id": call.id,
                                 "name": call.function.name, "content": result})
            continue

        messages.append({"role": "assistant", "content": msg.content})
        return msg.content

if __name__ == "__main__":
    while True:
        q = input("\nYou: ")
        if q.strip().lower() in ("exit", "quit"):
            break
        try:
            print("\nAgent:", run_agent(q))
        except RateLimitError:
            print("\nAgent: Rate limit reached. Wait a minute and try again.")
        except RuntimeError as e:
            print("\nAgent:", e)