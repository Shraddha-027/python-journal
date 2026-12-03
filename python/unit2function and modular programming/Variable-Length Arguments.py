def student(name, *marks, **info):
    total = sum(marks)
    avg = total / len(marks)
    highest = max(marks)
    print("Name:", name)
    print("Information:", info)
    return total, avg, highest
t, a, h = student("Rahul", 80, 90, 85,
                  roll=101, cls="MCA")
print("Total:", t)
print("Average:", a)
print("Highest:", h)