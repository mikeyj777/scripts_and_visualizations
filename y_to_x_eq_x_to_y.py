import copy
import math
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from cmath import log


from scipy.special import lambertw as w

def get_x(y):
  ans = complex(0,0)
  try:
    val = -log(y)/y
    ans = w(val)/val
  except:
    pass
  return ans

i = -10
max_diff = 0
log_max_diff = 0
diff=0
ans = []
iter = -1
while i <= 10:
  j = -10
  i += 0.1
  while j <= 10:
    iter += 1
    j += 0.1
    y = complex(i, j)
    x = get_x(y)
    ans.append({
      'x_real': x.real,
      'x_imag': x.imag,
      'y': y,
      'mag_y': abs(y),
    })
    # if iter % 1000 == 0:
    #   print(ans[-1])

df = pd.DataFrame(ans)
xs = df['x_real']
ys = df['x_imag']
mag = df['mag_y']

norm = Normalize(vmin=mag.min(), vmax=mag.max())

plt.figure(figsize=(10, 10))

sc = plt.scatter(
    xs,
    ys,
    c=mag,
    cmap='rainbow_r',
    norm=norm,
    s=2,
    alpha=0.8
)

plt.colorbar(sc, label='Input magnitude |y|')

plt.xlabel('Real(x)')
plt.ylabel('Imag(x)')
plt.axis('equal')
plt.show()