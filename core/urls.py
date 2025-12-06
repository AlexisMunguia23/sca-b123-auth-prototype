from django.urls import path
from . import views

urlpatterns = [
    # Esta URL se mapea a la función 'home' en views.py
    path('', views.home, name='home'), 
]
