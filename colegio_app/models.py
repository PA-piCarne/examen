from django.db import models


class Estudiante(models.Model):
    nombre = models.CharField(max_length=100)
    calificacion = models.FloatField()
    aprovado = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.nombre} ({self.calificacion})"
