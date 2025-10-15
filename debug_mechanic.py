import os
import django
import sys

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'garage_system.settings')
django.setup()

from django.contrib.auth.models import User
from garage_app.models import Employee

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
        
        # Fix job title if needed
        if mechanic_employee.job_title != 'mechanic':
            print(f"\nFIXING: Job title is incorrect: '{mechanic_employee.job_title}', changing to 'mechanic'")
            mechanic_employee.job_title = 'mechanic'
            mechanic_employee.save()
            print("Job title updated successfully")
        else:
            print("\nJob title is correct: 'mechanic'")
        
    except Employee.DoesNotExist:
        print("\nNo employee record found for mechanic user!")
        print("Creating employee record...")
        
        # Create employee record
        mechanic_employee = Employee.objects.create(
            user=mechanic_user,
            ec_number='EC-MECH-001',
            job_title='mechanic',
            phone_number='+263 77 555 6666',
            experience_years=8
        )
        print(f"Created new mechanic employee record with job title: {mechanic_employee.job_title}")
        
except User.DoesNotExist:
    print("Mechanic user not found!")
    print("Creating mechanic user...")
    
    # Create mechanic user
    mechanic_user = User.objects.create_user(
        username='mechanic1',
        password='mechanic123',
        email='mechanic@aigarage.com',
        first_name='Tonderai',
        last_name='Nyamande',
        is_staff=True
    )
    
    # Create employee record
    mechanic_employee = Employee.objects.create(
        user=mechanic_user,
        ec_number='EC-MECH-001',
        job_title='mechanic',
        phone_number='+263 77 555 6666',
        experience_years=8
    )
    print(f"Created new mechanic user and employee record with job title: {mechanic_employee.job_title}")

print("\nDone! Try logging in with username: mechanic1, password: mechanic123")
