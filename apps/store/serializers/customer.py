from rest_framework import serializers
from apps.store.models import Customer, Address
from apps.store.serializers.adress import AddressSerializer
import re
from django.db import transaction

class CustomerSerializer(serializers.ModelSerializer):
    address = AddressSerializer()
    class Meta:
        model = Customer
        fields = '__all__'
        read_only_fields = ['address']
    # def create(self, validated_data):
    #     address = validated_data.pop('address')
    #     customer = Customer.objects.create(**validated_data)
    #     if address:
    #         Address.objects.create(customer=customer, **address)
    #     return customer
    # def update(self, instance, validated_data):
    #     address = validated_data.pop('address')
    #     instance.first_name = address.get('first_name')
    #     instance.last_name = address.get('last_name')
    #     instance.email = address.get('email')
    #     instance.phone_number = address.get('phone_number')
    #     instance.save()
    #     if address is not None:
    #         Address.objects.update_or_create(customer=instance, **address)
    #     return instance



class CustomerCreateSerializer(serializers.ModelSerializer):
    address = AddressSerializer()
    class Meta:
        model = Customer
        fields = '__all__'
        read_only_fields = ['date_joined','deleted_at','deleted']

    def create(self, validated_data):
        address_data = validated_data.pop('address')

        with transaction.atomic():
            address = Address.objects.create(**address_data)
            customer = Customer.objects.create(address=address, **validated_data)
        return customer

    def update(self, instance, validated_data):
        address = validated_data.pop('address')
        instance.first_name = address.get('first_name')
        instance.last_name = address.get('last_name')
        instance.email = address.get('email')
        instance.phone_number = address.get('phone_number')
        instance.save()
        if address is not None:
            Address.objects.update_or_create(customer=instance, **address)
        return instance

    def phone_validator(self,value):
      if not re.match('^\+\1\\d{10,15}$',value):
          raise serializers.ValidationError('Phone number must be from 10 to 15 digits')
      return value




