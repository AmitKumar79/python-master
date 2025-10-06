class Employee:
    def __init__(self, name, role):
        self.name, self.role = name, role
    def promote(self, new_role):
        self.role = new_role
        print(f"{self.name} promoted to {self.role}")

if __name__ == '__main__':
    emp = Employee("Amit", "Data Engineer")
    emp.promote("Lead Data Engineer")
