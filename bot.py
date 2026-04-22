"""
Top-level entry point for mjai.app Simulator.

Usage:  python bot.py <player_id>

Directory layout inside the zip:
    bot.py                          <- this file (zip root)
    cs566/
        __init__.py
        bot.py                      <- Bot class (MahjongDecisionNet)
        gamestate.py
        model.py
        logger.py
        best_dahai.pt
        best_tsumo.pt
"""

import sys
import os
import json

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from cs566.bot import Bot


def main():
    if len(sys.argv) < 2:
        print("Usage: python bot.py <player_id>", file=sys.stderr)
        sys.exit(1)

    player_id = int(sys.argv[1])
    bot = Bot()

    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue

        try:
            events = json.loads(line)

            # Inject the correct player_id into start_game
            for ev in events:
                if ev.get("type") == "start_game":
                    ev["id"] = player_id

            raw_res = bot.react(json.dumps(events))

            # Sanitise: fix non-standard response types and strip
            # custom fields that might confuse the Simulator
            res = json.loads(raw_res)

            # mjai expects "none" for start_game / end_game acks
            if res.get("type") in ("start_game", "end_game"):
                res["type"] = "none"

            # Remove non-standard fields the Simulator doesn't know
            for key in ("meta", "skip_play", "first_action", "chi_count"):
                res.pop(key, None)

            raw_res = json.dumps(res, separators=(",", ":"))

        except Exception as exc:
            print(f"[bot.py] error: {exc}", file=sys.stderr)
            raw_res = json.dumps({"type": "none"}, separators=(",", ":"))

        print(raw_res, flush=True)


if __name__ == "__main__":
    main()