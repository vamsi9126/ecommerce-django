from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from . import services

class KPIView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        return Response(services.get_kpi())

class RevenueView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        period = request.query_params.get("period", "monthly")
        if period not in ("daily","weekly","monthly"):
            period = "monthly"
        return Response(services.get_revenue_over_time(period))

class TopProductsView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        limit = int(request.query_params.get("limit", 10))
        return Response(services.get_top_products(limit))

class RegionalView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        return Response(services.get_regional_sales())

class StatusBreakdownView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        return Response(services.get_status_breakdown())