import os
import django
import sys

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'inventory_backend.settings')
django.setup()

from django.test.utils import get_runner
from django.conf import settings

def run_tests():
    """Run Django tests"""
    TestRunner = get_runner(settings)
    test_runner = TestRunner()
    failures = test_runner.run_tests(["inventory"])
    sys.exit(bool(failures))

if __name__ == "__main__":
    run_tests()