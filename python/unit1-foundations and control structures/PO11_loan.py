age = int(input("Enter your age: "))
income = float(input("Enter your monthly income: "))
credit_score = int(input("Enter your credit score: "))

if age >= 21 and income >= 25000 and credit_score >= 700:
    print("Person is eligible for the loan.")
else:
    print("Person is not eligible for the loan.")