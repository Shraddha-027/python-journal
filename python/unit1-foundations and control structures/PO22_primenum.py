num = int(input("Enter an integer: "))
if num <= 1:
    print("The number is not prime.")
else:
    prime = True
    for i in range(2, num):
        if num % i == 0:
            prime = False
            break
    if prime:
        print("The number is prime.")
    else:
        print("The number is not prime.")