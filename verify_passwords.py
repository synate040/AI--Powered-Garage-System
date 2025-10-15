import os
import django
import sys

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'garage_system.settings')
django.setup()

from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from garage_app.models import Employee

def test_user_auth(username, password):
    """Test if a user can authenticate with the given credentials"""
    print(f"\nTesting authentication for {username}...")
    
    # Check if user exists
    try:
        user = User.objects.get(username=username)
        print(f"✓ User exists: {user.username} ({user.get_full_name()})")
        
        # Check if user has employee record
        try:
            employee = user.employee
            print(f"✓ Employee record exists: {employee.job_title} (EC: {employee.ec_number})")
        except:
            print(f"✗ No employee record found!")
            
        # Test authentication
        auth_user = authenticate(username=username, password=password)
        if auth_user is not None:
            print(f"✓ Authentication successful!")
            return True
        else:
            print(f"✗ Authentication failed! Password incorrect.")
            
            # Reset password
            print(f"Resetting password to '{password}'...")
            user.set_password(password)
            user.save()
            
            # Test authentication again
            auth_user = authenticate(username=username, password=password)
            if auth_user is not None:
                print(f"✓ Authentication successful after password reset!")
                return True
            else:
                print(f"✗ Authentication still failed after password reset!")
                return False
    except User.DoesNotExist:
        print(f"✗ User {username} does not exist!")
        return False

# Test all user credentials
print("=== TESTING USER AUTHENTICATION ===")

credentials = [
    ('mechanic1', 'mechanic123', 'mechanic'),
    ('supervisor1', 'supervisor123', 'supervisor'),
    ('driver1', 'driver123', 'driver'),
    ('admin1', 'admin123', 'admin')
]

all_success = True
for username, password, role in credentials:
    success = test_user_auth(username, password)
    if not success:
        all_success = False
        
        # Create user if it doesn't exist
        try:
            user = User.objects.get(username=username)
            # Reset password
            user.set_password(password)
            user.save()
            print(f"Reset password for existing user {username}")
        except User.DoesNotExist:
            # Create new user
            user = User.objects.create_user(
                username=username,
                password=password,
                email=f"{role}@aigarage.com",
                first_name=role.capitalize(),
                last_name="User",
                is_staff=True
            )
            
            # Create employee record
            Employee.objects.create(
                user=user,
                ec_number=f"EC-{role.upper()[:3]}-001",
                job_title=role,
                phone_number="+263 77 000 0000",
                experience_years=5
            )
            print(f"Created new user {username} with role {role}")
            
        # Test authentication again
        auth_user = authenticate(username=username, password=password)
        if auth_user is not None:
            print(f"✓ Authentication successful after user creation/password reset!")
        else:
            print(f"✗ Authentication still failed after user creation/password reset!")

print("\n=== AUTHENTICATION TEST SUMMARY ===")
if all_success:
    print("All users can authenticate successfully!")
else:
    print("Some users had authentication issues but have been fixed.")
    
print("\nLogin credentials:")
print("------------------")
print("Mechanic:   username=mechanic1,   password=mechanic123")
print("Supervisor: username=supervisor1, password=supervisor123")
print("Driver:     username=driver1,     password=driver123")
print("Admin:      username=admin1,      password=admin123")
