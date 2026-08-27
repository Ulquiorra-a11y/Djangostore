"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework import routers

from apps.store.views.category_views import CategoryViewSet #CategoryCreateListAPIView, CategoryRetrieveUpdateDestroyAPIView,
from apps.store.views.product_views import ProductListAPIView, ProductRetrieveUpdateDestroyAPIView #ProductCreateAPIView
from apps.store.views.supplier_views import SupplierViewSet #SupplierListCreateAPIView, SupplierRetrieveUpdateDestroyAPIView,

from apps.store.views.productdetail_views import ProductDetailListAPIView,ProductDetailRetrieveUpdateDestroyAPIView
from apps.store.views.address_views import AddressViewSet #AddressListCreateAPIView, AddressRetrieveUpdateDestroyAPIView
from apps.store.views.customer_views import CustomerlistAPIView,CustomerDetailAPIView
from apps.store.views.orders_views import OrderListAPIView, OrderDetailAPIView, statistics
from apps.store.views.orderitem_views import OrderItemDetailAPIView, OrderItemListAPIView

# from .views import library

router = routers.DefaultRouter()
router.register(r'categories', CategoryViewSet)
router.register(r'suppliers', SupplierViewSet)
router.register(r'address', AddressViewSet)

urlpatterns = [
    # path('category/', CategoryCreateListAPIView.as_view()),
    # path('category/<uuid:pk>/', CategoryRetrieveUpdateDestroyAPIView.as_view()),
    path('products/', ProductListAPIView.as_view()),
    # path('products/create/', ProductCreateAPIView.as_view()),
    path('products/<uuid:pk>/', ProductRetrieveUpdateDestroyAPIView.as_view()),
    # path('suppliers/', SupplierListCreateAPIView.as_view()),
    # path('suppliers/<uuid:pk>/', SupplierRetrieveUpdateDestroyAPIView.as_view()),
    # path('productdetail/', ProductDetailListAPIView.as_view()),
    # path('productdetail/<uuid:pk>', ProductDetailRetrieveUpdateDestroyAPIView.as_view()),
    # path('productdetail/create/', ProductDetailCreateAPIView.as_view()),
    # path('addresses/', AddressListCreateAPIView.as_view()),
    # path('addresses/<uuid:pk>/', AddressRetrieveUpdateDestroyAPIView.as_view()),
    path('customers', CustomerlistAPIView.as_view()),
    # path('customers/create/', CustomerCreateAPIView.as_view()),
    path('customers/<uuid:pk>/', CustomerDetailAPIView.as_view()),
    path('orders/', OrderListAPIView.as_view()),
    # path('orders/create/', OrderCreateAPIView.as_view()),
    path('orders/<uuid:pk>/', OrderDetailAPIView.as_view()),
    path('orders/statistics/', statistics),
    path('orderitems/', OrderItemListAPIView.as_view()),
    # path('orderitems/create/', OrderItemCreateAPIView.as_view()),
    path('orderitems/<uuid:pk>/', OrderItemDetailAPIView.as_view()),
    path('productitem/', ProductDetailListAPIView.as_view()),
    path('productitem/<uuid:pk>/', ProductDetailRetrieveUpdateDestroyAPIView.as_view()),
    path('', include(router.urls)),


]
