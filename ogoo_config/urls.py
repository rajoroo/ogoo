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
    path("upload/<str:model_name>/", views.upload_stocks, name="upload-view"),
    path(
        "instrument/<str:model_name>/", views.stock_instrument, name="instrument-view"
    ),
    path("fetch/<str:model_name>/", views.fetch_data, name="fetch-view"),
    path(
        "fetch_all/<str:model_name>/",
        views.fetch_data,
        {"fetch_type": "all"},
        name="fetch-all-view",
    ),
    path("supertrend/", views.supertrend_page, name="supertrend-view"),
    path("stochastic/", views.stochastic_page, name="stochastic-view"),
]
