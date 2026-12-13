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
    serializer_class = JuegoSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        qs = Juego.objects.filter(disponible=True)
        categoria = self.request.query_params.get('categoria', '').strip()
        buscar = self.request.query_params.get('buscar', '').strip()
        if categoria.isdigit():
            qs = qs.filter(categoria_id=int(categoria))
        if buscar:
            qs = qs.filter(nombre__icontains=buscar)
        return qs
