x = 10
def show():
    global x
    y = 20
    x = 30
    print("Local:", y)
    print("Global:", x)
show()
square = lambda x: x*x
cube = lambda x: x*x*x
maximum = lambda a,b: max(a,b)
add = lambda a,b: a+b
print(square(5))
print(cube(3))
print(maximum(10,20))
print(add(5,5))