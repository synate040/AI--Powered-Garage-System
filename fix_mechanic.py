import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'garage_system.settings')
django.setup()

from django.contrib.auth.models import User
from garage_app.models import Employee

# Check if mechanic user exists
try:
    mechanic_user = User.objects.get(username='mechanic1')
    print(f"Found mechanic user: {mechanic_user.username} ({mechanic_user.first_name} {mechanic_user.last_name})")
    
    # Check if employee record exists
    try:
        mechanic_employee = Employee.objects.get(user=mechanic_user)
        print(f"Found mechanic employee record: {mechanic_employee}")
        print(f"Current job title: {mechanic_employee.job_title}")
        
        # Fix job title if needed
        if mechanic_employee.job_title != 'mechanic':
            mechanic_employee.job_title = 'mechanic'
            mechanic_employee.save()
            print(f"Updated job title to 'mechanic'")
        
    except Employee.DoesNotExist:
        # Create employee record
        mechanic_employee = Employee.objects.create(
            user=mechanic_user,
            ec_number='EC-MECH-001',
            job_title='mechanic',
            phone_number='+263 77 555 6666',
            experience_years=8
        )
        print(f"Created new mechanic employee record: {mechanic_employee}")
        
except User.DoesNotExist:
    print("Mechanic user not found. Please create a user with username 'mechanic1' first.")

# Print all users and their roles
print("\nAll Users and Roles:")
for user in User.objects.all():
    try:
        employee = user.employee
        print(f"Username: {user.username}, Role: {employee.job_title}, Name: {user.first_name} {user.last_name}")
    except Exception as e:
        print(f"Username: {user.username}, Role: Admin/Superuser, Name: {user.first_name} {user.last_name}")
        print(f"  Error: {e}")
