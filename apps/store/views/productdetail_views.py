from rest_framework.authentication import TokenAuthentication
from rest_framework.generics import CreateAPIView, RetrieveAPIView, ListAPIView, UpdateAPIView, DestroyAPIView, RetrieveUpdateAPIView, ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly

from apps.store.models import ProductDetail
from apps.store.serializers.productdetail import ProductDetailSerializer, ProductDetailCreateSerializer


class ProductDetailListAPIView(ListCreateAPIView):
    queryset = ProductDetail.objects.all()
    permission_classes = [IsAuthenticatedOrReadOnly]
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return ProductDetailSerializer
        return ProductDetailCreateSerializer


# class ProductDetailCreateAPIView(CreateAPIView):
#     queryset = ProductDetail.objects.all()
#     serializer_class = ProductDetailCreateSerializer

class ProductDetailRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = ProductDetail.objects.all()
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return ProductDetailSerializer
        return ProductDetailCreateSerializer