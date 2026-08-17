from rest_framework.generics import CreateAPIView, RetrieveAPIView, ListAPIView, UpdateAPIView, DestroyAPIView, RetrieveUpdateAPIView, ListCreateAPIView, RetrieveUpdateDestroyAPIView
from apps.store.models import OrderItem
from apps.store.serializers.orderitem import OrderItemSerializer, OrderItemDetailSerializer


class OrderItemListAPIView(ListAPIView):
    queryset = OrderItem.objects.all()
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return OrderItemSerializer
        return OrderItemDetailSerializer

# class OrderItemCreateAPIView(CreateAPIView):
#     queryset = OrderItem.objects.all()
#     serializer_class = OrderItemDetailSerializer

class OrderItemDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = OrderItem.objects.all()
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return OrderItemSerializer
        return OrderItemDetailSerializer