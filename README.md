# Django · Reference solution

## Practice → solution

[Compare both branch tips on GitHub](https://github.com/xueranm/Django-project/compare/oa-practice..oa-solution) · [Practice source](https://github.com/xueranm/Django-project/tree/oa-practice/lab/) · [Solution source](lab/)

Red lines are practice code. Green lines are the fix. Use two dots to compare the snapshots directly. A three-dot comparison starts at the common ancestor and may include unrelated files.

From the repository root, with no branch switch required:

~~~bash
git fetch origin
# Implementation only
git diff origin/oa-practice..origin/oa-solution -- lab/
# One file
git diff origin/oa-practice..origin/oa-solution -- lab/social.py
# Compare your current local files to the answer, including unstaged edits
git diff -R origin/oa-solution -- lab/
~~~

Start the server using the setup instructions below. Run checks from a second terminal in the same repository. Each check resets the local lab database.

### browse.py

[Before](https://github.com/xueranm/Django-project/blob/oa-practice/lab/browse.py#L10) · [After](lab/browse.py#L10) · [Test cases](cases/browse.json) · `python3 check.py browse`

Walk all descendants, including grandchildren. Trim and uppercase the region, include items priced exactly at the ceiling and sort by price with ID as the tie-breaker.

~~~diff
@@ -9,3 +9,3 @@
     for child in CATALOG["tree"].get(root, []):
-        found.add(child)
+        found.update(descendants(child))
     return found
@@ -17,7 +17,7 @@
     categories = descendants(body["category"])
-    region = body["region"].strip()
+    region = body["region"].strip().upper()
     ceiling = int(body.get("maxPrice", 99999))
     products = [p for p in CATALOG["items"] if p["category"] in categories
-                and {"code": region} in p["regions"] and p["price"] < ceiling]
+                and {"code": region} in p["regions"] and p["price"] <= ceiling]
-    products.sort(key=lambda p: (p["id"], p["price"]))
+    products.sort(key=lambda p: (p["price"], p["id"]))
     return 200, [p["id"] for p in products]
~~~

### returns.py

[Before](https://github.com/xueranm/Django-project/blob/oa-practice/lab/returns.py#L6) · [After](lab/returns.py#L6) · [Test cases](cases/returns.json) · `python3 check.py returns`

Day 30 remains eligible. Add the sum of all linked counts to the user’s history. Apply the value bonus at 500 and reject at score 80, including equality.

~~~diff
@@ -5,7 +5,7 @@
         return 200, {"decision": "reject", "reason": "category"}
-    if body["days"] >= 30:
+    if body["days"] > 30:
         return 200, {"decision": "reject", "reason": "late"}
-    history = body["own"]
+    history = body["own"] + sum(body["linked"])
-    score = history * 10 + (30 if body["value"] > 500 else 0)
+    score = history * 10 + (30 if body["value"] >= 500 else 0)
-    decision = "reject" if score > 80 else "review" if score >= 40 else "approve"
+    decision = "reject" if score >= 80 else "review" if score >= 40 else "approve"
     return 200, {"decision": decision, "reason": "risk", "score": score}
~~~

### reviews.py

[Before](https://github.com/xueranm/Django-project/blob/oa-practice/lab/reviews.py#L9) · [After](lab/reviews.py#L9) · [Test cases](cases/reviews.json) · `python3 check.py reviews`

Lowercase before splitting into words so SpAm! is caught but spammer is allowed. Reject ratings above 5. Count only reviews newer than minute − 60 and reject when two are already present. At minute 60 the submission at minute 0 expires.

~~~diff
@@ -8,7 +8,7 @@
     user, now = body["user"], body["minute"]
-    words = re.findall("[a-z]+", body["text"])
+    words = re.findall("[a-z]+", body["text"].lower())
-    if "spam" in words or not 1 <= body["rating"] <= 6:
+    if "spam" in words or not 1 <= body["rating"] <= 5:
         return 400, {}
-    recent = rows("review").filter(data__user=user, data__minute__gte=now - 60)
+    recent = rows("review").filter(data__user=user, data__minute__gt=now - 60)
-    if recent.count() > 2:
+    if recent.count() >= 2:
         return 429, {}
~~~

### search.py

[Before](https://github.com/xueranm/Django-project/blob/oa-practice/lab/search.py#L14) · [After](lab/search.py#L14) · [Test cases](cases/search.json) · `python3 check.py search`

Skip unpublished movies first. Compare a normalized substring against the requested fields. Apply genre, writer and director together and include both endpoints of the year and rating ranges. Equal minimum and maximum values should still match.

~~~diff
@@ -13,12 +13,12 @@
     for movie in MOVIES:
-        if False and not movie["published"]:
+        if not movie["published"]:
             continue
         fields = ["title", "celebs"] if scope == "all" else [scope]
-        if not any(needle == movie[k] for k in fields):
+        if not any(needle in movie[k].lower() for k in fields):
             continue
-        if any(movie[k] != body[k] for k in ("genre",) if k in body):
+        if any(movie[k] != body[k] for k in ("director", "writer", "genre") if k in body):
             continue
-        if not body.get("minYear", 0) < movie["year"] <= body.get("maxYear", 9999):
+        if not body.get("minYear", 0) <= movie["year"] <= body.get("maxYear", 9999):
             continue
-        if not body.get("minRating", 0) < movie["rating"] <= body.get("maxRating", 10):
+        if not body.get("minRating", 0) <= movie["rating"] <= body.get("maxRating", 10):
             continue
~~~

### social.py

[Before](https://github.com/xueranm/Django-project/blob/oa-practice/lab/social.py#L9) · [After](lab/social.py#L9) · [Test cases](cases/social.json) · `python3 check.py social`

Check the exact user–actor pair before writing. One existing match is enough for 400. Persist a new follow, return 404 for an absent unfollow, and delete the matching row on success. After saving a release, call the notification service so only current followers get the title. Reading the database alone has no side effect.

~~~diff
@@ -8,5 +8,5 @@
     if action == "follow":
-        if links.count() > 1:
+        if links.exists():
             return 400, {}
-        links.first()
+        save("follow", user=user, actor=actor)
         return 201, {}
@@ -14,4 +14,4 @@
         if not links.exists():
-            return 400, {}
+            return 404, {}
-        links.first()
+        links.delete()
         return 204, None
@@ -19,3 +19,3 @@
         save("release", actor=actor, title=body["title"])
-        rows("notice").count()
+        notify(actor, body["title"])
         return 201, {}
~~~

### support.py

[Before](https://github.com/xueranm/Django-project/blob/oa-practice/lab/support.py#L9) · [After](lab/support.py#L9) · [Test cases](cases/support.json) · `python3 check.py support`

Store tickets and replies under the same names used by thread reads. Reject whitespace-only replies. A successful create response should be followed by a readable ticket and an ordered conversation.

~~~diff
@@ -8,3 +8,3 @@
         number = rows("ticket").count() + 1
-        save("draft", number=number, title=body["title"])
+        save("ticket", number=number, title=body["title"])
         return 201, number
@@ -14,5 +14,5 @@
     if action == "reply":
-        if not body["text"]:
+        if not body["text"].strip():
             return 400, {}
-        save("draftReply", ticket=ticket, text=body["text"])
+        save("reply", ticket=ticket, text=body["text"])
         return 201, {}
~~~

### wallet.py

[Before](https://github.com/xueranm/Django-project/blob/oa-practice/lab/wallet.py#L16) · [After](lab/wallet.py#L16) · [Test cases](cases/wallet.json) · `python3 check.py wallet`

Reject zero amounts, scope plans to their sender and skip future or underfunded payments. On the due day an exact balance is sufficient. Persist the advanced due date so a later run sees the change.

~~~diff
@@ -15,3 +15,3 @@
     if action == "schedule":
-        if body["sender"] == body["receiver"] or body["amount"] < 0 or body["interval"] <= 0:
+        if body["sender"] == body["receiver"] or body["amount"] <= 0 or body["interval"] <= 0:
             return 400, {}
@@ -20,3 +20,3 @@
     if action == "list":
-        return 200, [p.data for p in rows("plan")]
+        return 200, [p.data for p in rows("plan").filter(data__sender=body["sender"])]
     if action == "run":
@@ -24,3 +24,3 @@
             p = plan.data
-            if p["due"] >= body["day"] or balance(p["sender"]) > p["amount"]:
+            if p["due"] > body["day"] or balance(p["sender"]) < p["amount"]:
                 continue
@@ -28,3 +28,3 @@
             p["due"] += p["interval"]
-            plan.refresh_from_db()
+            plan.save()
         return 200, {}
~~~

### watchlist.py

[Before](https://github.com/xueranm/Django-project/blob/oa-practice/lab/watchlist.py#L11) · [After](lab/watchlist.py#L11) · [Test cases](cases/watchlist.json) · `python3 check.py watchlist`

Unknown movies return 404. Use the caller’s identity instead of a shared guest. Detect a duplicate by the user–movie pair, return 400, and actually delete the row on removal. Verify the next list request.

~~~diff
@@ -10,8 +10,8 @@
     if movie not in [1, 2]:
-        return 400, {}
+        return 404, {}
     match = items.filter(data__movie=movie)
     if action == "add":
-        if match.count() > 1:
+        if match.exists():
             return 400, {}
-        save("saved", movie=movie, user="guest")
+        save("saved", movie=movie, user=user)
         return 201, {}
@@ -20,3 +20,3 @@
             return 404, {}
-        match.first()
+        match.delete()
         return 204, None
~~~

### workflow.py

[Before](https://github.com/xueranm/Django-project/blob/oa-practice/lab/workflow.py#L11) · [After](lab/workflow.py#L11) · [Test cases](cases/workflow.json) · `python3 check.py workflow`

Reject whitespace-only titles. Look up parents and count issues within the same team. Save to the collection read by the board. Verify that the first QA issue is QA-1 even after ENG-1 exists.

~~~diff
@@ -10,10 +10,10 @@
         return 404, {}
-    if not team or not body.get("title", ""):
+    if not team or not body.get("title", "").strip():
         return 400, {}
-    if body.get("parent") and not rows('issue').filter(data__key=body["parent"]).exists():
+    if body.get("parent") and not issues.filter(data__key=body["parent"]).exists():
         return 400, {}
     # This lab has no delete endpoint, so sequence numbers are contiguous.
-    key = f"{team}-{rows('issue').count() + 1}"
+    key = f"{team}-{issues.count() + 1}"
     body.update(team=team, key=key)
-    save("draft", **body)
+    save("issue", **body)
     save("audit", key=key)
~~~

## Setup and original exercise


Python 3.12. Read lab/urls.py → lab/<domain>.py → lab/models.py (SQLite). Run from the repository root.

~~~sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate --run-syncdb
python manage.py runserver 127.0.0.1:8765 --noreload
~~~

## Nine debugging labs · 55 HTTP cases

Original simulations inspired by [candidate reports](https://www.fastprep.io/experience/amazon-oa-2026-5iyv0doc7n). The fixture values, routes, thresholds and response shapes are training choices. No external payments, messages or accounts. Run locally and sequentially only. Each case **clears all records in this lab**. Stop other servers on 8765 first.

In another terminal at the repository root run **python3 check.py social**, replacing social with any module below. Run **python3 check.py** for the full suite. Each cases/DOMAIN.json maps a scenario to ordered steps [action, body, status, optional JSON result]. A null expected result means an empty error body as normalized by the runner. Every command uses POST /api/DOMAIN/ACTION/ with JSON, including reads. Trace one failed step through the controller, business rules and storage. Keep tests unchanged. Allow 40–60 minutes per module.

|Module|Contract|
|---|---|
|social|Follow a user–actor pair once (201, duplicate 400). Unfollow deletes it (204, absent 404). Publishing stores a release and delivers its title to current followers of that actor only.|
|search|Only published movies. Trim and match substrings ignoring case in title, celebs or both (all). Combine genre, writer, director and inclusive year/rating bounds with AND. Return IDs in fixture order.|
|watchlist|Save movie 1 or 2 per user. Reject unknown IDs and absent removals with 404, duplicates with 400. Return saved IDs in insertion order.|
|reviews|Reject whole word spam ignoring ASCII case and punctuation, enforce 1–5 stars and two accepted submissions per user in (minute−60, minute]. Use increasing simulated minutes.|
|browse|Traverse the category tree including descendants. Normalize region, parse integer maxPrice, include equal prices. Sort by price then ID ascending.|
|workflow|Require nonblank team and title. Assign team-local keys starting at 1. Validate same-team parent, preserve optional fields, record the issue and audit event atomically. Board shows issues immediately.|
|wallet|Each user starts with 100 tokens. Require distinct users and positive integer amount and interval. List by sender. Each run processes at most one installment per due, funded plan, records both parties and advances due by the interval.|
|returns|Final-sale category then age over 30 days take priority. Otherwise sum own and linked return counts ×10, add 30 for value ≥500. Review at 40, reject at 80, otherwise approve. Include reason.|
|support|Open a ticket with nonblank title. Accept nonblank replies only on existing tickets. Keep threads separate and chronological.|

Use the supplied JSON types and valid fixture IDs unless a test specifies invalid input. The catalogs are static fixtures; publishing exercises the release/inbox store separately. This lab assumes trusted local callers and sequential commands. No production auth or concurrency guarantees.

Branches: oa-practice and oa-solution. The initial practice CI verifies that each group contains both failures and passes. Normal local checks expect all cases to pass.
