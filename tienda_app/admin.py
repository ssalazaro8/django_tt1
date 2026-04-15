from django.contrib import admin
from .models import Libro, Inventario, Orden

admin.site.register(Libro)
admin.site.register(Inventario)
admin.site.register(Orden)