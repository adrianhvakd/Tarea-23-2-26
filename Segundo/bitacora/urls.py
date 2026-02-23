from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('login/', views.login_view, name='login_alt'),
    path('logout/', views.logout_view, name='logout'),
    path('registro/', views.registro_estudiante, name='registro'),
    path('exito/', views.exito, name='exito'),
    path('dashboard/', views.dashboard, name='dashboard'),
]