try:
    a = int(input("Enter number: "))
    b = int(input("Enter number: "))

    print("Division:", a/b)

    l = [10, 20, 30]
    print(l[5])

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Enter valid number")

except IndexError:
    print("Invalid index")

else:
    print("No error")

finally:
    print("Program completed")

age = int(input("Enter age: "))

if age < 18:
    raise Exception("Not eligible")
else:
    print("Eligible")