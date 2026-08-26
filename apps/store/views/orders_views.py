from rest_framework.generics import CreateAPIView, RetrieveAPIView, ListAPIView, UpdateAPIView, DestroyAPIView, RetrieveUpdateAPIView, ListCreateAPIView, RetrieveUpdateDestroyAPIView
from apps.store.models import Order
from apps.store.serializers.order import OrderSerializer, OrderDetailSerializer


class OrderListAPIView(ListAPIView):
    queryset = Order.objects.all()

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return OrderSerializer
        return OrderDetailSerializer

# class OrderCreateAPIView(CreateAPIView):
#     queryset = Order.objects.all()
#     serializer_class = OrderDetailSerializer

class OrderDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Order.objects.all()
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return OrderSerializer
        return OrderDetailSerializer
