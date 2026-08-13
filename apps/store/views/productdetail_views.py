from rest_framework.generics import CreateAPIView, RetrieveAPIView, ListAPIView, UpdateAPIView, DestroyAPIView, RetrieveUpdateAPIView, ListCreateAPIView, RetrieveUpdateDestroyAPIView
from apps.store.models import ProductDetail
from apps.store.serializers.productdetail import ProductDetailSerializer, ProductDetailCreateSerializer


class ProductDetailListAPIView(ListAPIView):
    queryset = ProductDetail.objects.all()
    serializer_class = ProductDetailSerializer


class ProductDetailCreateAPIView(CreateAPIView):
    queryset = ProductDetail.objects.all()
    serializer_class = ProductDetailCreateSerializer

class ProductDetailRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = ProductDetail.objects.all()
    serializer_class = ProductDetailCreateSerializer