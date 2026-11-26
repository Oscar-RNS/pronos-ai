from django.urls import path
from . import views

urlpatterns = [
    # Ruta principal: Carga Melate Retro por defecto
    path('', views.dashboard, {'juego_id': 'melate-retro'}, name='home'),
    
    # Ruta para cambiar dinámicamente de juego
    path('juego/<str:juego_id>/', views.dashboard, name='dashboard'),
]