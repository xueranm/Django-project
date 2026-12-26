from rest_framework import serializers
from .models import Order


class OrderSerializer(serializers.ModelSerializer):
    """Define the wire contract. DRF validates writes and renders model instances for reads."""
    quantity = serializers.IntegerField(min_value=0, max_value=2147483647)
    price = serializers.DecimalField(max_digits=10, decimal_places=2, min_value=0)

    class Meta:
        """Select public fields. ModelSerializer reads this metadata to infer types and defaults."""
        model = Order
        fields = ["id", "product", "quantity", "price", "status"]
        read_only_fields = ["id"]
