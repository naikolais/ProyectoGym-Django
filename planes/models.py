from decimal import Decimal
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.utils import timezone


class PlanEntrenamiento(models.Model):
    NIVEL_CHOICES = [
        ('Principiante', 'Principiante'),
        ('Intermedio', 'Intermedio'),
        ('Avanzado', 'Avanzado'),
    ]

    nombre = models.CharField(
        max_length=80,
        verbose_name="Nombre del Plan",
    )
    descripcion = models.TextField(
        max_length=400,
        verbose_name="Descripción",
    )
    duracion_semanas = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(52)],
        verbose_name="Duración (Semanas)",
    )
    precio = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        validators=[
            MinValueValidator(Decimal('1.00')),
            MaxValueValidator(Decimal('999999.99')),
        ],
        verbose_name="Precio ($)",
    )
    nivel = models.CharField(
        max_length=20,
        choices=NIVEL_CHOICES,
        default='Principiante',
        verbose_name="Nivel",
    )
    cupo_maximo = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(200)],
        verbose_name="Cupo Máximo",
    )
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre


class SesionUsuario(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='sesiones_registradas',
    )
    session_key = models.CharField(max_length=40, unique=True)
    token_jti = models.CharField(max_length=255, blank=True, null=True)
    creada_en = models.DateTimeField(auto_now_add=True)
    expira_en = models.DateTimeField()
    activa = models.BooleanField(default=True)

    def esta_vigente(self):
        return self.activa and timezone.now() < self.expira_en

    def revocar(self):
        self.activa = False
        self.save(update_fields=['activa'])

    def __str__(self):
        estado = 'Activa' if self.esta_vigente() else 'Revocada/Expirada'
        return f"{self.usuario} - {self.session_key} ({estado})"