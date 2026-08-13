from rest_framework import serializers
from apps.store.models import ProductDetail
from apps.store.serializers.product import ProductSerializer


class ProductDetailSerializer(serializers.ModelSerializer):
    product = ProductSerializer()

    class Meta:
        model = ProductDetail
        fields = '__all__'
        read_only_fields = ['product']

class ProductDetailCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductDetail
        fields = '__all__'
