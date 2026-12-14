import sys, json, time
sys.path.insert(0, "agent")
import agent as A
from groq import RateLimitError

with open("evals/questions.json", encoding="utf-8") as f:
    questions = json.load(f)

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
    ok = (set(q["expected_tools"]).issubset(used)
          and not any(t in used for t in forbidden)
          and not answer.startswith("ERROR"))
    passed += ok
    results.append({"question": q["question"], "expected": q["expected_tools"],
                    "used": used, "passed": ok, "answer": answer})
    print(("PASS" if ok else "FAIL"), "|", q["question"], "| used:", used)
    time.sleep(15)   # stay under free-tier limits

print(f"\nScore: {passed}/{len(questions)}")
with open("evals/results.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2)