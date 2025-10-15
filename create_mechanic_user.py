import os
import django
import sys

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'garage_system.settings')
django.setup()

from django.contrib.auth.models import User
from garage_app.models import Employee

# Delete existing mechanic user if it exists
try:
    mechanic_user = User.objects.get(username='mechanic1')
    print(f"Found existing mechanic user: {mechanic_user.username}")
    print("Deleting user and associated employee record...")
    mechanic_user.delete()
    print("Existing mechanic user deleted")
except User.DoesNotExist:
    print("No existing mechanic user found")

# Create new mechanic user
print("\nCreating new mechanic user...")
mechanic_user = User.objects.create_user(
    username='mechanic1',
    password='mechanic123',
    email='mechanic@aigarage.com',
    first_name='Tonderai',
    last_name='Nyamande',
    is_staff=True
)

# Create employee record
print("Creating employee record...")
mechanic_employee = Employee.objects.create(
    user=mechanic_user,
    ec_number='EC-MECH-001',
    job_title='mechanic',
    phone_number='+263 77 555 6666',
    experience_years=8
)

print(f"\nMechanic user created successfully:")
print(f"Username: {mechanic_user.username}")
print(f"Password: mechanic123")
print(f"Name: {mechanic_user.first_name} {mechanic_user.last_name}")
print(f"Job title: {mechanic_employee.job_title}")
print(f"EC Number: {mechanic_employee.ec_number}")

print("\nDone! Try logging in with username: mechanic1, password: mechanic123")
