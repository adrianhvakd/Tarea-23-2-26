from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Proyecto

# --- Formulario de Registro (Sin JS) ---
class RegistroForm(UserCreationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            # Clase base
            clase = 'input input-bordered w-full'
            # Si hay errores en este campo específico
            if self.errors.get(field_name):
                clase += ' input-error'
            else:
                clase += ' focus:input-primary'
            field.widget.attrs.update({'class': clase})

# --- Formulario de Login (Sin JS) ---
class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            clase = 'input input-bordered w-full'
            if self.errors.get(field_name):
                clase += ' input-error'
            else:
                clase += ' focus:input-primary'
            field.widget.attrs.update({'class': clase})

# --- Tu ProyectoForm optimizado ---
class ProyectoForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            clase = 'input input-bordered w-full'
            if self.errors.get(field_name):
                clase += ' input-error'
            else:
                clase += ' focus:input-primary'
            field.widget.attrs.update({'class': clase})
            # El textarea necesita una clase especial
            if field_name == 'descripcion':
                field.widget.attrs.update({'class': clase.replace('input', 'textarea') + ' h-32'})

    class Meta:
        model = Proyecto
        fields = ['titulo', 'descripcion', 'ods_impactado']
        labels = {
            'titulo': 'Título del Proyecto',
            'descripcion': 'Descripción del impacto en Potosí',
            'ods_impactado': 'Objetivo de Desarrollo Sostenible (ODS)',
        }