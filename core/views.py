# core/views.py

from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    """Vista simple que muestra un mensaje de bienvenida."""
    return HttpResponse("<h1>¡La app CORE está funcionando en Docker!</h1>")