from django.contrib import admin
from .models import actividad

class ActividadAdmin(admin.ModelAdmin):
    readonly_fields = ("creado", )

admin.site.register(actividad, ActividadAdmin)