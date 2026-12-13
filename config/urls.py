from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.routers import DefaultRouter
from tienda.api import CategoriaViewSet, JuegoViewSet

router = DefaultRouter()
router.register('categorias', CategoriaViewSet)
router.register('juegos', JuegoViewSet, basename='juego')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('', include('tienda.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
