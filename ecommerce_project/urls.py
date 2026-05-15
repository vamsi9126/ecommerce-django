from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenRefreshView
from accounts.views import CustomTokenObtainPairView, LogoutView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/login/',   CustomTokenObtainPairView.as_view(), name='login'),
    path('api/auth/refresh/', TokenRefreshView.as_view(),          name='token_refresh'),
    path('api/auth/logout/',  LogoutView.as_view(),                name='logout'),
    path('api/accounts/',     include('accounts.urls')),
    path('api/products/',     include('products.urls')),
    path('api/orders/',       include('orders.urls')),
    path('api/analytics/',    include('analytics.urls')),
]
