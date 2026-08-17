from rest_framework import status
from rest_framework.generics import get_object_or_404
from rest_framework.response import Response
from rest_framework.generics import CreateAPIView, RetrieveAPIView, ListAPIView, UpdateAPIView, DestroyAPIView, RetrieveUpdateAPIView, ListCreateAPIView, RetrieveUpdateDestroyAPIView

from apps.store.models import Product
from apps.store.serializers.product import ProductSerializer, ProductCreateSerializer
from django_filters.rest_framework import filters, DjangoFilterBackend


class ProductListAPIView(ListCreateAPIView):
    queryset = Product.objects.all()
    # serializer_class = ProductSerializer
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return ProductSerializer
        return ProductCreateSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['category','price']



class ProductRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return ProductSerializer
        return ProductCreateSerializer
