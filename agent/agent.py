import os, sys, json
from dotenv import load_dotenv
from groq import Groq

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "algorithms"))
from knowledge import search_notes
from make_animation import create_animation
from groq import RateLimitError
from groq import RateLimitError, BadRequestError

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = "qwen/qwen3.8-27b"   # same model that worked in test_llm.py

# ---- the tool ----
def visualize(algorithm, array):
    if algorithm != "bubble_sort":
        return "Only bubble_sort is supported right now."
    path, n = create_animation(array)
    return f"Animation saved to {path} with {n} steps."

TOOL_FUNCTIONS = {"visualize": visualize, "search_notes": search_notes}

# ---- tool description the LLM reads ----
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "visualize",
            "description": "Create an animation of a DSA algorithm running on an input array. Use this whenever the user asks to show, visualize or animate an algorithm. Supported algorithms: bubble_sort.",
            "parameters": {
                "type": "object",
                "properties": {
                    "algorithm": {"type": "string"},
                    "array": {"type": "array", "items": {"type": "integer"}},
                },
                "required": ["algorithm", "array"],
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
]

messages = [{"role": "system",
             "content": "You are a DSA tutor. For concept questions, call search_notes first and answer from the notes. When the user asks to show, visualize, animate or see an algorithm run, you MUST call the visualize tool and must not write a manual trace yourself. After visualize succeeds, tell the user to open the saved HTML file. Keep explanations short."}]

def call_llm():
    for attempt in range(3):
        try:
            return client.chat.completions.create(
                model=MODEL, messages=messages, tools=TOOLS,
                max_tokens=700, temperature=0.3,
            )
        except BadRequestError:
            print(f"[invalid tool call, retrying {attempt + 1}/3]")
    raise RuntimeError("Model kept producing invalid tool calls")

# ---- the agent loop ----
def run_agent(question):
    messages.append({"role": "user", "content": question})
    while True:
        resp = call_llm()
        msg = resp.choices[0].message

        if msg.tool_calls:
            messages.append(msg)
            for call in msg.tool_calls:
                args = json.loads(call.function.arguments)
                print(f"[agent used tool: {call.function.name} {args}]")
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