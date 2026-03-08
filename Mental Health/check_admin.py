import sqlite3

conn = sqlite3.connect('mental_health_app/instance/mental_health.db')
cursor = conn.cursor()

cursor.execute("SELECT id, username, email, is_admin FROM users")
all_users = cursor.fetchall()

print("All users:")
for user in all_users:
    print(f"  ID: {user[0]}, Username: '{user[1]}', Email: '{user[2]}', is_admin: {user[3]}")

conn.close()
