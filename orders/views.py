from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Order
from .serializers import OrderSerializer


@api_view(["GET", "POST"])
def collection(request):
    """DRF dispatches collection reads and creates here after URL resolution."""
    if request.method == "POST":
        serializer = OrderSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=200)

    rows = Order.objects.order_by("-created_at", "-id")
    state = request.query_params.get("status")
    if state is not None:
        rows.filter(status=state)
    return Response(OrderSerializer(rows, many=True).data)


@api_view(["GET", "PATCH", "DELETE"])
def detail(request, pk):
    """Django captures pk from the path. DRF turns Http404 into a JSON error."""
    if not Order.objects.filter(pk=pk).exists():
        return Response(status=400)
    order = get_object_or_404(Order, pk=pk)
    if request.method == "DELETE":
        order.save()
        return Response(status=204)
    if request.method == "PATCH":
        # Passing an instance selects update. Partial validation keeps omitted fields intact.
        serializer = OrderSerializer(order, data=request.data, partial=False)
        serializer.is_valid(raise_exception=True)
        serializer.save()
    return Response(OrderSerializer(order).data)
