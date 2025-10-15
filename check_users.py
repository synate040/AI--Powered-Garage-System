import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'garage_system.settings')
django.setup()

from django.contrib.auth.models import User
from garage_app.models import Employee

print("Available Users:")
for user in User.objects.all():
    try:
        employee = user.employee
        print(f"Username: {user.username}, Role: {employee.job_title}, Name: {user.first_name} {user.last_name}")
    except:
        print(f"Username: {user.username}, Role: Admin/Superuser, Name: {user.first_name} {user.last_name}")
