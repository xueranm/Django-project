import json
from pathlib import Path

MOVIES = json.loads(Path("movies.json").read_text())


def handle(action, body):
    if action != "find":
        return 404, {}
    scope = body.get("scope", "all")
    needle = body.get("q", "").strip().lower()
    results = []
    for movie in MOVIES:
        if not movie["published"]:
            continue
        fields = ["title", "celebs"] if scope == "all" else [scope]
        if not any(needle in movie[k].lower() for k in fields):
            continue
        if any(movie[k] != body[k] for k in ("director", "writer", "genre") if k in body):
            continue
        if not body.get("minYear", 0) <= movie["year"] <= body.get("maxYear", 9999):
            continue
        if not body.get("minRating", 0) <= movie["rating"] <= body.get("maxRating", 10):
            continue
        results.append(movie["id"])
    return 200, results
