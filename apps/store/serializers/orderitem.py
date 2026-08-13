from rest_framework import serializers
from apps.store.models import OrderItem
from apps.store.serializers.product import ProductSerializer
from apps.store.serializers.order import OrderDetailSerializer

class OrderItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer()
    order = OrderDetailSerializer()

    class Meta:
        model = OrderItem
        fields = '__all__'
        read_only_fields = ('order','product')

class OrderItemDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = '__all__'

        def valid_quantity(self, quantity):
            if quantity > 1000:
                raise serializers.ValidationError('Quantity must be less than 1000.')
            return quantity
