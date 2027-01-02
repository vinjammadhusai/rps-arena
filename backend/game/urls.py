from django.urls import path
from . import views

urlpatterns = [
    path('health/', views.health_check, name='health_check'),
    path('play/', views.play_game_api, name='play_game'),
]
