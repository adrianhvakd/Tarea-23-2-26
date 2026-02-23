from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views # Importar vistas de auth
from proyectos import views 
from proyectos.forms import LoginForm # Importar tu formulario personalizado

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # "Pisamos" la ruta de login para usar nuestro formulario con estilos daisyUI
    path('accounts/login/', auth_views.LoginView.as_view(
        authentication_form=LoginForm
    ), name='login'),

    # El resto de las rutas de autenticación (logout, password change, etc.)
    path('accounts/', include('django.contrib.auth.urls')),
    
    path('registro/', views.registro, name='registro'),
    path('', include('proyectos.urls')), 
    path("__reload__/", include("django_browser_reload.urls")),
]