t = (101, 102, 103, 104)
print("Tuple:", t)
print("Index:", t[0])
print("Slicing:", t[1:3])
print("Concatenation:", t+(105,))
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print("Union:", a | b)
print("Intersection:", a & b)
print("Difference:", a - b)
print("Symmetric Difference:", a ^ b)
print("Subset:", a.issubset(b))
print("Superset:", a.issuperset(b))
a.add(7)
a.remove(1)
print("Updated Set:", a)
sq = {x*x for x in range(1,11) if x%2==0}
print("Even Squares:", sq)