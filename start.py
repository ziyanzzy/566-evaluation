import mjai

submissions = [
    "mybot.zip",
    "examples/shanten.zip",
    "examples/tsumogiri.zip",
    "examples/tsumogiri.zip",
]

for i in range(10):
    print(f"=== Game {i+1} ===")
    mjai.Simulator(submissions, logs_dir=f'./logs/game_{i}', timeout=20.0).run()