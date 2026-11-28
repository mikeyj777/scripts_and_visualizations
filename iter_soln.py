import copy
import math
import cmath
import numpy as np
import plotly.express as px
import matplotlib.pyplot as plt
from scipy.special import lambertw as w


# a**x + x = b
# comparing iterated solutions to lambert w principal branch

a = complex(1,1)
b = complex(2,2)

ans = b - w(cmath.log(a) * a**b)/cmath.log(a)

z = 5

diffs = []

for _ in range(50):
  z = b - a**z
  diff = z - ans
  diffs.append([diff.real, diff.imag])


orig = copy.deepcopy(diffs)
orig = np.array(orig)
orig += 1e-32
signs = orig/np.abs(orig)
diffs = np.abs(np.array(diffs))
diff_logs = np.log(diffs)
diff_logs = diff_logs * signs
x = diff_logs[:,0]
y = diff_logs[:,1]

fig = px.scatter(
  x=x,
  y=y,
  color=np.arange(len(diff_logs)),
  color_continuous_scale='Rainbow',
)

fig.show(config={'scrollZoom': True})