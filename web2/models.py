from django.db import models
from django.contrib.auth.models import User

# Usuario y Administrador ya los tiene Django, no los tienes que crear.
# Usuario = User normal, Administrador = User con is_staff=True

class Categoria(models.Model):
    nombre = models.CharField(max_length=100) # Ej: Gastronomía, Tradiciones, etc.
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre

class LugarTuristico(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField() # Esta es la ficha descriptiva
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    # Multimedia
    imagen_principal = models.ImageField(upload_to='lugares/')
    video = models.FileField(upload_to='lugares/videos/', blank=True, null=True)
    audio = models.FileField(upload_to='lugares/audios/', blank=True, null=True)
    # Ubicación Google Maps - pegas el link de compartir de Google
    ubicacion_maps = models.URLField(max_length=500, help_text="Pega aquí el link de Google Maps")
    horario = models.CharField(max_length=100, blank=True)
    costo = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.nombre

class GaleriaLugar(models.Model):
    lugar = models.ForeignKey(LugarTuristico, on_delete=models.CASCADE, related_name='galeria')
    imagen = models.ImageField(upload_to='lugares/galeria/')

    def __str__(self):
        return f"Foto de {self.lugar.nombre}"

class Gastronomia(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    imagen = models.ImageField(upload_to='gastronomia/')
    video = models.FileField(upload_to='gastronomia/videos/', blank=True, null=True)
    audio = models.FileField(upload_to='gastronomia/audios/', blank=True, null=True)
    precio_aprox = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.nombre

class Artesano(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    imagen = models.ImageField(upload_to='artesanos/')
    video = models.FileField(upload_to='artesanos/videos/', blank=True, null=True)
    telefono = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.nombre

class Producto(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    imagen = models.ImageField(upload_to='productos/')
    precio = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    artesano = models.ForeignKey(Artesano, on_delete=models.SET_NULL, null=True, blank=True)
    local = models.ForeignKey('Local', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.nombre

class Local(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    imagen = models.ImageField(upload_to='locales/')
    ubicacion_maps = models.URLField(max_length=500, blank=True)

    def __str__(self):
        return self.nombre

class Tradicion(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    imagen = models.ImageField(upload_to='tradiciones/')
    video = models.FileField(upload_to='tradiciones/videos/', blank=True, null=True)
    audio = models.FileField(upload_to='tradiciones/audios/', blank=True, null=True)

    def __str__(self):
        return self.nombre

class EventoCultural(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    imagen = models.ImageField(upload_to='eventos/')
    fecha = models.DateField()
    ubicacion = models.CharField(max_length=200)

    def __str__(self):
        return self.nombre

class Contacto(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField()
    mensaje = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre

# GALERÍA DE FOTOGRAFÍAS DE LUGARES TURÍSTICOS

class GaleriaLugar(models.Model):

    lugar = models.ForeignKey(
        LugarTuristico,
        on_delete=models.CASCADE,
        related_name='galeria'
    )

    imagen = models.ImageField(
        upload_to='lugares/galeria/'
    )

    def __str__(self):
        return f"Foto de {self.lugar.nombre}"