users = []

def register():
    name = input("Name: ")
    email = input("Email: ")
    password = input("Password: ")
    role = input("Role (patient/doctor): ").lower()
    user_id = len(users) + 1
    users.append({"id": user_id, "name": name, "email": email, "password": password, "role": role})
    print(f"User Registered Successfully! ID={user_id}")

def login():
    email = input("Email: ")
    password = input("Password: ")
    for user in users:
        if user["email"] == email and user["password"] == password:
            print(f"Login Successful! Welcome {user['name']} ({user['role']})")
            return user
    print("Invalid credentials!")
    return None

def profile(user):
    print(f"---- Profile ----\nName: {user['name']}\nEmail: {user['email']}\nRole: {user['role']}")

# Test User Management Module
if __name__ == "__main__":
    while True:
        print("\n1. Register\n2. Login\n3. Exit")
        choice = input("Choose: ")
        if choice == "1":
            register()
        elif choice == "2":
            user = login()
            if user:
                profile(user)
        elif choice == "3":
            break
