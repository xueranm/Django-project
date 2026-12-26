from rest_framework.test import APITestCase
from .models import Order


class OrderTests(APITestCase):
    """Exercise real URL routing and JSON handling. DRF supplies a client and isolated test DB."""
    url = "/api/orders/"

    def setUp(self):
        self.row = Order.objects.create(product="Apple", price="2.50", quantity=2)
        self.item = f"{self.url}{self.row.pk}/"

    def test_create(self):
        r = self.client.post(self.url, {"product":"Tea", "price":"1.00", "quantity":1}, format="json")
        self.assertEqual(r.status_code, 201)
        self.assertEqual(Order.objects.get(pk=r.data["id"]).status, "pending")

    def test_filter(self):
        Order.objects.create(product="Tea", price="1.00", quantity=1, status="completed")
        self.assertEqual([x["product"] for x in self.client.get(self.url+"?status=pending").data], ["Apple"])

    def test_missing(self):
        self.assertEqual(self.client.get(self.url+"999999/").status_code, 404)

    def test_partial(self):
        r = self.client.patch(self.item, {"quantity":5}, format="json")
        self.assertEqual(r.status_code, 200)
        self.row.refresh_from_db()
        self.assertEqual((self.row.quantity, self.row.product), (5, "Apple"))

    def test_zero(self):
        r = self.client.post(self.url, {"product":"Tea", "price":"1.00", "quantity":0}, format="json")
        self.assertEqual(r.status_code, 400)
        self.assertEqual(Order.objects.count(), 1)

    def test_delete(self):
        self.assertEqual(self.client.delete(self.item).status_code, 204)
        self.assertFalse(Order.objects.filter(pk=self.row.pk).exists())

    def test_read(self):
        self.assertEqual(self.client.get(self.item).data["price"], "2.50")
