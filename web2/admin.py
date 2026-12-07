from django.contrib import admin
from .models import (
    Categoria, LugarTuristico, GaleriaLugar,
    Gastronomia, Artesano, Producto, Local,
    Tradicion, EventoCultural, Contacto
)

admin.site.register(Categoria)
admin.site.register(LugarTuristico)
admin.site.register(GaleriaLugar)
admin.site.register(Gastronomia)
admin.site.register(Artesano)
@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    exclude = ('precio',)
admin.site.register(Local)
admin.site.register(Tradicion)
admin.site.register(EventoCultural)
admin.site.register(Contacto)