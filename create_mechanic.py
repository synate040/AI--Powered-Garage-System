import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'garage_system.settings')
django.setup()

from django.contrib.auth.models import User
from garage_app.models import Employee

# Get the mechanic user
try:
    mechanic_user = User.objects.get(username='mechanic1')
    
    # Update user information
    mechanic_user.first_name = 'Tonderai'
    mechanic_user.last_name = 'Nyamande'
    mechanic_user.save()
    
    # Create employee record if it doesn't exist
    try:
        mechanic_employee = Employee.objects.get(user=mechanic_user)
        print(f"Mechanic employee record already exists: {mechanic_employee}")
    except Employee.DoesNotExist:
        mechanic_employee = Employee.objects.create(
            user=mechanic_user,
            ec_number='EC-MECH-001',
            job_title='mechanic',
            phone_number='+263 77 123 4567',
            experience_years=8
        )
        print(f"Created new mechanic employee record: {mechanic_employee}")
        
except User.DoesNotExist:
    print("Mechanic user not found. Please create a user with username 'mechanic1' first.")

# Print all users and their roles
print("\nAll Users:")
for user in User.objects.all():
    try:
        employee = user.employee
        print(f"Username: {user.username}, Role: {employee.job_title}, Name: {user.first_name} {user.last_name}")
    except:
        print(f"Username: {user.username}, Role: Admin/Superuser, Name: {user.first_name} {user.last_name}")
