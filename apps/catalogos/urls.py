from django.urls import path, include

urlpatterns = [
    
    path('clientes/', include('apps.catalogos.cliente.urls')),
]