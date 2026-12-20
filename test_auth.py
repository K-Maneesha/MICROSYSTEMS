
import sqlite3

from app.services.auth import create_user, authenticate_user

# Create a temporary test admin account
try:
    create_user(
        username="admin_test",
        password="Admin@12345",
        role="Admin"
    )
    print("Test user created successfully!")

except sqlite3.IntegrityError:
    print("Test user already exists.")

# Test valid login
user = authenticate_user("admin_test", "Admin@12345")

if user:
    print("\n========== LOGIN SUCCESS ==========")
    print("Username:", user["username"])
    print("Role:", user["role"])
else:
    print("Login failed!")

# Test invalid password
invalid_user = authenticate_user("admin_test", "wrongpassword")

if invalid_user is None:
    print("\nInvalid password correctly rejected.")
