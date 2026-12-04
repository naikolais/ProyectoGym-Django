"""
Django settings for gym_project project.
"""
from datetime import timedelta
from pathlib import Path
from django.db.backends.mysql.features import DatabaseFeatures

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# Quick-start development settings - unsuitable for production
SECRET_KEY = 'django-insecure-2h)@nnd)_^$xs&qrk5-=i3=*w3wi!tb101ypakgl5xl_x!9-d2'

DEBUG = True

ALLOWED_HOSTS = []


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    
    'planes',  # Tu aplicación de planes de entrenamiento
    'rest_framework',
    'rest_framework.authtoken',
=======
    'rest_framework',
    'rest_framework_simplejwt',
    'drf_spectacular',
    'planes',  # <--- aplicación registrada
>>>>>>> c333a23 (feat: sesiones personalizadas, validaciones CRUD y pruebas API JWT)
]

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticated',
    ),
    'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',
}

SPECTACULAR_SETTINGS = {
    'TITLE': 'API Sistema de Gestión de Gimnasio (EVA04)',
    'DESCRIPTION': 'Documentación OpenAPI 3.0 de planes de entrenamiento y autenticación JWT.',
    'VERSION': '1.0.0',
    'SERVE_INCLUDE_SCHEMA': False,
    'SWAGGER_UI_SETTINGS': {
        'persistAuthorization': True,
    },
    'SECURITY': [{'BearerAuth': []}],
    'COMPONENTS': {
        'securitySchemes': {
            'BearerAuth': {
                'type': 'http',
                'scheme': 'bearer',
                'bearerFormat': 'JWT',
            }
        }
    },
}

SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=15),   # Corta duración por seguridad
    'REFRESH_TOKEN_LIFETIME': timedelta(days=1),      # Permite renovar el access token
    'ROTATE_REFRESH_TOKENS': True,                  # Genera un nuevo refresh al renovar
    'BLACKLIST_AFTER_ROTATION': False,              # Evita migración token_blacklist en MariaDB 10.4
    'AUTH_HEADER_TYPES': ('Bearer',),               # Usa: Authorization: Bearer <token>
}

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'gym_project.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'gym_project.wsgi.application'


# Database - Conexión con XAMPP (MySQL / MariaDB)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',

        'NAME': 'gym_db',        
        'USER': 'root',         
        'PASSWORD': '',         
=======
        'NAME': 'gym_db',
        'USER': 'root',
        'PASSWORD': '',
>>>>>>> c333a23 (feat: sesiones personalizadas, validaciones CRUD y pruebas API JWT)
        'HOST': '127.0.0.1',
        'PORT': '3306',
    }
}


# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
LANGUAGE_CODE = 'es-es' # Cambiado a español para mejor formato web


TIME_ZONE = 'America/Santiago' # Zona horaria local recomendada
=======
LANGUAGE_CODE = 'es-cl'

TIME_ZONE = 'America/Santiago'
>>>>>>> c333a23 (feat: sesiones personalizadas, validaciones CRUD y pruebas API JWT)

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
STATIC_URL = 'static/'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


LOGIN_URL = '/login/'
LOGIN_REDIRECT_URL = '/planes/'
LOGOUT_REDIRECT_URL = '/'
=======
# Email
# https://docs.djangoproject.com/en/6.1/topics/email/#topic-email-configuration

MAILERS = {
    'default': {
        'BACKEND': 'django.core.mail.backends.console.EmailBackend',
    },
}

# Autenticación y Persistencia de Sesiones (EVA04)
LOGIN_URL = '/login/'
<<<<<<< HEAD
<<<<<<< HEAD
>>>>>>> b22839d (actualizado)
=======
LOGIN_REDIRECT_URL = '/planes/'
>>>>>>> a974a09 (V2 DE LA APP)
=======
LOGIN_REDIRECT_URL = '/planes/'

SESSION_COOKIE_AGE = 60 * 60 * 24 * 7  # 7 días en segundos
SESSION_EXPIRE_AT_BROWSER_CLOSE = False
SESSION_SAVE_EVERY_REQUEST = True

from django.db import connection
from django.db.backends.mysql.features import DatabaseFeatures

DatabaseFeatures.minimum_database_version = (10, 4)
DatabaseFeatures.can_return_rows_from_insert = False
DatabaseFeatures.can_return_columns_from_insert = False
DatabaseFeatures.can_return_rows_from_bulk_insert = False

for attr in (
    'can_return_rows_from_insert',
    'can_return_columns_from_insert',
    'can_return_rows_from_bulk_insert',
):
    connection.features.__dict__.pop(attr, None)
>>>>>>> c333a23 (feat: sesiones personalizadas, validaciones CRUD y pruebas API JWT)
