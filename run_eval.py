"""
Run N games vs Mortal and summarise Player 0 performance.
Each game runs in its own subprocess.
Failed games are skipped and extra games are run to reach the target count.
"""
import subprocess, json, os, random, sys
from datetime import datetime

TARGET_GAMES = 10
MAX_ATTEMPTS = 20

ranks = []
final_scores = []
game_idx = 0
attempt = 0

while len(ranks) < TARGET_GAMES and attempt < MAX_ATTEMPTS:
    log_dir = f"./logs_vs_mortal/game_{game_idx}"
    os.makedirs(log_dir, exist_ok=True)

    seed_a = random.randint(0, 100000)
    seed_b = random.randint(0, 100000)

    script = f"""
import mjai
mjai.Simulator(
    ["mybot.zip", "mortal.zip", "examples/shanten.zip", "examples/tsumogiri.zip"],
    logs_dir="{log_dir}",
    timeout=60.0,
    seed=({seed_a}, {seed_b}),
).run()
"""
    print(f"=== [{datetime.now().strftime('%H:%M:%S')}] Game {len(ranks)+1}/{TARGET_GAMES} (attempt {attempt+1}, seed=({seed_a},{seed_b})) ===")
    result = subprocess.run(
        [sys.executable, "-c", script],
        capture_output=True, text=True,
    )

    summary_path = os.path.join(log_dir, "summary.json")

    if result.returncode != 0 or not os.path.exists(summary_path):
        print(f"  FAILED - skipping (retrying with new seed)")
        if result.stderr:
            # Print last 200 chars of error for debugging
            print(f"  Error: ...{result.stderr[-200:]}")
        attempt += 1
        game_idx += 1
        continue

    with open(summary_path) as f:
        summary = json.load(f)

    rank = summary["rank"][0]
    score = summary["kyoku"][-1]["end_kyoku_scores"][0]
    ranks.append(rank)
    final_scores.append(score)
    print(f"  [{datetime.now().strftime('%H:%M:%S')}] Player 0: Rank {rank}, Score {score}")

    attempt += 1
    game_idx += 1

# ── Summary ──
if ranks:
    print("\n" + "=" * 50)
    print(f"Results over {len(ranks)} games ({attempt} attempts, {attempt - len(ranks)} failed):")
    print(f"  Average rank:  {sum(ranks)/len(ranks):.2f}")
    print(f"  Average score: {sum(final_scores)/len(final_scores):.0f}")
    print(f"  Rank distribution: 1st:{ranks.count(1)} 2nd:{ranks.count(2)} 3rd:{ranks.count(3)} 4th:{ranks.count(4)}")
    print(f"  Best score:  {max(final_scores)}")
    print(f"  Worst score: {min(final_scores)}")
    print(f"  1st place rate: {ranks.count(1)/len(ranks)*100:.0f}%")
else:
    print("No games completed successfully.")