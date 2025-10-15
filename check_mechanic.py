import os
import django # type: ignore
import sys

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'garage_system.settings')
django.setup()

from django.contrib.auth.models import User # type: ignore
from garage_app.models import Employee
from django.contrib.auth import authenticate # type: ignore # type: ignore

# Check if mechanic user exists
try:
    mechanic_user = User.objects.get(username='mechanic1')
    print(f"Found mechanic user: {mechanic_user.username}")
    print(f"First name: {mechanic_user.first_name}")
    print(f"Last name: {mechanic_user.last_name}")
    print(f"Email: {mechanic_user.email}")
    print(f"Is staff: {mechanic_user.is_staff}")
    print(f"Is superuser: {mechanic_user.is_superuser}")
    print(f"Is active: {mechanic_user.is_active}")
    
    # Check if employee record exists
    try:
        mechanic_employee = Employee.objects.get(user=mechanic_user)
        print("\nEmployee record found:")
        print(f"EC Number: {mechanic_employee.ec_number}")
        print(f"Job title: {mechanic_employee.job_title}")
        print(f"Phone: {mechanic_employee.phone_number}")
        print(f"Experience: {mechanic_employee.experience_years} years")
        
    except Employee.DoesNotExist:
        print("\nNo employee record found for mechanic user!")
        
    # Test authentication
    print("\nTesting authentication with username 'mechanic1' and password 'mechanic123':")
    user = authenticate(username='mechanic1', password='mechanic123')
    if user is not None:
        print("Authentication successful!")
    else:
        print("Authentication failed!")
        
        # Try to reset password
        print("\nResetting password for mechanic1...")
        mechanic_user.set_password('mechanic123')
        mechanic_user.save()
        print("Password reset to 'mechanic123'")
        
        # Test authentication again
        print("\nTesting authentication again:")
        user = authenticate(username='mechanic1', password='mechanic123')
        if user is not None:
            print("Authentication successful after password reset!")
        else:
            print("Authentication still failed after password reset!")
        
except User.DoesNotExist:
    print("Mechanic user not found!")

print("\nAll Users:")
for user in User.objects.all():
    print(f"Username: {user.username}, Name: {user.get_full_name()}")
    try:
        employee = user.employee
        print(f"  Role: {employee.job_title}")
    except:
        print("  No employee record")
        
print("\nDone! Try logging in with username: mechanic1, password: mechanic123")
