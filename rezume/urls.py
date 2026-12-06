"""
URL configuration for rezume_builder project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path
from .views import (
    HomeView,
    RezumeListView,
    RezumeCreateView,
    RezumeDetailView,
    RezumeDeleteView,
    RezumeUpdateView,
)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('rezumes/', RezumeListView.as_view(), name='rezume_list'),
    path('rezumecreate/', RezumeCreateView.as_view(), name='Create'),
    path('rezume/<int:pk>/', RezumeDetailView.as_view(), name='rezume_detail'),
    path('rezume/<int:pk>/update/', RezumeUpdateView.as_view(), name='rezume_update'),
    path('rezume/<int:pk>/delete/', RezumeDeleteView.as_view(), name='rezume_delete'),
]
