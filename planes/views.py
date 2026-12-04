from datetime import timedelta
from django.conf import settings
from django.contrib.auth import logout
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .decorators import sesion_valida_requerida
from .forms import PlanEntrenamientoCrearForm, PlanEntrenamientoEditarForm


=======
>>>>>>> c333a23 (feat: sesiones personalizadas, validaciones CRUD y pruebas API JWT)
from .models import PlanEntrenamiento, SesionUsuario
from .serializers import PlanEntrenamientoSerializer


class PlanViewSet(viewsets.ModelViewSet):
    queryset = PlanEntrenamiento.objects.all()
    serializer_class = PlanEntrenamientoSerializer
    permission_classes = [IsAuthenticated]


class GymLoginView(LoginView):

    template_name = 'planes/login.html'
=======
    template_name = 'registration/login.html'
>>>>>>> c333a23 (feat: sesiones personalizadas, validaciones CRUD y pruebas API JWT)

    def form_valid(self, form):
        response = super().form_valid(form)
        if not self.request.session.session_key:
            self.request.session.save()

=======
        session_key = self.request.session.session_key
>>>>>>> c333a23 (feat: sesiones personalizadas, validaciones CRUD y pruebas API JWT)

        expira_en = timezone.now() + timedelta(seconds=settings.SESSION_COOKIE_AGE)
        SesionUsuario.objects.update_or_create(
            usuario=self.request.user,
            defaults={

                'session_key': self.request.session.session_key,
=======
                'session_key': session_key,
>>>>>>> c333a23 (feat: sesiones personalizadas, validaciones CRUD y pruebas API JWT)
                'expira_en': expira_en,
                'activa': True,
            },
        )
        return response


@sesion_valida_requerida
def cerrar_sesion(request):
    session_key = request.session.session_key
    if session_key:
        SesionUsuario.objects.filter(session_key=session_key).update(activa=False)
    logout(request)
    return redirect(settings.LOGIN_URL)

=======
from django.contrib.auth.views import LoginView, LogoutView
>>>>>>> b22839d (actualizado)
=======
>>>>>>> c333a23 (feat: sesiones personalizadas, validaciones CRUD y pruebas API JWT)


def inicio(request):
    return render(request, 'planes/inicio.html')


def listar_planes(request):
    planes = PlanEntrenamiento.objects.all()
    return render(request, 'planes/listar_planes.html', {'planes': planes})


@sesion_valida_requerida
def crear_plan(request):
    if request.method == 'POST':
        form = PlanEntrenamientoCrearForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_planes')
    else:
        form = PlanEntrenamientoCrearForm()
    return render(request, 'planes/crear_plan.html', {'form': form})


@sesion_valida_requerida
def editar_plan(request, pk):
    plan = get_object_or_404(PlanEntrenamiento, pk=pk)
    if request.method == 'POST':
        form = PlanEntrenamientoEditarForm(request.POST, instance=plan)
        if form.is_valid():
            form.save()
            return redirect('listar_planes')
    else:
        form = PlanEntrenamientoEditarForm(instance=plan)
    return render(request, 'planes/editar_plan.html', {'form': form, 'plan': plan})


@sesion_valida_requerida
def eliminar_plan(request, pk):
    plan = get_object_or_404(PlanEntrenamiento, pk=pk)
    if request.method == 'POST':
        plan.delete()
        return redirect('listar_planes')
    return render(request, 'planes/eliminar_plan.html', {'plan': plan})