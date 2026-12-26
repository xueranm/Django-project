from django.db import models


class Order(models.Model):
    """One order line. Django maps fields to columns and supplies the id and objects manager."""
    product = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=12, default="pending",
                              choices=[("pending", "Pending"), ("completed", "Completed")])
    created_at = models.DateTimeField(auto_now_add=True)
