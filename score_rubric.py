# score_rubric.py
import json

with open("rubric.json") as f:
    rubric = json.load(f)

print("Evaluate Coach Atlas Persona\n")

total = 0
for c in rubric["criteria"]:
    print(f"{c['name']}: {c['description']}")
    score = int(input(f"Score (1-5): "))
    total += score

print("\n=== Results ===")
print(f"Total Score: {total} / {len(rubric['criteria'])*5}")
print(f"Average: {total/len(rubric['criteria']):.2f}")
