from django.contrib import admin
from django.urls import path, include

handler403 = "accounts.views.forbidden"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("accounts.urls")),
]