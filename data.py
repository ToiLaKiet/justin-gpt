import argparse
import json

parser = argparse.ArgumentParser()
parser.add_argument("path", type=str, help="Path to JSON file")
args = parser.parse_args()

with open(args.path, "r", encoding="utf-8") as f:
    data = json.load(f)

print("'story column", data[0]["story"][:30])
print("'summary column", data[0]["summary"][:30])
print("instruction column", data[0]["instruction"])
print("source column", data[0]["source"][:30])


print("Number of columns:", len(data[0]))
print("Columns:", list(data[0].keys()))
print("Number of rows:", len(data))
