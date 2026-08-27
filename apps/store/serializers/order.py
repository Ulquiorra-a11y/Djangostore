from rest_framework import serializers
from apps.store.models import Order
from apps.store.serializers.customer import CustomerSerializer


class OrderSerializer(serializers.ModelSerializer):
    customer = CustomerSerializer()

    class Meta:
        model = Order
        fields = '__all__'
        read_only_fields = ('customer','user')

class OrderDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = '__all__'
        read_only_fields = ('order_date',)