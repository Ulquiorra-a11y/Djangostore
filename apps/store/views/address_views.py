from rest_framework import viewsets
from rest_framework.generics import CreateAPIView, RetrieveAPIView, ListAPIView, UpdateAPIView, DestroyAPIView, RetrieveUpdateAPIView, ListCreateAPIView, RetrieveUpdateDestroyAPIView
from apps.store.models import Address
from apps.store.serializers.adress import AddressSerializer
from drf_spectacular.utils import extend_schema, extend_schema_view


# class AddressListCreateAPIView(ListCreateAPIView):
#     queryset = Address.objects.all()
#     serializer_class = AddressSerializer
#
# class AddressRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
#     queryset = Address.objects.all()
#     serializer_class = AddressSerializer
@extend_schema_view(
    list=extend_schema(summary='list of addreses'),
    retrieve=extend_schema(summary='detail of address'),
    update=extend_schema(summary='update address'),
    destroy=extend_schema(summary='delete address'),
    create=extend_schema(summary='create address'),

)
class AddressViewSet(viewsets.ModelViewSet):
    queryset = Address.objects.all()
    serializer_class = AddressSerializer