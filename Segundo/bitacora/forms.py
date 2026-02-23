from django import forms
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from .models import Bitacora

class RegistroEstudianteForm(forms.ModelForm):
    password = forms.CharField(
        label='Contraseña',
        widget=forms.PasswordInput(attrs={
            'class': 'input input-bordered w-full',
            'placeholder': 'Ingresa una contraseña segura'
        })
    )
    confirm_password = forms.CharField(
        label='Confirmar Contraseña',
        widget=forms.PasswordInput(attrs={
            'class': 'input input-bordered w-full',
            'placeholder': 'Confirma tu contraseña'
        })
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password']
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'input input-bordered w-full',
                'placeholder': 'Nombre de usuario'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'input input-bordered w-full',
                'placeholder': 'tu@email.com'
            }),
        }
        labels = {
            'username': 'Nombre de Usuario',
            'email': 'Correo Electrónico'
        }

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("Este nombre de usuario ya está en uso.")
        return username

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Este correo electrónico ya está registrado.")
        return email

    def clean_password(self):
        password = self.cleaned_data.get('password')

        if password:
            try:
                # Valida la contraseña con los validadores de Django
                validate_password(password)
            except ValidationError as e:
                raise forms.ValidationError(e.messages)

        return password

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm = cleaned_data.get("confirm_password")

        if password and confirm:
            if password != confirm:
                self.add_error('confirm_password', "Las contraseñas no coinciden.")

        return cleaned_data


class LoginForm(forms.Form):
    username = forms.CharField(
        label='Nombre de Usuario',
        widget=forms.TextInput(attrs={
            'class': 'input input-bordered w-full',
            'placeholder': 'Tu nombre de usuario',
            'autofocus': True
        })
    )
    password = forms.CharField(
        label='Contraseña',
        widget=forms.PasswordInput(attrs={
            'class': 'input input-bordered w-full',
            'placeholder': 'Tu contraseña'
        })
    )

    def clean(self):
        cleaned_data = super().clean()
        username = cleaned_data.get('username')
        password = cleaned_data.get('password')

        if username and password:
            self.user = authenticate(username=username, password=password)
            if self.user is None:
                raise forms.ValidationError("Usuario o contraseña incorrectos.")

        return cleaned_data

    def get_user(self):
        return getattr(self, 'user', None)


class BitacoraForm(forms.ModelForm):
    class Meta:
        model = Bitacora
        fields = ['horas_practica', 'reflexion']
        widgets = {
            'horas_practica': forms.NumberInput(attrs={
                'class': 'input input-bordered w-full',
                'placeholder': 'Número de horas',
                'min': '0',
                'step': '0.5'
            }),
            'reflexion': forms.Textarea(attrs={
                'class': 'textarea textarea-bordered w-full h-32',
                'placeholder': 'Comparte tu reflexión sobre lo aprendido...'
            }),
        }
        labels = {
            'horas_practica': 'Horas de Práctica',
            'reflexion': 'Reflexión / Bitácora'
        }
