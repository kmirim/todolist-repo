from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("apps.tasks.urls")),
    path("api/v3/api-docs", SpectacularAPIView.as_view(), name="schema"),
    path(
        "api/swagger-ui.html",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
]
