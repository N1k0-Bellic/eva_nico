from django.db import transaction
from rest_framework import mixins, permissions, serializers, status, viewsets
from rest_framework.response import Response
from .models import Categoria, Juego, Pedido
from .serializers import CategoriaSerializer, JuegoSerializer, PedidoSerializer


class CategoriaViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    """Lista pública de categorías de juegos de mesa."""

    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    permission_classes = [permissions.AllowAny]


class JuegoViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    viewsets.GenericViewSet,
):
    """Catálogo público de juegos disponibles con filtros por categoría y búsqueda."""

    serializer_class = JuegoSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        # Solo se exponen juegos marcados como disponibles en el catálogo público
        qs = Juego.objects.filter(disponible=True)
        categoria = self.request.query_params.get('categoria', '').strip()
        buscar = self.request.query_params.get('buscar', '').strip()

        if categoria.isdigit():
            qs = qs.filter(categoria_id=int(categoria))
        if buscar:
            qs = qs.filter(nombre__icontains=buscar)

        return qs


class PedidoViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.CreateModelMixin,
    mixins.DestroyModelMixin,
    viewsets.GenericViewSet,
):
    """Gestión autenticada (JWT) de pedidos propios: listar, ver detalle, crear y cancelar."""

    serializer_class = PedidoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Filtra siempre por el usuario autenticado para aislar sus pedidos
        qs = Pedido.objects.filter(usuario=self.request.user)
        buscar = self.request.query_params.get('buscar', '').strip()

        if buscar:
            # Permite buscar por código de pedido o por nombre del juego
            qs = qs.filter(codigo__icontains=buscar) | qs.filter(juego__nombre__icontains=buscar)
            qs = qs.filter(usuario=self.request.user)

        return qs.order_by('-fecha_pedido')

    def perform_create(self, serializer):
        juego = serializer.validated_data['juego']
        cantidad = serializer.validated_data['cantidad']

        # Bloquea la fila del juego dentro de una transacción para evitar condiciones de carrera
        with transaction.atomic():
            juego_bloqueado = Juego.objects.select_for_update().get(pk=juego.pk)

            if not juego_bloqueado.disponible:
                raise serializers.ValidationError({'juego': 'El juego no está disponible.'})

            if cantidad < 1:
                raise serializers.ValidationError({'cantidad': 'La cantidad debe ser al menos 1.'})

            if juego_bloqueado.stock < cantidad:
                raise serializers.ValidationError({'cantidad': 'No hay stock suficiente para este pedido.'})

            juego_bloqueado.stock -= cantidad
            juego_bloqueado.save(update_fields=['stock'])

            serializer.save(usuario=self.request.user)

    def destroy(self, request, *args, **kwargs):
        # Al cancelar/eliminar un pedido propio, devuelve el stock al juego de forma atómica
        with transaction.atomic():
            pedido = self.get_object()
            juego_bloqueado = Juego.objects.select_for_update().get(pk=pedido.juego_id)
            juego_bloqueado.stock += pedido.cantidad
            juego_bloqueado.save(update_fields=['stock'])
            pedido.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)
