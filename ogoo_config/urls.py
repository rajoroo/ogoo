"""
URL configuration for ogoo_config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import include, path

from orange import views

urlpatterns = [
    path("orange/", admin.site.urls),
    path("accounts/", include("django.contrib.auth.urls")),
    path("login/", views.login),
    path("logout/", views.ogoo_logout, name="logout-view"),
    path("", views.home_page, name="home-view"),
    path("confs/", views.configuration_page, name="config-view"),
    path("sup_upload/", views.upload_supertrend_stocks, name="supertrend-upload"),
    path(
        "sup_instruments/",
        views.get_supertrend_instruments,
        name="supertrend-instrument",
    ),
    path("sup_data/", views.fetch_supertrend_data, name="supertrend-data"),
    path(
        "sup_all_data/",
        views.fetch_supertrend_data,
        {"fetch_type": "all"},
        name="supertrend-data-all",
    ),
    path("supertrend/", views.supertrend_page, name="supertrend-view"),
]
