# Order API · Django REST Framework

Practice · six intentional defects. Fix the implementation without editing the seven tests. [Compare the other framework](https://github.com/xueranm/SpringBoot-project/tree/practice)

## Local setup

Python 3.12, SQLite. The lab uses syncdb for the unmigrated orders app.

~~~sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py test orders
python manage.py test orders.tests.OrderTests.test_partial
python manage.py migrate --run-syncdb
python manage.py runserver
~~~

Trace orders/tests.py → config/urls.py → orders/urls.py → views.py → serializers.py → models.py.

## Contract

Local exercise only. No authentication. Use trailing slashes. GET /api/orders/ returns a newest-first JSON array, optionally filtered by ?status=pending or completed. POST returns 201 with an id. Product is required (1–100 characters), quantity a positive integer, price a nonnegative decimal string with two places. Status defaults to pending. Invalid data returns 400. GET and PATCH /api/orders/{id}/ return 200. PATCH preserves omitted fields. DELETE returns 204. Unknown ids return 404. Error bodies are framework-specific.

~~~sh
url=http://127.0.0.1:8000/api/orders/
curl -i -H 'Content-Type: application/json' -d '{"product":"Tea","quantity":2,"price":"1.50"}' "$url"
curl -i "$url?status=pending"
# Replace 1 with the returned id.
curl -i -X PATCH -H 'Content-Type: application/json' -d '{"quantity":3}' "${url}1/"
~~~
