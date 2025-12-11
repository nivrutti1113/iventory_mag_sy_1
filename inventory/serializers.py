from rest_framework import serializers
from .models import Product, Supplier, Purchase, Sale
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name')
        

class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


class ProductSerializer(serializers.ModelSerializer):
    is_low_stock = serializers.SerializerMethodField()
    supplier_name = serializers.CharField(source='supplier.name', read_only=True)
    
    class Meta:
        model = Product
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')
    
    def get_is_low_stock(self, obj):
        return obj.is_low_stock()


class PurchaseSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    supplier_name = serializers.CharField(source='supplier.name', read_only=True)
    total_cost = serializers.SerializerMethodField()
    
    class Meta:
        model = Purchase
        fields = '__all__'
        read_only_fields = ('created_at',)
        
    def get_total_cost(self, obj):
        return obj.total_cost()


class SaleSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    total_revenue = serializers.SerializerMethodField()
    profit = serializers.SerializerMethodField()
    
    class Meta:
        model = Sale
        fields = '__all__'
        read_only_fields = ('created_at',)
        
    def get_total_revenue(self, obj):
        return obj.total_revenue()
        
    def get_profit(self, obj):
        return obj.profit()
