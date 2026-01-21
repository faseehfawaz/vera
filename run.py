from engine.vera_engine import *
import json

with open("output/results.json", "w") as f:
    json.dump(results, f, indent=4)

print(results)
