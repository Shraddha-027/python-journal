emp = {
    101: ["Rahul", "IT", 30000],
    102: ["Amit", "HR", 20000],
    103: ["Priya", "IT", 40000]
}
print("Dictionary:", emp)
emp[104] = ["Neha", "Sales", 25000]
emp[101] = ["Rahul", "IT", 35000]
del emp[102]
print("Keys:", emp.keys())
print("Values:", emp.values())
print("Items:", emp.items())
id = int(input("Enter Employee ID: "))
if id in emp:
    print("Employee:", emp[id])
else:
    print("Employee not found")
high = {k:v for k,v in emp.items() if v[2]>30000}
print("High Salary Employees:", high)