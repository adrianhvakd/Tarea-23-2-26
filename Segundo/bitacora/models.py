from django.db import models
from django.contrib.auth.models import User

class Bitacora(models.Model):
    estudiante = models.ForeignKey(User, on_delete=models.CASCADE)
    fecha = models.DateField(auto_now_add=True)
    horas_practica = models.PositiveIntegerField(verbose_name="Horas de Práctica")
    reflexion = models.TextField(verbose_name="Bitácora (Reflexión de lo aprendido)")

    class Meta:
        verbose_name_plural = "Bitácoras"

    def __str__(self):
        return f"{self.estudiante.username} - {self.fecha}"