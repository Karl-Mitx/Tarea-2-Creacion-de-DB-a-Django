from django.contrib import admin
from .models import Usuarios, Equipos, Torneos, Inscripciones, Miembros

admin.site.register(Usuarios)
admin.site.register(Equipos)
admin.site.register(Torneos)
admin.site.register(Inscripciones)
admin.site.register(Miembros)