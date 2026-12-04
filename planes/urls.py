

from django.urls import path, include
from rest_framework.routers import DefaultRouter
=======
from django.contrib import admin
from django.urls import path, include
>>>>>>> 179b2ac (routers)
from . import views

from rest_framework.authtoken.views import obtain_auth_token

router = DefaultRouter()
router.register(r'api/planes', views.PlanEntrenamientoViewSet)
=======
from django.contrib.auth.views import LoginView, LogoutView
>>>>>>> b22839d (actualizado)

urlpatterns = [

    # Rutas web del CRUD y públicas
=======
    # Rutas web principales
>>>>>>> 179b2ac (routers)
    path('', views.inicio, name='inicio'),
    path('planes/', views.listar_planes, name='listar_planes'),
    path('planes/nuevo/', views.crear_plan, name='crear_plan'),
    path('planes/editar/<int:pk>/', views.editar_plan, name='editar_plan'),
    path('planes/eliminar/<int:pk>/', views.eliminar_plan, name='eliminar_plan'),


    # Rutas de Autenticación Web (Login y Logout)
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Rutas de la API REST y generación de Token
    path('', include(router.urls)),
    path('api/token/', obtain_auth_token, name='api_token_auth'),
    path('generar-token/', views.vista_obtener_token, name='vista_obtener_token'),
=======
    path('login/', LoginView.as_view(template_name='planes/login.html'), name='login'),
    path('logout/', LogoutView.as_view(next_page='inicio'), name='logout'),
>>>>>>> b22839d (actualizado)
]
=======
    
    
    # Autenticación web
    path('login/', LoginView.as_view(template_name='planes/login.html'), name='login'),
    path('logout/', LogoutView.as_view(next_page='inicio'), name='logout'),
    
    # Panel de administración
    path('admin/', admin.site.urls),
    
    # API REST (Aquí está la clave: se incluye bajo el prefijo 'api/')
    path('api/', include('planes.urls')),
]

>>>>>>> 179b2ac (routers)
=======
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from .views import PlanViewSet

# Creamos el router para la API REST
router = DefaultRouter()
router.register(r'planes', PlanViewSet, basename='plan-api')

urlpatterns = [
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('', include(router.urls)),
]
>>>>>>> c333a23 (feat: sesiones personalizadas, validaciones CRUD y pruebas API JWT)
