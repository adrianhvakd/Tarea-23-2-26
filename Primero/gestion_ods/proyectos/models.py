from django.db import models
from django.contrib.auth.models import User

class Proyecto(models.Model):
    ODS_CHOICES = [
        ('Hambre Cero', 'Hambre Cero'),
        ('Educación de Calidad', 'Educación de Calidad'),
        ('Agua Limpia', 'Agua Limpia y Saneamiento'),
        ('Industria e Innovación', 'Industria, Innovación e Infraestructura'),
    ]

    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    ods_impactado = models.CharField(max_length=50, choices=ODS_CHOICES)
    estudiante = models.ForeignKey(User, on_delete=models.CASCADE, related_name='mis_proyectos')
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.titulo} - {self.estudiante.username}"