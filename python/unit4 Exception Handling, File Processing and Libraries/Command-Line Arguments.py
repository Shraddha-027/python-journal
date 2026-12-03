import sys
a = int(sys.argv[1])
b = int(sys.argv[2])
op = sys.argv[3]
if op == "+":
    print(a+b)
elif op == "-":
    print(a-b)
elif op == "*":
    print(a*b)
elif op == "/":
    print(a/b)
else:
    print("Invalid operator")