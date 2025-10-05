from django.contrib import admin
from .models import Autor, Receta, Comentario

# Registra tus modelos aquí
admin.site.register(Autor)
admin.site.register(Receta)
admin.site.register(Comentario)


