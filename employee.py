class Employee:

    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def calculate_bonus(self):
        return self.salary * 0.10

    def display(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Monthly Salary:", self.salary)
        print("Annual Salary:", self.annual_salary())
        print("Monthly Bonus:", self.calculate_bonus())


emp = Employee(101, "Ayush", 30000)

emp.display()