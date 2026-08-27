from rest_framework import status
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.generics import CreateAPIView, RetrieveAPIView, ListAPIView, UpdateAPIView, DestroyAPIView, RetrieveUpdateAPIView, ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly

from rest_framework.response import Response

from apps.store.models import Order
from apps.store.permission import IsCustomerOrReadOnly, CanViewStatistics, ModelPermissions
from apps.store.serializers.order import OrderSerializer, OrderDetailSerializer
from drf_spectacular.utils import extend_schema
from drf_spectacular.types import OpenApiTypes



# @extend_schema(
#     summary="get count of orders",
#     responses={
#         status.HTTP_200_OK: OpenApiTypes.INT
#
#     }
# )
@extend_schema(
    exclude=True
)
@api_view(['GET'])
@permission_classes([CanViewStatistics])
def statistics(request):
    order_count = Order.objects.filter(user=request.user).count()
    return Response({'order_count': order_count}, status=status.HTTP_200_OK)



class OrderListAPIView(ListCreateAPIView):
    permission_classes = [IsCustomerOrReadOnly]
    def get_queryset(self):
        if self.request.method == 'GET' and self.request.user.is_authenticated:
            return Order.objects.filter(user=self.request.user)
        return Order.objects.all()


    def get_serializer_class(self):
        if self.request.method == 'GET':
            return OrderSerializer
        return OrderDetailSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)






# class OrderCreateAPIView(CreateAPIView):
#     queryset = Order.objects.all()
#     serializer_class = OrderDetailSerializer

class OrderDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Order.objects.all()
    permission_classes = [IsCustomerOrReadOnly]
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return OrderSerializer
        return OrderDetailSerializer
