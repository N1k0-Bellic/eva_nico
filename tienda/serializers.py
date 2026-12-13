from rest_framework import serializers
from .models import Categoria, Juego, Pedido


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nombre']


class JuegoSerializer(serializers.ModelSerializer):
    categoria = serializers.ReadOnlyField(source='categoria.nombre')
    agotado = serializers.SerializerMethodField()
    imagen_caja = serializers.ImageField(read_only=True)

    class Meta:
        model = Juego
        fields = [
            'id',
            'nombre',
            'categoria',
            'precio',
            'cantidad_jugadores',
            'edad_minima',
            'stock',
            'disponible',
            'agotado',
            'imagen_caja',
        ]
        read_only_fields = [
            'id',
            'nombre',
            'categoria',
            'cantidad_jugadores',
            'edad_minima',
            'agotado',
            'imagen_caja',
        ]

    def get_agotado(self, obj):
        return obj.stock == 0


class PedidoSerializer(serializers.ModelSerializer):
    usuario = serializers.ReadOnlyField(source='usuario.username')
    juego_nombre = serializers.ReadOnlyField(source='juego.nombre')
    total = serializers.SerializerMethodField()

    class Meta:
        model = Pedido
        fields = [
            'id',
            'codigo',
            'usuario',
            'juego',
            'juego_nombre',
            'cantidad',
            'total',
            'fecha_pedido',
        ]
        read_only_fields = [
            'id',
            'codigo',
            'usuario',
            'juego_nombre',
            'total',
            'fecha_pedido',
        ]

    def get_total(self, obj):
        return obj.juego.precio * obj.cantidad
