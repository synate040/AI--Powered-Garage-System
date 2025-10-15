import os
import django
import sys

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'garage_system.settings')
django.setup()

from django.contrib.auth.models import User
from garage_app.models import Employee

def setup_user(username, password, first_name, last_name, email, job_title, ec_number, phone_number, experience_years):
    """Create or update a user with the given details"""
    print(f"\nSetting up {job_title}: {first_name} {last_name}")
    
    # Check if user exists
    try:
        user = User.objects.get(username=username)
        print(f"User {username} already exists, updating details...")
        
        # Update user details
        user.first_name = first_name
        user.last_name = last_name
        user.email = email
        user.is_staff = True
        user.set_password(password)  # Reset password
        user.save()
        
        print(f"Updated user: {user.username} ({user.get_full_name()})")
        
    except User.DoesNotExist:
        # Create new user
        print(f"Creating new user: {username}")
        user = User.objects.create_user(
            username=username,
            password=password,
            email=email,
            first_name=first_name,
            last_name=last_name,
            is_staff=True
        )
        print(f"Created user: {user.username} ({user.get_full_name()})")
    
    # Check if employee record exists
    try:
        employee = Employee.objects.get(user=user)
        print(f"Employee record exists, updating details...")
        
        # Update employee details
        employee.ec_number = ec_number
        employee.job_title = job_title
        employee.phone_number = phone_number
        employee.experience_years = experience_years
        employee.save()
        
        print(f"Updated employee record: {employee.job_title} (EC: {employee.ec_number})")
        
    except Employee.DoesNotExist:
        # Create new employee record
        print(f"Creating new employee record...")
        employee = Employee.objects.create(
            user=user,
            ec_number=ec_number,
            job_title=job_title,
            phone_number=phone_number,
            experience_years=experience_years
        )
        print(f"Created employee record: {employee.job_title} (EC: {employee.ec_number})")
    
    return user, employee

print("Starting user setup process...")

# Setup mechanic user
mechanic_user, mechanic_employee = setup_user(
    username='mechanic1',
    password='mechanic123',
    first_name='Tonderai',
    last_name='Nyamande',
    email='mechanic@aigarage.com',
    job_title='mechanic',
    ec_number='EC-MECH-001',
    phone_number='+263 77 555 6666',
    experience_years=8
)

# Setup supervisor user
supervisor_user, supervisor_employee = setup_user(
    username='supervisor1',
    password='supervisor123',
    first_name='Tatenda',
    last_name='Moyo',
    email='supervisor@aigarage.com',
    job_title='supervisor',
    ec_number='EC-SUP-001',
    phone_number='+263 77 123 4567',
    experience_years=10
)

# Setup driver user
driver_user, driver_employee = setup_user(
    username='driver1',
    password='driver123',
    first_name='Farai',
    last_name='Chikwanda',
    email='driver@aigarage.com',
    job_title='driver',
    ec_number='EC-DRV-001',
    phone_number='+263 77 987 6543',
    experience_years=5
)

# Setup admin user
admin_user, admin_employee = setup_user(
    username='admin1',
    password='admin123',
    first_name='Tendai',
    last_name='Makoni',
    email='admin@aigarage.com',
    job_title='admin',
    ec_number='EC-ADM-001',
    phone_number='+263 77 111 2222',
    experience_years=12
)

print("\nVerifying user setup...")
for username in ['mechanic1', 'supervisor1', 'driver1', 'admin1']:
    try:
        user = User.objects.get(username=username)
        try:
            employee = user.employee
            print(f"✅ {username}: {user.get_full_name()} - Role: {employee.job_title}")
        except:
            print(f"❌ {username}: {user.get_full_name()} - No employee record!")
    except User.DoesNotExist:
        print(f"❌ {username}: User does not exist!")

print("\nAll users have been set up successfully!")
print("\nLogin credentials:")
print("------------------")
print("Mechanic:   username=mechanic1,   password=mechanic123")
print("Supervisor: username=supervisor1, password=supervisor123")
print("Driver:     username=driver1,     password=driver123")
print("Admin:      username=admin1,      password=admin123")
