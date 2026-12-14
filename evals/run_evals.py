import sys, json, time
sys.path.insert(0, "agent")
import agent as A
from groq import RateLimitError

with open("evals/questions.json", encoding="utf-8") as f:
    questions = json.load(f)
    if len(sys.argv) > 1:
        keys = sys.argv[1:]
        questions = [q for q in questions if any(k.lower() in q["question"].lower() for k in keys)]

results, passed = [], 0
for q in questions:
    A.messages[:] = A.messages[:1]   # reset conversation, keep system prompt
    A.TOOL_LOG.clear()
    answer = ""
    for attempt in range(2):
        try:
            answer = A.run_agent(q["question"])
            break
        except RateLimitError:
            print("Rate limit, waiting 60s...")
            time.sleep(60)
        except Exception as e:
            answer = f"ERROR: {e}"
            break

    used = list(dict.fromkeys(A.TOOL_LOG))
    forbidden = q.get("forbidden_tools", [])
    must = q.get("must_mention", [])
    ok = (set(q["expected_tools"]).issubset(used)
          and not any(t in used for t in forbidden)
          and (not must or any(m in answer.lower() for m in must))
          and not any(m in answer for m in q.get("must_not_mention", []))
          and not answer.startswith("ERROR"))

print(f"\nScore: {passed}/{len(questions)}")
with open("evals/results.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2)