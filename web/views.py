from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.http import HttpResponse
from django.contrib import messages
from django.shortcuts import redirect

def inicio(request):
    return render(request,"web/inicio.html")
def nosotros(request):
     return render(request,"web/nosotros.html")
def servicios(request):
     return render(request,"web/servicios.html")
def contacto(request):
     return render(request,"web/contacto.html")
def artesanias(request):
     return render(request,"web/artesanias.html")
def sitios(request):
     return render(request,"web/sitios.html")
import re
from django.shortcuts import render

def registro(request):
    contexto = {}
    
    if request.method == 'POST':
        nombre = request.POST.get('nombre','').strip()
        curp = request.POST.get('curp','').strip()
        edad = request.POST.get('edad','').strip()
        telefono = request.POST.get('telefono','').strip()
        localidad = request.POST.get('localidad','').strip()
        correo = request.POST.get('correo','').strip()

        if not all([nombre, curp, edad, telefono, localidad, correo]):
            contexto['error'] = "Todos los campos son obligatorios."
        elif not re.match(r'^[A-Za-zÁÉÍÓÚáéíóúÑñ\s]+$', nombre):
            contexto['error'] = "El nombre solo puede contener letras."
        elif not telefono.isdigit() or len(telefono) != 10:
            contexto['error'] = "El teléfono debe tener exactamente 10 números."
        elif len(curp) != 18:
            contexto['error'] = "La CURP debe tener 18 caracteres."
        else:
            print(f"Nuevo registro: {nombre}, CURP: {curp}, Tel: {telefono}")
            contexto['mensaje'] = f"¡Registro de {nombre} enviado con éxito!"
            return render(request, 'web/registro.html', contexto)

    return render(request, 'web/registro.html', contexto)