users = {
    "admin": {"password": "1234", "role": "admin"},
    "user": {"password": "1111", "role": "user"}
}

def reg_user():
    u = input("Enter new username: ")
    p = input("Enter new password: ")
    role = input("Enter role (admin/user): ")
   
    if u in users:
        print("User already exists!")
    else:
        users[u] = {"password": p, "role": role}
        print("Registration Successful!")

def login_page():
    u = input("Enter username: ")
    p = input("Enter password: ")
    if u in users:
        if users[u]["password"] == p:
            print("Login Successfull!")
            return users[u]["role"]
        else: 
            print("Wrong Password!")
    else:
        print("User not found!")
    return None

def login_menu():
    while True:
        print("\n LOGIN SYSTEM")
        print("1. LOGIN")
        print("2. REGISTER")
        print("3. EXIT")
        ch = input("Enter choice: ")
        if ch=="1":
            role = login_page()
            if role:
                print("Logged in as: ",role)
                return role
        elif ch=="2":
            reg_user()
        elif ch=="3":
            print("Exit")    

        else:
            print("Invalid choice!")