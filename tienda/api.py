from rest_framework import mixins, permissions, viewsets
from .models import Categoria, Juego
from .serializers import CategoriaSerializer, JuegoSerializer


class CategoriaViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    permission_classes = [permissions.AllowAny]


class JuegoViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    viewsets.GenericViewSet,
):
    queryset = Juego.objects.filter(disponible=True)
    serializer_class = JuegoSerializer
    permission_classes = [permissions.AllowAny]
