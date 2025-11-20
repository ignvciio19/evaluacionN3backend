from django.db import models
from django.utils import timezone
from datetime import timedelta

class Sala(models.Model):
    nombre = models.CharField(max_length=100)
    capacidad_maxima = models.PositiveIntegerField()
    disponibilidad = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre

class Reserva(models.Model):
    rut = models.CharField(max_length=12)
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE)
    fecha_hora_inicio = models.DateTimeField(default=timezone.now)
    fecha_hora_termino = models.DateTimeField()

    def save(self, *args, **kwargs):
        if not self.id and not self.fecha_hora_termino:
            self.fecha_hora_termino = self.fecha_hora_inicio + timedelta(hours=2)
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.sala.nombre} - {self.rut}'