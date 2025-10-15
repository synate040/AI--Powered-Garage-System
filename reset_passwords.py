import os
import django
import sys

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'garage_system.settings')
django.setup()

from django.contrib.auth.models import User
from garage_app.models import Employee

def reset_user_password(username, password, role=None):
    """Reset a user's password or create the user if it doesn't exist"""
    try:
        # Try to get the user
        user = User.objects.get(username=username)
        print(f"Found user {username}, resetting password...")
        
        # Reset password
        user.set_password(password)
        user.save()
        
        # Check if user has employee record
        try:
            employee = user.employee
            print(f"User has employee record with role: {employee.job_title}")
        except:
            if role:
                print(f"Creating employee record with role: {role}")
                Employee.objects.create(
                    user=user,
                    ec_number=f"EC-{role.upper()[:3]}-001",
                    job_title=role,
                    phone_number="+263 77 000 0000",
                    experience_years=5
                )
            else:
                print("No employee record and no role provided")
        
        return True
    except User.DoesNotExist:
        if role:
            print(f"User {username} not found, creating new user with role {role}...")
            
            # Create user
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
            
            return True
        else:
            print(f"User {username} not found and no role provided")
            return False

# Reset passwords for all users
print("=== RESETTING USER PASSWORDS ===")

# Define users to reset
users = [
    ('mechanic1', 'mechanic123', 'mechanic'),
    ('supervisor1', 'supervisor123', 'supervisor'),
    ('driver1', 'driver123', 'driver'),
    ('admin1', 'admin123', 'admin')
]

for username, password, role in users:
    print(f"\nResetting {role} user: {username}")
    success = reset_user_password(username, password, role)
    if success:
        print(f"✓ Successfully reset password for {username}")
    else:
        print(f"✗ Failed to reset password for {username}")

print("\n=== PASSWORD RESET COMPLETE ===")
print("All user passwords have been reset to their default values.")
print("\nLogin credentials:")
print("------------------")
print("Mechanic:   username=mechanic1,   password=mechanic123")
print("Supervisor: username=supervisor1, password=supervisor123")
print("Driver:     username=driver1,     password=driver123")
print("Admin:      username=admin1,      password=admin123")
