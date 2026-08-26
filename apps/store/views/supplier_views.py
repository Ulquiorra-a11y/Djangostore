from rest_framework import status, viewsets
from rest_framework.generics import get_object_or_404
from rest_framework.permissions import IsAdminUser
from rest_framework.response import Response
from rest_framework.generics import CreateAPIView, RetrieveAPIView, ListAPIView, UpdateAPIView, DestroyAPIView, RetrieveUpdateAPIView, ListCreateAPIView, RetrieveUpdateDestroyAPIView

from apps.store.models import Supplier
from apps.store.serializers.supplier import SupplierSerializer


# class SupplierListCreateAPIView(ListCreateAPIView):
#     queryset = Supplier.objects.all()
#     serializer_class = SupplierSerializer
#
# class SupplierRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
#     queryset = Supplier.objects.all()
#     serializer_class = SupplierSerializer

class SupplierViewSet(viewsets.ModelViewSet):
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer
    permission_classes = [IsAdminUser]