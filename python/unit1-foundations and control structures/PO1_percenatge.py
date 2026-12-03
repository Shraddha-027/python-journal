# Program to calculate total, average and percentage

marks1 = float(input("Enter marks in Eglish: "))
marks2 = float(input("Enter marks in Hindi: "))
marks3 = float(input("Enter marks in Maths : "))
marks4 = float(input("Enter marks in Science: "))
marks5 = float(input("Enter marks in Social Science: "))

total = marks1 + marks2 + marks3 + marks4 + marks5
average = total / 5
percentage = (total / 500) * 100

print("Total Marks =", total)
print("Average Marks =", average)
print("Percentage =", percentage, "%")