# MovieDB · Reference solution

## Practice → solution

[Compare both branch tips on GitHub](https://github.com/xueranm/Django-project/compare/movie-practice..movie-solution) · [Practice source](https://github.com/xueranm/Django-project/tree/movie-practice/movies/) · [Solution source](movies/)

Red lines are practice code. Green lines are the fix. Use two dots to compare the snapshots directly. A three-dot comparison starts at the common ancestor and may include unrelated files.

From the repository root, with no branch switch required:

~~~bash
git fetch origin
# Implementation only
git diff origin/movie-practice..origin/movie-solution -- movies/
# One file
git diff origin/movie-practice..origin/movie-solution -- movies/views.py
# Compare your current local files to the answer, including unstaged edits
git diff -R origin/movie-solution -- movies/
~~~

Start the server using the setup instructions below. Run checks from a second terminal in the same repository. The tests reset watchlist entries 1 and 2.

### Six fixes · [check_api.py](check_api.py)

Run `python3 check_api.py`.

| Test | What changed |
|---|---|
| test_search | Use icontains so trimmed mixed-case fragments match titles. |
| test_bounds | Include the lower bound. A range of 2010 to 2010 must include 2010. |
| test_invalid | Reject reversed year ranges with 400 before querying. |
| test_missing | Use get_object_or_404 to translate a missing movie to 404. |
| test_save | get_or_create persists the entry and distinguishes 201 from duplicate 409. |
| test_remove | Return 204 without a body after deletion. A second deletion returns 404. |

### views.py

[Before](https://github.com/xueranm/Django-project/blob/movie-practice/movies/views.py#L15) · [After](movies/views.py#L15)

~~~diff
@@ -14,3 +14,3 @@
     def validate(self, data):
-        if False:
+        if data["min_year"] > data["max_year"]:
             raise serializers.ValidationError("Invalid range")
@@ -24,4 +24,4 @@
     args = params.validated_data
-    rows = Movie.objects.filter(title__exact=args["q"].strip(),
+    rows = Movie.objects.filter(title__icontains=args["q"].strip(),
-                                year__gt=args["min_year"], year__lte=args["max_year"])
+                                year__gte=args["min_year"], year__lte=args["max_year"])
     return Response(list(rows.order_by("id").values("id", "title", "year")))
@@ -37,7 +37,7 @@
 def change(request, pk):
-    movie = Movie.objects.get(pk=pk)
+    movie = get_object_or_404(Movie, pk=pk)
     if request.method == "DELETE":
         get_object_or_404(Entry, movie=movie).delete()
-        return Response(status=200)
+        return Response(status=204)
-    created = not Entry.objects.filter(movie=movie).exists()
+    entry, created = Entry.objects.get_or_create(movie=movie)
     return Response(status=201 if created else 409)
~~~

## Setup and original exercise


Original single-user practice API. Local use only. Start one stack at a time. Python 3.12 with a fresh virtual environment and SQLite.

~~~sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate --run-syncdb
python manage.py loaddata catalog.json
python manage.py runserver 127.0.0.1:8765 --noreload
~~~

In another terminal run **python3 check_api.py** from this folder. Tests reset demo entries 1 and 2. Stop the server before switching branches.

## Acceptance criteria

1. GET /api/movies/?q=moon returns a JSON array of id, title and year sorted by id. Trim whitespace and ignore case for substring matching.
2. Combine optional min_year and max_year with title. Include both endpoints (0–9999).
3. Reject reversed or nonnumeric ranges with 400.
4. POST /api/watchlist/999/ returns 404 for unknown movies.
5. POST /api/watchlist/1/ returns 201, then GET /api/watchlist/ includes 1 in sorted ids. Repeat POST returns 409.
6. DELETE /api/watchlist/1/ returns 204, then 404 if repeated. Never delete the movie itself.

Spend 5 minutes reproducing, 40 fixing and 15 checking edge cases. Keep the tests unchanged. Compare movie-solution after finishing.
