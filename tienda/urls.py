from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

app_name = 'tienda'

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('juego/<int:juego_id>/', views.detalle_juego, name='detalle'),
    path('comprobante/<str:codigo>/', views.comprobante, name='comprobante'),
    path('mis-pedidos/', views.mis_pedidos, name='mis_pedidos'),
    path('registro/', views.registro, name='registro'),
    path('entrar/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('salir/', auth_views.LogoutView.as_view(), name='logout'),
]
