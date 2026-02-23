from django.contrib import admin
from .models import Bitacora

@admin.register(Bitacora)
class BitacoraAdmin(admin.ModelAdmin):
    list_display = ('estudiante', 'fecha', 'horas_practica')
    list_filter = ('fecha', 'estudiante')
    search_fields = ('reflexion',)