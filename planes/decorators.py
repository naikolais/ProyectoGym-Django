from functools import wraps
from django.conf import settings
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.utils import timezone
from .models import SesionUsuario


def sesion_valida_requerida(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect(settings.LOGIN_URL)

        session_key = request.session.session_key
        if not session_key:
            request.session.save()
            session_key = request.session.session_key

        sesion = SesionUsuario.objects.filter(
            usuario=request.user,
            session_key=session_key,
            activa=True,
        ).first()

        if not sesion or timezone.now() >= sesion.expira_en:
            if sesion:
                sesion.revocar()
            logout(request)
            return redirect(settings.LOGIN_URL)

        return view_func(request, *args, **kwargs)

    return _wrapped_view