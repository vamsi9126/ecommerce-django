from django.urls import path
from .views import (CustomerListCreateView, OrderListView,
                    OrderCreateView, OrderDetailView, OrderStatusUpdateView)

urlpatterns = [
    path("customers/",          CustomerListCreateView.as_view(), name="customer-list"),
    path("",                    OrderListView.as_view(),          name="order-list"),
    path("create/",             OrderCreateView.as_view(),        name="order-create"),
    path("<int:pk>/",           OrderDetailView.as_view(),        name="order-detail"),
    path("<int:pk>/status/",    OrderStatusUpdateView.as_view(),  name="order-status"),
]