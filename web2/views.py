from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import (
    LugarTuristico,
    Categoria,
    Gastronomia,
    Artesano,
    Producto,
    Local,
    Tradicion,
    EventoCultural,
    GaleriaLugar,
    Contacto
)


def inicio(request):
    lugares = LugarTuristico.objects.select_related(
        'categoria'
    ).all()[:3]

    return render(request, 'web/inicio.html', {
        'titulo': 'Villa 360 - Villa de Allende',
        'bienvenida': 'Explora los lugares turísticos de nuestra comunidad.',
        'lugares': lugares,
        'mensaje': 'Conoce nuestra comunidad',
        'mostrar_mensaje': True
    })


def lugares(request):
    q = request.GET.get('q', '')
    lista_lugares = LugarTuristico.objects.select_related('categoria').prefetch_related('galeria').all()
    
    if q:
        lista_lugares = lista_lugares.filter(nombre__icontains=q) | lista_lugares.filter(descripcion__icontains=q)

    return render(request, 'web/lugares.html', {
        'titulo': 'Lugares turísticos de Villa 360',
        'lugares': lista_lugares,
        'q':q
    })


def servicios(request):
    lista_servicios = [
        {'nombre': 'Vinateria y Licoreria del Centro', 'descripcion': 'Licores, vinos y bebidas para tus eventos.', 'categoria': 'Servicios'},
        {'nombre': 'Farmacia de Villa', 'descripcion': 'Medicamentos y productos de cuidado.', 'categoria': 'Salud'},
        {'nombre': 'Banco Local', 'descripcion': 'Cajero y ventanilla para retiros y pagos.', 'categoria': 'Servicios'},
        {'nombre': 'Panaderia La Esperanza', 'descripcion': 'Pan dulce, bolillo y pasteles recien hechos.', 'categoria': 'Comida'},
        {'nombre': 'Fonda Dona Mary', 'descripcion': 'Comida corrida y antojitos tipicos.', 'categoria': 'Comida'},
        {'nombre': 'Taller de Artesanias', 'descripcion': 'Piezas hechas a mano por artesanos de Villa.', 'categoria': 'Cultura'},
        {'nombre': 'Papeleria y Ciber Villa', 'descripcion': 'Copias, impresiones y servicio de internet.', 'categoria': 'Servicios'},
    ]
    return render(request, 'web/servicios.html', {
        'titulo': 'Servicios de Villa 360',
        'servicios': lista_servicios
    })
    return render(request, 'web/servicios.html', {
        'titulo': 'Servicios de Villa 360',
        'servicios': lista_servicios
    })


def gastronomia(request):
    platillos = Gastronomia.objects.all()

    return render(request, 'web/gastronomia.html', {
        'titulo': 'Gastronomía de Villa 360',
        'platillos': platillos
    })

def tradiciones(request):
    lista_tradiciones = Tradicion.objects.all()

    return render(request, 'web/tradiciones.html', {
        'titulo': 'Tradiciones y cultura de Villa 360',
        'tradiciones': lista_tradiciones
    })

def artesanos(request):
    lista_artesanos = Artesano.objects.all()

    return render(request, 'web/artesanos.html', {
        'titulo': 'Artesanos de Villa 360',
        'artesanos': lista_artesanos
    })

def productos(request):
    lista_productos = Producto.objects.select_related(
        'artesano', 'local'
    ).all()

    return render(request, 'web/productos.html', {
        'titulo': 'Productos artesanales de Villa 360',
        'productos': lista_productos
    })
def contacto(request):
    if request.method == 'POST':
        Contacto.objects.create(
            nombre=request.POST.get('nombre'),
            email=request.POST.get('email'),
            mensaje=request.POST.get('mensaje')
        )
        return render(request, 'web/contacto.html', {
            'enviado': True,
            'nombre_enviado': request.POST.get('nombre'),
            'mensajes': Contacto.objects.all().order_by('-fecha')
        })

    return render(request, 'web/contacto.html', {
        'mensajes': Contacto.objects.all().order_by('-fecha')
    })

def eliminar_todos_mensajes(request):
    if request.method == 'POST':
        Contacto.objects.all().delete()

    return redirect('contacto')

from django.contrib.auth import logout
from django.shortcuts import redirect
from django.views.decorators.http import require_GET

@require_GET
def acceso_administrador(request):
    logout(request)
    return redirect('/admin/login/')

from django.contrib.auth.decorators import login_required, user_passes_test
from django.views.decorators.http import require_POST

def contacto(request):
    if request.method == 'POST':
        Contacto.objects.create(
            nombre=request.POST.get('nombre'),
            email=request.POST.get('email'),
            mensaje=request.POST.get('mensaje')
        )

        return redirect('contacto')

    return render(request, 'web/contacto.html', {
        'mensajes': Contacto.objects.all().order_by('-fecha')
    })


# EDITAR UN MENSAJE
@login_required
@user_passes_test(lambda user: user.is_staff)
def editar_mensaje(request, id):
    mensaje = get_object_or_404(Contacto, id=id)

    if request.method == 'POST':
        mensaje.nombre = request.POST.get('nombre')
        mensaje.email = request.POST.get('email')
        mensaje.mensaje = request.POST.get('mensaje')
        mensaje.save()

        return redirect('contacto')

    return render(request, 'web/editar_mensaje.html', {
        'mensaje': mensaje
    })


# ELIMINAR UN MENSAJE
@login_required
@user_passes_test(lambda user: user.is_staff)
@require_POST
def eliminar_mensaje(request, id):
    mensaje = get_object_or_404(Contacto, id=id)
    mensaje.delete()

    return redirect('contacto')


# ELIMINAR TODOS LOS MENSAJES
@login_required
@user_passes_test(lambda user: user.is_staff)
@require_POST
def eliminar_mensaje(request, id):
    mensaje = get_object_or_404(Contacto, id=id)
    mensaje.delete()
    return redirect('contacto')

def memorama(request):
    lugares = LugarTuristico.objects.exclude(
        imagen_principal=''
    ).exclude(
        imagen_principal__isnull=True
    )[:6]

    return render(request, 'web/memorama.html', {
        'lugares': lugares,
    })