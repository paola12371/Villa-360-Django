from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('lugares/', views.lugares, name='lugares'),
    path('servicios/', views.servicios, name='servicios'),
    path('gastronomia/', views.gastronomia, name='gastronomia'),
    path('tradiciones/', views.tradiciones, name='tradiciones'),
    path('artesanos/', views.artesanos, name='artesanos'),
    path('productos/', views.productos, name='productos'),
    path('contacto/', views.contacto, name='contacto'),
    path('eliminar-mensaje/<int:id>/',views.eliminar_mensaje,name='eliminar_mensaje'),
    path('eliminar-todos/', views.eliminar_todos_mensajes, name='eliminar_todos_mensajes'),
    path('editar-mensaje/<int:id>/',views.editar_mensaje,name='editar_mensaje'),
    path('acceso-administrador/', views.acceso_administrador, name='acceso_administrador'),
    path('memorama/', views.memorama, name='memorama'),
    #path('eventos/', views.eventos, name='eventos'),
    #path('emprendimientos/', views.emprendimientos, name='emprendimientos'),
]