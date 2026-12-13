import os, sys, json
from dotenv import load_dotenv
from groq import Groq

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "algorithms"))
from make_animation import create_animation

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = "qwen/qwen3.8-27b"   # same model that worked in test_llm.py

# ---- the tool ----
def visualize(algorithm, array):
    if algorithm != "bubble_sort":
        return "Only bubble_sort is supported right now."
    path, n = create_animation(array)
    return f"Animation saved to {path} with {n} steps."

TOOL_FUNCTIONS = {"visualize": visualize}

# ---- tool description the LLM reads ----
TOOLS = [{
    "type": "function",
    "function": {
        "name": "visualize",
        "description": "Create an animation of a DSA algorithm running on an input array. Supported algorithms: bubble_sort.",
        "parameters": {
            "type": "object",
            "properties": {
                "algorithm": {"type": "string"},
                "array": {"type": "array", "items": {"type": "integer"}},
            },
            "required": ["algorithm", "array"],
        },
    },
}]

messages = [{"role": "system",
             "content": "You are a DSA tutor. Use tools when they help. Keep explanations short."}]

# ---- the agent loop ----
def run_agent(question):
    messages.append({"role": "user", "content": question})
    while True:
        resp = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS)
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
        print("\nAgent:", run_agent(q))