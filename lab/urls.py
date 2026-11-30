from django.urls import path
from . import api_views, views

urlpatterns = [
    path('', views.dashboard_view, name='dashboard'),
    path('register/', views.register_view, name='register'),
    path('api/login/', api_views.api_login, name='api_login'),
    path('api/reservations/', api_views.api_reservations, name='api_reservations'),
    path('api/reservations/<int:pk>/update/', api_views.api_update_reservation, name='api_update_reservation'),
]