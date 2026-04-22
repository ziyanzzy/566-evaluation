import json
import os

ranks = []
final_scores = []

for i in range(10):
    summary_path = f"./logs/game_{i}/summary.json"
    if os.path.exists(summary_path):
        with open(summary_path) as f:
            summary = json.load(f)
        rank = summary["rank"][0]
        score = summary["kyoku"][-1]["end_kyoku_scores"][0]
        ranks.append(rank)
        final_scores.append(score)
        print(f"Game {i+1}: Rank {rank}, Score {score}")

print("\n" + "=" * 50)
print(f"Results over {len(ranks)} games:")
print(f"  Average rank:  {sum(ranks)/len(ranks):.2f}")
print(f"  Average score: {sum(final_scores)/len(final_scores):.0f}")
print(f"  Rank distribution: " + ", ".join(f"{i+1}st: {ranks.count(i+1)}" for i in range(4)))
print(f"  Best score:  {max(final_scores)}")
print(f"  Worst score: {min(final_scores)}")
print(f"  1st place rate: {ranks.count(1)/len(ranks)*100:.0f}%")