import os
import django
from django.contrib.auth.models import User

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'garage_system.settings')
django.setup()

from garage_app.models import Employee

# Define users to create
users_to_create = [
    {
        'username': 'admin1',
        'password': 'admin123',
        'first_name': 'Admin',
        'last_name': 'User',
        'email': 'admin@aigarage.com',
        'is_staff': True,
        'is_superuser': True,
        'employee': None  # No employee record for admin
    },
    {
        'username': 'supervisor1',
        'password': 'supervisor123',
        'first_name': 'Tendai',
        'last_name': 'Moyo',
        'email': 'supervisor@aigarage.com',
        'is_staff': True,
        'is_superuser': False,
        'employee': {
            'ec_number': 'EC-SUP-001',
            'job_title': 'supervisor',
            'phone_number': '+263 77 111 2222',
            'experience_years': 10
        }
    },
    {
        'username': 'driver1',
        'password': 'driver123',
        'first_name': 'Tatenda',
        'last_name': 'Mhaka',
        'email': 'driver@aigarage.com',
        'is_staff': True,
        'is_superuser': False,
        'employee': {
            'ec_number': 'EC-DRV-001',
            'job_title': 'driver',
            'phone_number': '+263 77 333 4444',
            'experience_years': 5
        }
    },
    {
        'username': 'mechanic1',
        'password': 'mechanic123',
        'first_name': 'Tonderai',
        'last_name': 'Nyamande',
        'email': 'mechanic@aigarage.com',
        'is_staff': True,
        'is_superuser': False,
        'employee': {
            'ec_number': 'EC-MECH-001',
            'job_title': 'mechanic',
            'phone_number': '+263 77 555 6666',
            'experience_years': 8
        }
    }
]

# Create or update users
for user_data in users_to_create:
    employee_data = user_data.pop('employee')
    
    # Create or update user
    try:
        user = User.objects.get(username=user_data['username'])
        print(f"User {user_data['username']} already exists, updating...")
        
        # Update user fields
        for key, value in user_data.items():
            if key != 'password':  # Don't update password directly
                setattr(user, key, value)
        user.save()
    except User.DoesNotExist:
        print(f"Creating new user: {user_data['username']}")
        password = user_data.pop('password')
        user = User.objects.create_user(**user_data)
        user.set_password(password)
        user.save()
    
    # Create or update employee record if needed
    if employee_data:
        try:
            employee = Employee.objects.get(user=user)
            print(f"Employee record for {user.username} already exists, updating...")
            
            # Update employee fields
            for key, value in employee_data.items():
                setattr(employee, key, value)
            employee.save()
        except Employee.DoesNotExist:
            print(f"Creating new employee record for {user.username}")
            Employee.objects.create(user=user, **employee_data)

# Print all users and their roles
print("\nAll Users:")
for user in User.objects.all():
    try:
        employee = user.employee
        print(f"Username: {user.username}, Role: {employee.job_title}, Name: {user.first_name} {user.last_name}")
    except:
        print(f"Username: {user.username}, Role: Admin/Superuser, Name: {user.first_name} {user.last_name}")
