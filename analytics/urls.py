from django.urls import path
from .views import KPIView, RevenueView, TopProductsView, RegionalView, StatusBreakdownView

urlpatterns = [
    path("kpi/",              KPIView.as_view(),           name="kpi"),
    path("revenue/",          RevenueView.as_view(),        name="revenue"),
    path("top-products/",     TopProductsView.as_view(),    name="top-products"),
    path("regional/",         RegionalView.as_view(),       name="regional"),
    path("status-breakdown/", StatusBreakdownView.as_view(),name="status-breakdown"),
]