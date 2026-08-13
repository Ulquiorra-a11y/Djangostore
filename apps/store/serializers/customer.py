from rest_framework import serializers
from apps.store.models import Customer
from apps.store.serializers.adress import AddressSerializer
import re


class CustomerSerializer(serializers.ModelSerializer):
    address = AddressSerializer()
    class Meta:
        model = Customer
        fields = '__all__'
        read_only_fields = ['address']

class CustomerCreateSerializer(serializers.ModelSerializer):
    # address = AddressSerializer()
    class Meta:
        model = Customer
        fields = '__all__'
        read_only_fields = ['date_joined','deleted_at','deleted']

        def phone_validator(self,value):
          if not re.match('^\+\1\\d{10,15}$',value):
              raise serializers.ValidationError('Phone number must be from 10 to 15 digits')
          return value




