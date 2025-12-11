from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from .models import Supplier, Product, Purchase, Sale, UserProfile


class APITestCase(TestCase):
    def setUp(self):
        # Create test user
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.user_profile = UserProfile.objects.create(
            user=self.user,
            role='staff'
        )
        
        # Create admin user
        self.admin_user = User.objects.create_user(
            username='adminuser',
            password='adminpass123'
        )
        self.admin_profile = UserProfile.objects.create(
            user=self.admin_user,
            role='admin'
        )
        
        # Create test supplier
        self.supplier = Supplier.objects.create(
            name='Test Supplier',
            email='test@example.com',
            phone='+1234567890'
        )
        
        # Create test product
        self.product = Product.objects.create(
            name='Test Product',
            sku='TEST-001',
            purchase_price=10.00,
            selling_price=15.00,
            stock=100,
            low_stock_threshold=10,
            supplier=self.supplier
        )
        
        # Create API client
        self.client = APIClient()

    def test_user_registration(self):
        """Test user registration endpoint"""
        data = {
            'username': 'newuser',
            'password': 'newpass123',
            'email': 'newuser@example.com',
            'role': 'staff'
        }
        response = self.client.post('/api/register/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('access', response.data)
        self.assertIn('user', response.data)

    def test_user_login(self):
        """Test user login endpoint"""
        data = {
            'username': 'testuser',
            'password': 'testpass123'
        }
        response = self.client.post('/api/login/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
        self.assertIn('user', response.data)

    def test_get_products_unauthenticated(self):
        """Test getting products without authentication"""
        response = self.client.get('/api/products/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_get_products_authenticated(self):
        """Test getting products with authentication"""
        self.client.force_authenticate(user=self.user)
        response = self.client.get('/api/products/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_create_product(self):
        """Test creating a new product"""
        self.client.force_authenticate(user=self.user)
        data = {
            'name': 'New Product',
            'sku': 'NEW-001',
            'purchase_price': '20.00',
            'selling_price': '30.00',
            'stock': 50,
            'low_stock_threshold': 5,
            'supplier': self.supplier.id
        }
        response = self.client.post('/api/products/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Product.objects.count(), 2)
        self.assertEqual(response.data['name'], 'New Product')

    def test_get_suppliers(self):
        """Test getting suppliers"""
        self.client.force_authenticate(user=self.user)
        response = self.client.get('/api/suppliers/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_create_supplier(self):
        """Test creating a new supplier"""
        self.client.force_authenticate(user=self.user)
        data = {
            'name': 'New Supplier',
            'email': 'new@supplier.com',
            'phone': '+9876543210'
        }
        response = self.client.post('/api/suppliers/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Supplier.objects.count(), 2)

    def test_create_purchase(self):
        """Test creating a purchase order"""
        self.client.force_authenticate(user=self.user)
        initial_stock = self.product.stock
        data = {
            'product_id': self.product.id,
            'supplier_id': self.supplier.id,
            'quantity': 25,
            'unit_cost': '8.00'
        }
        response = self.client.post('/api/purchase/create/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        
        # Check if stock was updated
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, initial_stock + 25)

    def test_create_sale(self):
        """Test creating a sale order"""
        self.client.force_authenticate(user=self.user)
        initial_stock = self.product.stock
        data = {
            'product_id': self.product.id,
            'quantity': 10,
            'unit_price': '15.00'
        }
        response = self.client.post('/api/sale/create/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        
        # Check if stock was updated
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, initial_stock - 10)

    def test_dashboard_data(self):
        """Test dashboard data endpoint"""
        self.client.force_authenticate(user=self.user)
        response = self.client.get('/api/dashboard/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('total_products', response.data)
        self.assertIn('total_suppliers', response.data)
        self.assertIn('total_stock', response.data)

    def test_low_stock_products(self):
        """Test low stock products endpoint"""
        # Create a product with low stock
        low_stock_product = Product.objects.create(
            name='Low Stock Product',
            sku='LOW-001',
            purchase_price=5.00,
            selling_price=10.00,
            stock=3,
            low_stock_threshold=10,
            supplier=self.supplier
        )
        
        self.client.force_authenticate(user=self.user)
        response = self.client.get('/api/products/low-stock/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['name'], 'Low Stock Product')

    def test_product_categories(self):
        """Test product categories endpoint"""
        # Create products with categories
        Product.objects.create(
            name='Category A Product',
            sku='CAT-A-001',
            category='Electronics',
            purchase_price=10.00,
            selling_price=15.00,
            stock=50,
            supplier=self.supplier
        )
        
        Product.objects.create(
            name='Category B Product',
            sku='CAT-B-001',
            category='Stationery',
            purchase_price=5.00,
            selling_price=8.00,
            stock=100,
            supplier=self.supplier
        )
        
        self.client.force_authenticate(user=self.user)
        response = self.client.get('/api/products/categories/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('Electronics', response.data)
        self.assertIn('Stationery', response.data)