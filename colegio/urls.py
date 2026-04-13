from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('estudiantes/', include('colegio_app.urls')),
]
