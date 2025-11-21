import csv

employees = []

quit = False

while not quit:
    name = input("Enter Emp. Name: ")
    department = input("Enter Emp. Department: ")
    salary = float(int(input("Enter Emp. Salary: ")))

    emp_dict = {"Name": name, "Department": department, "Salary": salary}
    employees.append(emp_dict)

    confirm = input("Continue(stop/*): ").lower()
    if confirm == "stop":
        quit = True

with open("employees.csv", "w") as file:
    writer = csv.DictWriter(file, fieldnames=["Name", "Department", "Salary"])
    writer.writerows(employees)
    