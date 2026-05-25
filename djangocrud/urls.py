from django.contrib import admin
from django.urls import path
from tareas import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('inscripcion/', views.inscripcion, name='inscripcion'),
    path('tareas/', views.tareas, name="tareas"),
    path('logout/', views.signout, name="Cerrar"),
    path('signin/', views.signin, name="login"),
    path('tareas/crear_tareas/', views.crear_tareas, name='crear tareas'),
    path('tareas/<int:task_id>/', views.detalle_tarea, name='detalles_tareas'),
    path('tareas<int:task_id>/completar', views.completar, name='completar'),
    path('tareas<int:task_id>/eliminar', views.eliminar, name='eliminar'),
    path('tareas_completadas/', views.tareas_completadas, name = 'tareas_completadas'),
]
