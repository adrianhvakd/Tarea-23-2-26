from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Conectamos la bitácora
    path('bitacora/', include('bitacora.urls')),
    # Ruta raíz opcional para ir directo al dashboard
    path('', include('bitacora.urls')), 
    # Recarga de Tailwind
    path("__reload__/", include("django_browser_reload.urls")),
]
