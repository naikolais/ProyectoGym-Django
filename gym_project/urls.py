from django.contrib import admin
from django.urls import path, include
from planes import views
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
)

urlpatterns = [
    # Rutas Web del CRUD y Vistas Principales
    path('', views.inicio, name='inicio'),
    path('planes/', views.listar_planes, name='listar_planes'),
    path('planes/nuevo/', views.crear_plan, name='crear_plan'),
    path('planes/editar/<int:pk>/', views.editar_plan, name='editar_plan'),
    path('planes/eliminar/<int:pk>/', views.eliminar_plan, name='eliminar_plan'),
    
# Rutas de Autenticación Web
    path('login/', views.GymLoginView.as_view(template_name='planes/login.html'), name='login'),
    path('logout/', views.cerrar_sesion, name='logout'),
    
    # Panel de Administración de Django
    path('admin/', admin.site.urls),
    
    # Enrutador de la API REST (Genera el endpoint /api/planes/)
    path('api/', include('planes.urls')),

    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]