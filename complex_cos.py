import cmath
import numpy as np
import matplotlib.pyplot as plt

z = complex(1, 1)
fxn = cmath.cos

def repeat_fxn(fxn = cmath.cos, z = complex(0,1), iters = 50):
  ans = [[
    z.real,
    z.imag,
    z.real,
    z.imag
  ]]
  w = z
  try:
    for _ in range(iters):
      z = cmath.cos(z)
      w = cmath.sin(z)
      ans.append([
        z.real,
        z.imag,
        w.real,
        w.imag
      ])
  except:
    pass
  ans = np.array(ans)
  return ans, z

ans, z = repeat_fxn(z=z, iters = 1000)

# plt.scatter(x=ans[:,0], y=ans[:,1],c=range(len(ans)),
#     cmap='rainbow_r',
#     s=25)
# plt.xlim(-10, 10)
# plt.ylim(-10, 10)
# plt.gca().set_aspect('equal', adjustable='box')
plt.scatter(x=ans[:,0], y=ans[:,1], color='red')
plt.scatter(x=ans[:,2], y=ans[:,3], color='blue')
plt.show()

apple = 1