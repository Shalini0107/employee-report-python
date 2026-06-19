from abc import ABC, abstractmethod
class Person(ABC):
    def __init__(self, name):
        self._name=name

    @abstractmethod
    def generate_report(self):
        pass
class Employee(Person):
    def __init__(self, eid, name, dept, salary, attendance):
        super().__init__(name)
        self.eid=eid
        self.dept=dept
        self.__salary=salary
        self.attendance=attendance
    def get_salary(self):
        return self.__salary
    def set_salary(self,salary):
        if salary>0:
            self.__salary=salary
    def cal_salary(self):
        hra=self.__salary * 20/100
        da=self.__salary * 10/100
        bonus=self.__salary * 5/100
        pf=self.__salary * 8/100
        net_sal=self.__salary+hra+da+bonus-pf
        return(hra,da,bonus,pf,net_sal)           
    
    def performance(self):
        if self.attendance>=26:
            return "Excellent"
        elif self.attendance>=20:
            return "Good"
        else:
            return "Average"
    
    def generate_report(self):                           
       hra,da,bonus,pf,net_sal =  self.cal_salary()  

       print("\n EMPLOYEE REPORT")
       print("Employee ID:", self.eid)
       print("Employee  Name:", self._name)
       print("Department:", self.dept)
       print("Basic Salary:", self.__salary)

       print("\nSalary Details:")
       print("HRA:", hra)
       print("DA:", da)
       print("Bonus:", bonus)
       print("PF Deduction:", pf)
       print("Net Salary:", net_sal)

       print("Attendance:", self.attendance)
       print("Rating:", self.performance())
