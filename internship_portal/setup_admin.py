#!/usr/bin/env python
import os
import django
from django.core.management import execute_from_command_line

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'internship_portal.settings')
django.setup()

from accounts.models import User

# Delete old superusers
deleted_count, _ = User.objects.filter(is_superuser=True).delete()
print(f"Deleted {deleted_count} old superuser(s)!")

# Create new superuser
username = 'admin'
email = 'admin@internshipportal.com'
password = 'admin@123'

if not User.objects.filter(username=username).exists():
    user = User.objects.create_superuser(
        username=username,
        email=email,
        password=password,
        role='admin'  # This won't work since role is required, but it's okay for superuser
    )
    print(f"\n✅ New superuser created!")
    print(f"Username: {username}")
    print(f"Email: {email}")
    print(f"Password: {password}")
else:
    print(f"Superuser with username '{username}' already exists!")

# List all superusers
print("\n📋 All superusers:")
for user in User.objects.filter(is_superuser=True):
    print(f"  - {user.username} ({user.email})")
