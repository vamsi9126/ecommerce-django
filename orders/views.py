from rest_framework import generics, permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import Customer, Order
from .serializers import (CustomerSerializer, OrderSerializer, OrderCreateSerializer)
from accounts.permissions import IsAnalystOrAdmin

class CustomerListCreateView(generics.ListCreateAPIView):
    serializer_class = CustomerSerializer
    filter_backends  = [SearchFilter]
    search_fields    = ["name","email"]
    def get_permissions(self):
        if self.request.method == "POST": return [IsAnalystOrAdmin()]
        return [permissions.IsAuthenticated()]
    def get_queryset(self): return Customer.objects.all()

class OrderListView(generics.ListAPIView):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["status","customer"]
    def get_queryset(self):
        return Order.objects.select_related("customer").prefetch_related("items__product").all()

class OrderCreateView(APIView):
    permission_classes = [IsAnalystOrAdmin]
    def post(self, request):
        ser = OrderCreateSerializer(data=request.data)
        if ser.is_valid():
            order = ser.save()
            return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)

class OrderDetailView(generics.RetrieveAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = OrderSerializer
    def get_queryset(self):
        return Order.objects.select_related("customer").prefetch_related("items__product").all()

class OrderStatusUpdateView(APIView):
    permission_classes = [IsAnalystOrAdmin]
    VALID = ["pending","processing","shipped","delivered","cancelled","refunded"]
    def patch(self, request, pk):
        try: order = Order.objects.get(pk=pk)
        except Order.DoesNotExist:
            return Response({"detail":"Not found."}, status=404)
        new_status = request.data.get("status")
        if new_status not in self.VALID:
            return Response({"detail":"Invalid status."}, status=400)
        order.status = new_status
        order.save(update_fields=["status"])
        return Response(OrderSerializer(order).data)