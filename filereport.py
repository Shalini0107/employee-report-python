import os
from dotenv import load_dotenv
from pymysql import connect
import csv
from employee import Employee

load_dotenv()

def export_csv():
    try:
        con = connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            db=os.getenv("DB_NAME")
        )
        # rest of your code continues as-is...
        q = "select * from emp"
        cur = con.cursor()
        cur.execute(q)
        data = cur.fetchall()
        con.close()

        f = open("Employeereport.csv", "w", newline="")
        m = csv.writer(f)

        m.writerow(["ID","Name","Dept","Basic Salary","HRA","DA","Bonus","PF","Net Salary","Attendance","Rating"])

        for i in data:
            emp = Employee(i[0],i[1],i[2],i[3],i[4])

            hra,da,bonus,pf,net=emp.cal_salary()

            m.writerow([emp.eid,emp._name, emp.dept,emp.get_salary(),hra,da,bonus,pf,net,emp.attendance,emp.performance()])
        f.close()
        print("CSV Exported Successfully!")

    except Exception as e:
        print(e)
