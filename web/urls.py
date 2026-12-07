from django.urls import path, include
from . import views
urlpatterns = [   path("", views.inicio, name="inicio"),
path("nosotros/", views.nosotros, name="nosotros"),
path("servicios/",views.servicios, name="servicos"),
path("contacto/", views.contacto, name="contacto"),
path("artesanias/", views.artesanias, name="artesanias"),
path("sitios/", views.sitios, name="sitios"),
path("registro/", views.registro, name="registro"),
path('accounts/', include('django.contrib.auth.urls')),
]