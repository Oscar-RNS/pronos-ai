# settings/production.example.py
# Copia este archivo al servidor, renómbralo a production.py y llena los datos reales.

from .base import *

DEBUG = False
ALLOWED_HOSTS = ['dominio.com']

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'tu_nombre_de_db',
        'USER': 'tu_usuario_db',
        'PASSWORD': 'tu_contraseña_aqui',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}