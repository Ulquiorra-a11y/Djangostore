from django.contrib import admin
from .models import (Category, Product, Address,
                     ProductDetail, Supplier,
                     Customer, Order, OrderItem)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ('name',)
    ordering = ('name',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'supplier', 'price', 'quantity', 'article', 'available']
    list_editable = ['price', 'quantity', 'available']
    list_filter = ('category', 'supplier', 'available')
    search_fields = ('name', 'article')
    ordering = ('category', 'quantity')


@admin.register(ProductDetail)
class ProductDetailAdmin(admin.ModelAdmin):
    list_display = tuple(field.name for field in ProductDetail._meta.fields)

@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ('name', 'contact_email', 'phone_number')
    search_fields = ('name', 'contact_email', 'phone_number')
    ordering = ('name',)


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'phone_number', 'date_joined', 'deleted')
    fieldsets = [
        ('Personal info', {
            'fields': ('first_name', 'last_name', 'email', 'phone_number', 'address'),
        })]
    search_fields = ('first_name', 'last_name', 'email', 'phone_number')
    ordering = ('-date_joined',)


@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = tuple(field.name for field in Address._meta.fields)
    search_fields = ('country', 'city', 'street', 'house')
    ordering = ('country', 'city', 'street')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'order_date', 'customer')
    search_fields = ('customer__first_name', 'customer__last_name', 'customer__email')
    ordering = ('-order_date',)


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = tuple(field.name for field in OrderItem._meta.fields)