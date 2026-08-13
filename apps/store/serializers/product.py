from rest_framework import serializers
from apps.store.models import Product
from apps.store.serializers.category import CategorySerializer
from apps.store.serializers.supplier import SupplierSerializer


class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer()
    supplier = SupplierSerializer()

    class Meta:
        model = Product
        fields = '__all__'
        read_only_fields = ('category', 'supplier')

class ProductCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'
