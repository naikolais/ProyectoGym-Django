from decimal import Decimal
from django import forms
from .models import PlanEntrenamiento


class PlanEntrenamientoBaseForm(forms.ModelForm):
    class Meta:
        model = PlanEntrenamiento
        fields = [
            'nombre',
            'descripcion',
            'duracion_semanas',
            'precio',
            'nivel',
            'cupo_maximo',
        ]
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'maxlength': 80,
                'placeholder': 'Ej. Plan Fuerza y Tonificación (4 a 80 caracteres)',
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'maxlength': 400,
                'placeholder': 'Máximo 400 caracteres: objetivos, rutina o enfoque del plan',
            }),
            'duracion_semanas': forms.NumberInput(attrs={
                'class': 'form-control limite-digitos',
                'min': 1,
                'max': 104,
                'data-max-digitos': '3',
                'placeholder': '1 a 104 semanas (máx. 3 dígitos)',
            }),
            'precio': forms.NumberInput(attrs={
                'class': 'form-control limite-digitos',
                'min': '1000',
                'max': '999999',
                'step': '1',
                'data-max-digitos': '6',
                'placeholder': 'Ej. 29990 (máx. 6 dígitos)',
            }),
            'nivel': forms.Select(attrs={'class': 'form-select'}),
            'cupo_maximo': forms.NumberInput(attrs={
                'class': 'form-control limite-digitos',
                'min': 1,
                'max': 200,
                'data-max-digitos': '3',
                'placeholder': '1 a 200 cupos (máx. 3 dígitos)',
            }),
        }

    def clean_nombre(self):
        nombre = (self.cleaned_data.get('nombre') or '').strip()
        if len(nombre) < 4:
            raise forms.ValidationError("El nombre debe tener al menos 4 caracteres.")
        if len(nombre) > 80:
            raise forms.ValidationError("El nombre no puede superar los 80 caracteres.")
        return nombre

    def clean_descripcion(self):
        descripcion = (self.cleaned_data.get('descripcion') or '').strip()
        if len(descripcion) < 10:
            raise forms.ValidationError("La descripción debe tener al menos 10 caracteres.")
        if len(descripcion) > 400:
            raise forms.ValidationError("La descripción no puede superar los 400 caracteres.")
        return descripcion

    def clean_duracion_semanas(self):
        duracion = self.cleaned_data.get('duracion_semanas')
        if duracion is None or duracion < 1 or duracion > 104:
            raise forms.ValidationError("La duración debe estar entre 1 y 104 semanas (máximo 3 dígitos).")
        return duracion

    def clean_precio(self):
        precio = self.cleaned_data.get('precio')
        if precio is None or precio < Decimal('1000.00') or precio > Decimal('999999.99'):
            raise forms.ValidationError("El precio debe ser un monto realista entre $1.000 y $999.999 (máximo 6 dígitos).")
        return precio

    def clean_cupo_maximo(self):
        cupo = self.cleaned_data.get('cupo_maximo')
        if cupo is None or cupo < 1 or cupo > 200:
            raise forms.ValidationError("El cupo máximo debe estar entre 1 y 200 personas (máximo 3 dígitos).")
        return cupo


class PlanEntrenamientoCrearForm(PlanEntrenamientoBaseForm):
    def clean_nombre(self):
        nombre = super().clean_nombre()
        if PlanEntrenamiento.objects.filter(nombre__iexact=nombre).exists():
            raise forms.ValidationError("Ya existe un plan con este nombre.")
        return nombre


class PlanEntrenamientoEditarForm(PlanEntrenamientoBaseForm):
    def clean_nombre(self):
        nombre = super().clean_nombre()
        qs = PlanEntrenamiento.objects.filter(nombre__iexact=nombre)
        if self.instance and self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError("Ya existe otro plan con este nombre.")
        return nombre