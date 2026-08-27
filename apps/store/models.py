from django.conf import settings
from django.db import models
import uuid
from django.utils.translation import gettext_lazy as _



class UniqueID(models.Model):
    id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4, verbose_name='UUID id')

    class Meta:
        abstract = True

class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True



class Category(UniqueID):
    name = models.CharField(max_length=40, unique=True, verbose_name=_("Category name"))

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'store_category'
        ordering = ('name',)
        verbose_name_plural = 'Categories'


class Supplier(UniqueID):
    name = models.CharField(max_length=100, unique=True, verbose_name=_("Supplier name"))
    contact_email = models.EmailField(max_length=25, unique=True, verbose_name=_('Email Contact'))
    phone_number = models.CharField(max_length=20, unique=True, verbose_name=_('Phone number'))

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'store_supplier'


class Product(UniqueID):
    name = models.CharField(max_length=100, verbose_name=_("Product name"))
    category = models.ForeignKey(Category, related_name='products',
              verbose_name=_('Category'), on_delete=models.PROTECT)
    supplier = models.ForeignKey(Supplier, related_name='products',
              verbose_name=_('Supplier'), on_delete=models.PROTECT)
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_('Price'))
    quantity = models.PositiveSmallIntegerField(verbose_name=_('Quantity'))
    article = models.CharField(max_length=100, unique=True, verbose_name=_('Article'),
                               help_text='Unique string product id', db_index=True)
    available = models.BooleanField(default=True, verbose_name=_('Available?'))

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'store_product'
        ordering = ('category', 'quantity')



class ProductDetail(UniqueID):
    product = models.OneToOneField(Product, related_name='product_details',
                                   verbose_name=_('Product'), on_delete=models.CASCADE)
    description = models.TextField(blank=True, null=True, verbose_name=_('Product Description'))
    manufacturing_date = models.DateField(blank=True, null=True, verbose_name=_('Manufacturing Date'))
    expiration_date = models.DateField(blank=True, null=True, verbose_name=_('Expiration Date'))
    weight = models.DecimalField(max_digits=5, decimal_places=2, blank=True,
                                 null=True, verbose_name=_('Weight'), help_text='Weight in g. (grams)')

    class Meta:
        db_table = 'store_product_detail'


class Address(UniqueID):
    country = models.CharField(max_length=100, verbose_name=_('Country'))
    city = models.CharField(max_length=100, verbose_name=_('City'))
    street = models.CharField(max_length=255, verbose_name=_('Street'))
    house = models.CharField(max_length=6, verbose_name=_('House'))

    def __str__(self):
        return f"{self.street}, {self.house}"

    class Meta:
        db_table = 'store_address'
        verbose_name_plural = 'Addresses'



class Customer(UniqueID):
    first_name = models.CharField(max_length=50, verbose_name=_('First name'))
    last_name = models.CharField(max_length=50, verbose_name=_('Last name'))
    email = models.CharField(max_length=50, unique=True, verbose_name=_('EMail'))
    phone_number = models.CharField(max_length=15, verbose_name=_('Phone number'))
    address = models.OneToOneField(Address,unique=False, blank=True, related_name='customer',
                verbose_name=_('Address'), on_delete=models.SET_NULL, null=True)
    date_joined = models.DateTimeField(auto_now_add=True, verbose_name=_('Date joined'))
    deleted_at = models.DateTimeField(blank=True, null=True, verbose_name=_('Deleted at'))

    @property
    def deleted(self):
        return self.deleted_at is not None

    def __str__(self):
        return f"{self.first_name}, {self.last_name}"

    class Meta:
        db_table = 'store_customer'
        ordering = ('-date_joined',)
        get_latest_by = 'date_joined'


class Order(UniqueID):
    customer = models.ForeignKey(Customer, blank=True, related_name='orders',null=True,
                                 on_delete=models.PROTECT, verbose_name=_('Customer'))
    order_date = models.DateTimeField(auto_now_add=True, verbose_name=_('Order date'))
    user = models.ForeignKey(settings.AUTH_USER_MODEL,blank=True, null=True, on_delete=models.PROTECT, related_name='orders',)
    def __str__(self):
        return f"Order {self.id} by {self.customer}"

    class Meta:
        db_table = 'store_order'
        ordering = ('-order_date',)
        get_latest_by = 'order_date'
        permissions = [('can_view_statistics', 'Can view statistics'),]


class OrderItem(UniqueID):
    order = models.ForeignKey(Order, related_name='order_items',
                            on_delete=models.CASCADE, verbose_name=_('Order'))
    product = models.ForeignKey(Product, related_name='order_items',
                            on_delete=models.PROTECT, verbose_name=_('Product'))
    quantity = models.PositiveSmallIntegerField(verbose_name=_('Quantity'))
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_('Price'))

    def __str__(self):
        return f'{self.quantity} x {self.product} for {self.order}'\

    class Meta:
        db_table = 'store_order_item'

