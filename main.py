from login import login_menu
from empcrud import Employeecrudop
try:
    empcrud=Employeecrudop()
    role = login_menu()
    if role =="admin":
        while True:
            print("\n----ADMIN MENU----")
            print("1.Add Employee")
            print("2.View Employees")
            print("3.Update Salary")
            print("4.Delete Employee")
            print("5.Unique Departments")
            print("6.Top 3 Employee")
            print("7.Generate Report")
            print("8.Exit")
            
            ch = input("Enter choice: ")
            if ch =="1":
                empcrud.add_emp(int(input("Enter Employee ID: ")),
                                input("Enter Name: "),
                                input("Enter Department: "),
                                float(input("Enter Salary: ")),
                                int(input("Enter Attendance: ")))

            elif ch =="2":
                empcrud.select_emp()

            elif ch =="3":
                empcrud.update_sal(int(input("Enter Employee ID: ")),
                                float(input("Enter New Salary: ")))

            elif ch =="4":
                empcrud.delete_emp(int(input("Enter Employee ID: ")))

            elif ch =="5":
                 empcrud.unique_dept()
 
            elif ch =="6":
                  empcrud.top_3()
        
            elif ch =="7":
                empcrud.generate_emp_report(int(input("Enter Employee ID: ")))

            elif ch == "8":
                print("Exiting Admin Menu...")
                break

            else:
                print("Invalid choice!")

    elif role == "user":
        while True:
            print("\n--- USER MENU ---")
            print("1. View Employees")
            print("2. Generate Report")
            print("3. Exit")

            ch = input("Enter choice: ")

            if ch == "1":
                empcrud.select_emp()

            elif ch == "2":
                empcrud.generate_emp_report(int(input("Enter Employee ID: ")))

            elif ch == "3":
                print("Exiting User Menu...")
                break

            else:
                print("Invalid choice")

    else:
        print("Exiting....")

except Exception as e:
        print(e)   

