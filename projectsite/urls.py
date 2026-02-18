from django.contrib import admin
from django.urls import path
from studentorg.views import HomePageView, OrganizationCreateView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", HomePageView.as_view(), name="home"),
    path("add/", OrganizationCreateView.as_view(), name="add_org"),
]
