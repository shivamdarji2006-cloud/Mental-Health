import requests

BASE_URL = "http://127.0.0.1:5000"

# Create session
session = requests.Session()

# Login as admin - no CSRF token needed for testing
login_data = {
    'username': 'shivamdarji2006@gmail.com',
    'password': 'admin123'
}

login_response = session.post(f"{BASE_URL}/auth/login", data=login_data, allow_redirects=True)
print(f"Login response status: {login_response.status_code}")
print(f"Login final URL: {login_response.url}")

# Now try to access admin dashboard
admin_response = session.get(f"{BASE_URL}/admin")
print(f"Admin dashboard status: {admin_response.status_code}")

if admin_response.status_code == 200:
    print("\n✓ SUCCESS! Admin dashboard loads correctly!")
    # Check for key content
    if "Admin Dashboard" in admin_response.text:
        print("✓ Found 'Admin Dashboard' heading")
    if "Total Users" in admin_response.text:
        print("✓ Found user statistics")
    if "Total Assessments" in admin_response.text:
        print("✓ Found assessment statistics")
else:
    print(f"\n✗ ERROR: Admin dashboard returned {admin_response.status_code}")
    print("Content:", admin_response.text[:1000])
