# house_management/config/urls.py
from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView
from rest_framework_simplejwt.views import TokenRefreshView
from apps.accounts.serializers import CustomTokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView

# Create a custom view with the custom serializer
class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer

urlpatterns = [
    path("admin/", admin.site.urls),
    
    # API schema and documentation
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/swagger/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    path("api/docs/redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),
    
    # Authentication
    path("api/auth/login/", CustomTokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/auth/token/", CustomTokenObtainPairView.as_view(), name="token_obtain_pair_legacy"),
    path("api/auth/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("api/auth/", include("apps.accounts.urls")),
    path("api/properties/", include("apps.properties.urls")),
    path("api/ownership/", include("apps.ownership.urls")),
    path("api/tenancy/", include("apps.tenancy.urls")),
    path("api/households/", include("apps.households.urls")),
    path("api/permissions/", include("apps.permissions.urls")),
    path("api/rents/", include("apps.rents.urls")),
    path("api/bills/", include("apps.bills.urls")),
    path("api/food/", include("apps.food.urls")),
    path("api/payments/", include("apps.payments.urls")),
    path("api/decisions/", include("apps.decisions.urls")),
    path("api/services/", include("apps.services.urls")),
    path("api/audit/", include("apps.audit.urls")),
    path("api/notifications/", include("apps.notifications.urls")),
]
