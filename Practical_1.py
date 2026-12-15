import numpy as np
from datetime import datetime



# a = [1,2,3]
# print(a)
# print(type(a))

# b = np.array([4,5,6])
# print(b)
# print(type(b))
# print(b.ndim)

r = np.full((2,3),20)
print("-"*20)
print(r)
print("-"*20)
print(f"Dimension of r: {r.ndim}")
print("-"*20)
c = np.empty((2,3))
print(c)
print("-"*20)
print(c.ndim)
print("-"*20)