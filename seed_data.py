import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'inventory_backend.settings')
django.setup()

from django.contrib.auth.models import User
from inventory.models import Supplier, Product, Purchase, Sale, UserProfile

def create_demo_data():
    # Clear existing data
    print("Clearing existing data...")
    Sale.objects.all().delete()
    Purchase.objects.all().delete()
    Product.objects.all().delete()
    Supplier.objects.all().delete()
    UserProfile.objects.all().delete()
    User.objects.filter(is_superuser=False).delete()
    
    # Create users
    print("Creating users...")
    admin_user, created = User.objects.get_or_create(
        username='admin',
        defaults={
            'password':'admin123',
            'email':'admin@example.com',
            'first_name':'Admin',
            'last_name':'User'
        }
    )
    if created:
        admin_user.set_password('admin123')
        admin_user.save()
    
    UserProfile.objects.get_or_create(
        user=admin_user,
        defaults={'role': 'admin'}
    )
    
    staff_user, created = User.objects.get_or_create(
        username='staff',
        defaults={
            'password':'staff123',
            'email':'staff@example.com',
            'first_name':'Staff',
            'last_name':'User'
        }
    )
    if created:
        staff_user.set_password('staff123')
        staff_user.save()
    
    UserProfile.objects.get_or_create(
        user=staff_user,
        defaults={'role': 'staff'}
    )
    
    # Create suppliers
    print("Creating suppliers...")
    supplier1 = Supplier.objects.create(
        name='Tech Supplies Co.',
        email='info@techsupplies.com',
        phone='+1234567890',
        gst_number='GST123456789',
        address='123 Tech Street, Silicon Valley, CA'
    )
    
    supplier2 = Supplier.objects.create(
        name='Office Essentials Ltd.',
        email='orders@officeessentials.com',
        phone='+1987654321',
        gst_number='GST987654321',
        address='456 Office Avenue, Business District, NY'
    )
    
    # Create products
    print("Creating products...")
    product1 = Product.objects.create(
        name='Wireless Mouse',
        description='Ergonomic wireless mouse with USB receiver',
        sku='MOU-001',
        barcode='123456789012',
        category='Electronics',
        purchase_price=15.50,
        selling_price=29.99,
        stock=50,
        low_stock_threshold=10,
        supplier=supplier1
    )
    
    product2 = Product.objects.create(
        name='Mechanical Keyboard',
        description='RGB backlit mechanical gaming keyboard',
        sku='KEY-001',
        barcode='234567890123',
        category='Electronics',
        purchase_price=45.00,
        selling_price=89.99,
        stock=25,
        low_stock_threshold=5,
        supplier=supplier1
    )
    
    product3 = Product.objects.create(
        name='Notebook Set',
        description='Pack of 5 ruled notebooks',
        sku='NBK-001',
        barcode='345678901234',
        category='Stationery',
        purchase_price=8.75,
        selling_price=15.50,
        stock=100,
        low_stock_threshold=20,
        supplier=supplier2
    )
    
    product4 = Product.objects.create(
        name='Ballpoint Pens',
        description='Pack of 10 blue ballpoint pens',
        sku='PEN-001',
        barcode='456789012345',
        category='Stationery',
        purchase_price=3.25,
        selling_price=6.99,
        stock=5,
        low_stock_threshold=10,
        supplier=supplier2
    )
    
    # Create purchases
    print("Creating purchases...")
    purchase1 = Purchase.objects.create(
        product=product1,
        supplier=supplier1,
        quantity=100,
        unit_cost=15.50,
        invoice_id='INV-PUR-001'
    )
    
    purchase2 = Purchase.objects.create(
        product=product2,
        supplier=supplier1,
        quantity=50,
        unit_cost=45.00,
        invoice_id='INV-PUR-002'
    )
    
    purchase3 = Purchase.objects.create(
        product=product3,
        supplier=supplier2,
        quantity=200,
        unit_cost=8.75,
        invoice_id='INV-PUR-003'
    )
    
    # Create sales
    print("Creating sales...")
    sale1 = Sale.objects.create(
        product=product1,
        quantity=50,
        unit_price=29.99,
        invoice_id='INV-SAL-001'
    )
    
    sale2 = Sale.objects.create(
        product=product2,
        quantity=25,
        unit_price=89.99,
        invoice_id='INV-SAL-002'
    )
    
    sale3 = Sale.objects.create(
        product=product3,
        quantity=100,
        unit_price=15.50,
        invoice_id='INV-SAL-003'
    )
    
    sale4 = Sale.objects.create(
        product=product4,
        quantity=15,
        unit_price=6.99,
        invoice_id='INV-SAL-004'
    )
    
    print("Demo data created successfully!")
    print("\nLogin credentials:")
    print("- Admin: username='admin', password='admin123'")
    print("- Staff: username='staff', password='staff123'")

if __name__ == '__main__':
    create_demo_data()