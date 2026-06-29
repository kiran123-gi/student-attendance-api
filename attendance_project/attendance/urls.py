from django.urls import path
from . import views, api_views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('api/students/', api_views.get_students),
    path('api/attendance/', api_views.mark_attendance),
    path('dashboard/', views.dashboard_view, name='dashboard'), 
]