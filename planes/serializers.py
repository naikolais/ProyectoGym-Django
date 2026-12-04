
from rest_framework import serializers
from .models import PlanEntrenamiento

class PlanEntrenamientoSerializer(serializers.ModelSerializer):
    class Meta:
        model = PlanEntrenamiento
        fields = '__all__'
=======
from decimal import Decimal
from rest_framework import serializers
from .models import PlanEntrenamiento


class PlanEntrenamientoSerializer(serializers.ModelSerializer):
    class Meta:
        model = PlanEntrenamiento
        fields = [
            'id',
            'nombre',
            'descripcion',
            'duracion_semanas',
            'precio',
            'nivel',
            'cupo_maximo',
            'fecha_creacion',
        ]
        read_only_fields = ['id', 'fecha_creacion']

    def validate_nombre(self, value):
        limpio = (value or '').strip()
        if len(limpio) < 4:
            raise serializers.ValidationError("El nombre del plan debe tener al menos 4 caracteres.")
        if len(limpio) > 80:
            raise serializers.ValidationError("El nombre del plan no puede superar los 80 caracteres.")

        qs = PlanEntrenamiento.objects.filter(nombre__iexact=limpio)
        if self.instance and self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError("Ya existe un plan con este nombre.")
        return limpio

    def validate_descripcion(self, value):
        limpio = (value or '').strip()
        if len(limpio) < 10:
            raise serializers.ValidationError("La descripción debe tener al menos 10 caracteres.")
        if len(limpio) > 400:
            raise serializers.ValidationError("La descripción no puede superar los 400 caracteres.")
        return limpio

    def validate_precio(self, value):
        if value is None or value < Decimal('1000.00') or value > Decimal('999999.99'):
            raise serializers.ValidationError("El precio debe estar entre $1.000 y $999.999 (máximo 6 dígitos).")
        return value

    def validate_duracion_semanas(self, value):
        if value is None or value < 1 or value > 104:
            raise serializers.ValidationError("La duración debe estar entre 1 y 104 semanas.")
        return value


    def validate_cupo_maximo(self, value):
        if value is None or value < 1 or value > 200:
            raise serializers.ValidationError("El cupo máximo debe estar entre 1 y 200 personas.")
        return value
>>>>>>> c333a23 (feat: sesiones personalizadas, validaciones CRUD y pruebas API JWT)
