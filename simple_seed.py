import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'inventory_backend.settings')
django.setup()

from django.contrib.auth.models import User
from inventory.models import Supplier, Product, Purchase, Sale, UserProfile

def create_demo_data():
    # Create users
    print("Creating users...")
    if not User.objects.filter(username='admin').exists():
        admin_user = User.objects.create_user(
            username='admin',
            password='admin123',
            email='admin@example.com',
            first_name='Admin',
            last_name='User'
        )
        UserProfile.objects.create(user=admin_user, role='admin')
        print("Admin user created")
    else:
        print("Admin user already exists")
    
    if not User.objects.filter(username='staff').exists():
        staff_user = User.objects.create_user(
            username='staff',
            password='staff123',
            email='staff@example.com',
            first_name='Staff',
            last_name='User'
        )
        UserProfile.objects.create(user=staff_user, role='staff')
        print("Staff user created")
    else:
        print("Staff user already exists")

    print("Demo data creation completed!")
    print("\nLogin credentials:")
    print("- Admin: username='admin', password='admin123'")
    print("- Staff: username='staff', password='staff123'")

if __name__ == '__main__':
    create_demo_data()