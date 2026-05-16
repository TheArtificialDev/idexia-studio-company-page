import csv, json, sys

def csv_to_json(csv_path, json_path=None):
    with open(csv_path) as f:
        rows = list(csv.DictReader(f))
    output = json.dumps(rows, indent=2)
    if json_path:
        open(json_path, 'w').write(output)
        print(f"Written to {json_path}")
    else:
        print(output)

csv_to_json(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
