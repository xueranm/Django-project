import json
from pathlib import Path

CATALOG = json.loads(Path("products.json").read_text())


def descendants(root):
    found = {root}
    for child in CATALOG["tree"].get(root, []):
        found.add(child)
    return found


def handle(action, body):
    if action != "find":
        return 404, {}
    categories = descendants(body["category"])
    region = body["region"].strip()
    ceiling = int(body.get("maxPrice", 99999))
    products = [p for p in CATALOG["items"] if p["category"] in categories
                and {"code": region} in p["regions"] and p["price"] < ceiling]
    products.sort(key=lambda p: (p["id"], p["price"]))
    return 200, [p["id"] for p in products]
