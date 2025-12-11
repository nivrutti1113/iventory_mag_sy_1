from django.shortcuts import render
from django.http import HttpResponse
from django.conf import settings
from django.db import models
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
import os
from rest_framework import viewsets, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .models import Product, Supplier, Purchase, Sale, UserProfile
from .serializers import ProductSerializer, SupplierSerializer, PurchaseSerializer, SaleSerializer, UserSerializer
from .decorators import admin_required, staff_required


class SupplierViewSet(viewsets.ModelViewSet):
    queryset = Supplier.objects.all().order_by('-created_at')
    serializer_class = SupplierSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        queryset = Supplier.objects.all().order_by('-created_at')
        # Add search functionality
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(name__icontains=search)
        return queryset


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().order_by('-created_at')
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        queryset = Product.objects.all().order_by('-created_at')
        # Add search functionality
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                models.Q(name__icontains=search) |
                models.Q(sku__icontains=search) |
                models.Q(barcode__icontains=search) |
                models.Q(category__icontains=search)
            )
        
        # Add category filter
        category = self.request.query_params.get('category', None)
        if category:
            queryset = queryset.filter(category=category)
            
        # Add low stock filter
        low_stock = self.request.query_params.get('low_stock', None)
        if low_stock:
            queryset = queryset.filter(stock__lte=models.F('low_stock_threshold'))
            
        return queryset


class PurchaseViewSet(viewsets.ModelViewSet):
    queryset = Purchase.objects.all().order_by('-created_at')
    serializer_class = PurchaseSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        queryset = Purchase.objects.all().order_by('-created_at')
        # Add search functionality
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                models.Q(product__name__icontains=search) |
                models.Q(supplier__name__icontains=search) |
                models.Q(invoice_id__icontains=search)
            )
        return queryset


class SaleViewSet(viewsets.ModelViewSet):
    queryset = Sale.objects.all().order_by('-created_at')
    serializer_class = SaleSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        queryset = Sale.objects.all().order_by('-created_at')
        # Add search functionality
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                models.Q(product__name__icontains=search) |
                models.Q(invoice_id__icontains=search)
            )
        return queryset


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard_data(request):
    total_products = Product.objects.count()
    total_suppliers = Supplier.objects.count()
    total_stock = sum(p.stock for p in Product.objects.all())
    total_stock_value = sum(p.stock * float(p.selling_price) for p in Product.objects.all())
    
    # Calculate sales data
    total_sales = sum(s.quantity * float(s.unit_price) for s in Sale.objects.all())
    total_purchases = sum(p.quantity * float(p.unit_cost) for p in Purchase.objects.all())
    
    # Calculate profit
    profit = total_sales - total_purchases
    
    # Get low stock products (using configurable threshold)
    low_stock_products = Product.objects.filter(stock__lte=models.F('low_stock_threshold'))
    low_stock_count = low_stock_products.count()
    
    # Recent transactions
    recent_sales = Sale.objects.all().order_by('-created_at')[:5]
    recent_purchases = Purchase.objects.all().order_by('-created_at')[:5]
    
    # Serialize recent transactions
    recent_sales_data = SaleSerializer(recent_sales, many=True).data
    recent_purchases_data = PurchaseSerializer(recent_purchases, many=True).data

    return Response({
        "total_products": total_products,
        "total_suppliers": total_suppliers,
        "total_stock": total_stock,
        "total_stock_value": total_stock_value,
        "total_sales": total_sales,
        "total_purchases": total_purchases,
        "profit": profit,
        "low_stock_count": low_stock_count,
        "recent_sales": recent_sales_data,
        "recent_purchases": recent_purchases_data
    })


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        
        # Add custom claims
        try:
            user_profile = user.userprofile
            role = user_profile.role
        except UserProfile.DoesNotExist:
            role = 'staff'  # Default role
            
        token['username'] = user.username
        token['role'] = role
        token['user_id'] = user.id
        
        return token


class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer


@api_view(['POST'])
@permission_classes([AllowAny])
def user_register(request):
    username = request.data.get('username')
    password = request.data.get('password')
    email = request.data.get('email', '')
    role = request.data.get('role', 'staff')
    
    if not username or not password:
        return Response({"error": "Username and password are required"}, status=status.HTTP_400_BAD_REQUEST)
    
    # Check if user already exists
    if User.objects.filter(username=username).exists():
        return Response({"error": "Username already exists"}, status=status.HTTP_400_BAD_REQUEST)
    
    # Validate password
    try:
        validate_password(password)
    except ValidationError as e:
        return Response({"error": e.messages}, status=status.HTTP_400_BAD_REQUEST)
    
    # Create user
    try:
        user = User.objects.create_user(username=username, password=password, email=email)
        
        # Create user profile
        UserProfile.objects.create(user=user, role=role)
        
        # Generate JWT tokens
        refresh = RefreshToken.for_user(user)
        
        return Response({
            "message": "User registered successfully",
            "refresh": str(refresh),
            "access": str(refresh.access_token),
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "role": role
            }
        }, status=status.HTTP_201_CREATED)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def user_login(request):
    username = request.data.get('username')
    password = request.data.get('password')
    
    if not username or not password:
        return Response({"error": "Username and password are required"}, status=status.HTTP_400_BAD_REQUEST)
    
    user = authenticate(username=username, password=password)
    if user:
        login(request, user)
        
        # Get user profile
        try:
            user_profile = user.userprofile
            role = user_profile.role
        except UserProfile.DoesNotExist:
            role = 'staff'  # Default role
        
        # Generate JWT tokens
        refresh = RefreshToken.for_user(user)
        
        return Response({
            "message": "Login successful",
            "refresh": str(refresh),
            "access": str(refresh.access_token),
            "user": {
                "id": user.id,
                "username": user.username,
                "role": role
            }
        })
    else:
        return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)


@api_view(['POST'])
def user_logout(request):
    logout(request)
    return Response({"message": "Logout successful"})


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_profile(request):
    try:
        user_profile = request.user.userprofile
        role = user_profile.role
    except UserProfile.DoesNotExist:
        role = 'staff'  # Default role
    
    return Response({
        "user": {
            "id": request.user.id,
            "username": request.user.username,
            "email": request.user.email,
            "role": role
        }
    })

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def low_stock_products(request):
    low_stock_items = Product.objects.filter(stock__lte=models.F('low_stock_threshold')).order_by('stock')
    serializer = ProductSerializer(low_stock_items, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def product_categories(request):
    categories = Product.objects.values_list('category', flat=True).distinct().order_by('category')
    # Filter out None/null values
    categories = [cat for cat in categories if cat]
    return Response(categories)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def supplier_products(request, supplier_id):
    try:
        products = Product.objects.filter(supplier_id=supplier_id).order_by('-created_at')
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)
    except Product.DoesNotExist:
        return Response({"error": "No products found for this supplier"}, status=status.HTTP_404_NOT_FOUND)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_purchase(request):
    data = request.data
    # Validate required fields
    required_fields = ['product_id', 'supplier_id', 'quantity', 'unit_cost']
    for field in required_fields:
        if field not in data:
            return Response({"error": f"Missing required field: {field}"}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        # Get related objects
        product = Product.objects.get(id=data['product_id'])
        supplier = Supplier.objects.get(id=data['supplier_id'])
        
        # Create purchase
        purchase = Purchase.objects.create(
            product=product,
            supplier=supplier,
            quantity=data['quantity'],
            unit_cost=data['unit_cost'],
            invoice_id=data.get('invoice_id', ''),
            date=data.get('date')
        )
        
        serializer = PurchaseSerializer(purchase)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    except Product.DoesNotExist:
        return Response({"error": "Product not found"}, status=status.HTTP_404_NOT_FOUND)
    except Supplier.DoesNotExist:
        return Response({"error": "Supplier not found"}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_sale(request):
    data = request.data
    # Validate required fields
    required_fields = ['product_id', 'quantity', 'unit_price']
    for field in required_fields:
        if field not in data:
            return Response({"error": f"Missing required field: {field}"}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        # Get product
        product = Product.objects.get(id=data['product_id'])
        
        # Check if enough stock is available
        if product.stock < data['quantity']:
            return Response({"error": f"Insufficient stock. Available: {product.stock}, Requested: {data['quantity']}"}, status=status.HTTP_400_BAD_REQUEST)
        
        # Create sale
        sale = Sale.objects.create(
            product=product,
            quantity=data['quantity'],
            unit_price=data['unit_price'],
            invoice_id=data.get('invoice_id', ''),
            date=data.get('date')
        )
        
        serializer = SaleSerializer(sale)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    except Product.DoesNotExist:
        return Response({"error": "Product not found"}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


# Frontend view to serve the React application
def frontend(request):
    """
    Serve the React frontend application
    """
    try:
        index_path = os.path.join(settings.BASE_DIR, 'templates', 'index.html')
        with open(index_path) as f:
            return HttpResponse(f.read())
    except FileNotFoundError:
        return HttpResponse("Frontend build not found. Please run 'npm run build' in the frontend directory.", status=500)