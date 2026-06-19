from db import dbconnect
from employee import Employee
from filereport import export_csv

class Employeecrudop:
    def add_emp(self, eid, name, dept, salary, attendance):
        self.conn = dbconnect()
        cur = self.conn.cursor()

        q = "insert into emp values (%s,%s,%s,%s,%s)"
        cur.execute(q,(eid,name,dept,salary,attendance))

        self.conn.commit()
        cur.close()
        self.conn.close()

        export_csv()
        print("Employee added successfully")

    def select_emp(self):
        self.conn = dbconnect()
        cur = self.conn.cursor()

        cur.execute("select * from emp")
        print("\nID, Name, Dept, Salary, Attendance")
        for row in cur.fetchall():
            print(row[0], row[1], row[2], row[3], row[4])

        cur.close()
        self.conn.close()

    def update_sal(self, eid, salary):
        self.conn = dbconnect()
        cur = self.conn.cursor()

        q = "update emp set salary=%s where eid=%s"
        cur.execute(q, (salary, eid))
        
        self.conn.commit()
        cur.close()
        self.conn.close()

        export_csv()
        print("Salary updated")

    def delete_emp(self, eid):
        self.conn = dbconnect()
        cur = self.conn.cursor()

        q = "delete from emp where eid=%s"
        cur.execute(q, (eid),)

        self.conn.commit()
        cur.close()
        self.conn.close()

        export_csv()
        print("Employee deleted")

    def unique_dept(self):
        self.conn = dbconnect()
        cur = self.conn.cursor()

        q = "select dept from emp"
        cur.execute(q)

        dept_set = set()
        for row in cur.fetchall():
            dept_set.add(row[0])

        print("\nDepartments:", dept_set)
        cur.close()
        self.conn.close()
    
    def top_3(self):
        self.conn = dbconnect()
        cur = self.conn.cursor()

        q = "select * from emp order by salary desc"
        cur.execute(q)
        data = cur.fetchall()
        print("\nTOP 3 EMPLOYEES")
        for row in data[:3]: 
            print(row)
        cur.close()
        self.conn.close()

    def generate_emp_report(self, eid):
        self.conn = dbconnect()
        cur = self.conn.cursor()
        q = "select * from emp where eid=%s"
        cur.execute(q, (eid,))
        row = cur.fetchone()
        if row:
            emp = Employee(row[0], row[1], row[2], row[3], row[4])
            emp.generate_report()
        else:
            print("Employee not found")

        cur.close()
        self.conn.close()

    