# Import the complete module
import arithmetic

print("Addition:", arithmetic.add(10, 5))
print("Subtraction:", arithmetic.sub(10, 5))
print("Multiplication:", arithmetic.mul(10, 5))
print("Division:", arithmetic.div(10, 5))

# Import selected functions
from arithmetic import add, sub

print("Selected add:", add(5, 3))
print("Selected sub:", sub(5, 3))
