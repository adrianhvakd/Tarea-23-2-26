from django.contrib import admin
from .models import Proyecto

@admin.register(Proyecto)
class ProyectoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'estudiante', 'ods_impactado', 'fecha_creacion')
    list_filter = ('ods_impactado', 'estudiante')
    search_fields = ('titulo', 'descripcion')