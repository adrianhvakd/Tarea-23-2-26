from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='inicio'),
    path('registrar/', views.registrar_proyecto, name='registrar'),
    path('mis-proyectos/', views.mis_proyectos, name='mis_proyectos'),
]