from django.test import TestCase
from django.contrib.auth.models import User
from .models import Supplier, Product, Purchase, Sale, UserProfile


class SupplierModelTest(TestCase):
    def setUp(self):
        self.supplier = Supplier.objects.create(
            name='Test Supplier',
            email='test@example.com',
            phone='+1234567890'
        )

    def test_supplier_creation(self):
        self.assertEqual(self.supplier.name, 'Test Supplier')
        self.assertEqual(self.supplier.email, 'test@example.com')
        self.assertEqual(self.supplier.phone, '+1234567890')

    def test_supplier_str_representation(self):
        self.assertEqual(str(self.supplier), 'Test Supplier')


class ProductModelTest(TestCase):
    def setUp(self):
        self.supplier = Supplier.objects.create(
            name='Test Supplier',
            email='test@example.com',
            phone='+1234567890'
        )
        self.product = Product.objects.create(
            name='Test Product',
            sku='TEST-001',
            purchase_price=10.00,
            selling_price=15.00,
            stock=100,
            low_stock_threshold=10,
            supplier=self.supplier
        )

    def test_product_creation(self):
        self.assertEqual(self.product.name, 'Test Product')
        self.assertEqual(self.product.sku, 'TEST-001')
        self.assertEqual(float(self.product.purchase_price), 10.00)
        self.assertEqual(float(self.product.selling_price), 15.00)
        self.assertEqual(self.product.stock, 100)
        self.assertEqual(self.product.low_stock_threshold, 10)
        self.assertEqual(self.product.supplier, self.supplier)

    def test_product_str_representation(self):
        self.assertEqual(str(self.product), 'Test Product')

    def test_low_stock_detection(self):
        # Product with stock above threshold should not be low stock
        self.assertFalse(self.product.is_low_stock())
        
        # Product with stock below threshold should be low stock
        self.product.stock = 5
        self.product.save()
        self.assertTrue(self.product.is_low_stock())


class PurchaseModelTest(TestCase):
    def setUp(self):
        self.supplier = Supplier.objects.create(
            name='Test Supplier',
            email='test@example.com',
            phone='+1234567890'
        )
        self.product = Product.objects.create(
            name='Test Product',
            sku='TEST-001',
            purchase_price=10.00,
            selling_price=15.00,
            stock=100,
            low_stock_threshold=10
        )
        self.purchase = Purchase.objects.create(
            product=self.product,
            supplier=self.supplier,
            quantity=50,
            unit_cost=8.00
        )

    def test_purchase_creation(self):
        self.assertEqual(self.purchase.product, self.product)
        self.assertEqual(self.purchase.supplier, self.supplier)
        self.assertEqual(self.purchase.quantity, 50)
        self.assertEqual(float(self.purchase.unit_cost), 8.00)

    def test_purchase_save_increases_stock(self):
        initial_stock = self.product.stock
        new_purchase = Purchase.objects.create(
            product=self.product,
            supplier=self.supplier,
            quantity=25,
            unit_cost=8.00
        )
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, initial_stock + 25)

    def test_purchase_total_cost(self):
        self.assertEqual(self.purchase.total_cost(), 50 * 8.00)


class SaleModelTest(TestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name='Test Product',
            sku='TEST-001',
            purchase_price=10.00,
            selling_price=15.00,
            stock=100,
            low_stock_threshold=10
        )
        self.sale = Sale.objects.create(
            product=self.product,
            quantity=10,
            unit_price=15.00
        )

    def test_sale_creation(self):
        self.assertEqual(self.sale.product, self.product)
        self.assertEqual(self.sale.quantity, 10)
        self.assertEqual(float(self.sale.unit_price), 15.00)

    def test_sale_save_decreases_stock(self):
        initial_stock = self.product.stock
        new_sale = Sale.objects.create(
            product=self.product,
            quantity=5,
            unit_price=15.00
        )
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, initial_stock - 5)

    def test_sale_total_revenue(self):
        self.assertEqual(self.sale.total_revenue(), 10 * 15.00)

    def test_sale_profit(self):
        self.assertEqual(self.sale.profit(), 10 * (15.00 - 10.00))


class UserProfileModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.profile = UserProfile.objects.create(
            user=self.user,
            role='staff'
        )

    def test_user_profile_creation(self):
        self.assertEqual(self.profile.user, self.user)
        self.assertEqual(self.profile.role, 'staff')

    def test_user_profile_str_representation(self):
        self.assertEqual(str(self.profile), 'testuser - staff')

    def test_user_role_methods(self):
        # Test staff role
        self.assertTrue(self.profile.is_staff())
        self.assertFalse(self.profile.is_admin())
        
        # Change to admin role
        self.profile.role = 'admin'
        self.profile.save()
        self.assertTrue(self.profile.is_admin())
        self.assertFalse(self.profile.is_staff())
