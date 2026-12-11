import math
import numpy as np

for val in range(1,100):
  bits = math.floor(math.log2(val))
  register = np.zeros(bits+1)
  w = val
  if w == 65:
    pass
  i = bits
  while w > 0 and i >= 0:
    if w >= 2**i:
      register[bits-i] = 1
      w -= 2**i
    i -= 1
    
  print(f'{val} in binary is {register}')