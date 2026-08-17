from rest_framework.generics import CreateAPIView, RetrieveAPIView, ListAPIView, UpdateAPIView, DestroyAPIView, RetrieveUpdateAPIView, ListCreateAPIView, RetrieveUpdateDestroyAPIView
from apps.store.models import Customer
from apps.store.serializers.customer import CustomerSerializer,CustomerCreateSerializer
from django_filters.rest_framework import DjangoFilterBackend






class CustomerlistAPIView(ListCreateAPIView):
    queryset = Customer.objects.all()
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return CustomerSerializer
        return CustomerCreateSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['first_name','last_name']

# class CustomerCreateAPIView(CreateAPIView):
#     queryset = Customer.objects.all()
#     serializer_class = CustomerCreateSerializer

class CustomerDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Customer.objects.all()
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return CustomerSerializer
        return CustomerCreateSerializer