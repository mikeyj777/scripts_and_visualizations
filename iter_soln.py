import copy
import math
import cmath
import numpy as np
import plotly.express as px
import matplotlib.pyplot as plt
from scipy.special import lambertw as w


# a**x + x = b
# comparing iterated solutions to lambert w principal branch

a = complex(0.5,0.5)
b = complex(1,0.5)

ans = b - w(cmath.log(a) * a**b)/cmath.log(a)

z = 5

diffs = []

for _ in range(50):
  z = b - a**z
  diff = z - ans
  diffs.append([diff.real, diff.imag])


diffs = np.array(diffs)
diffs += 1e-32
orig = copy.deepcopy(diffs)
signs = orig/np.abs(orig)
diffs = np.abs(diffs)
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

# diffs = np.array(diffs)

# signs = np.sign(diffs)
# diff_logs = np.log(np.maximum(np.abs(diffs), 1e-32))

# x = diff_logs[:, 0]
# y = diff_logs[:, 1]

# iterations = np.arange(len(diffs))

# fig = px.scatter_3d(
#     x=np.concatenate([x, x]),
#     y=np.concatenate([y, y]),
#     z=np.concatenate([signs[:, 0], signs[:, 1]]),
#     color=np.tile(iterations, 2),
#     symbol=np.repeat(['Real', 'Imaginary'], len(diffs)),
#     color_continuous_scale='Rainbow',
#     labels={
#         'x': 'ln(|Real Error|)',
#         'y': 'ln(|Imaginary Error|)',
#         'z': 'Original Sign',
#         'color': 'Iteration',
#         'symbol': 'Component'
#     }
# )

# fig.update_traces(marker=dict(size=4))

# fig.update_layout(
#     scene=dict(
#         zaxis=dict(
#             tickvals=[-1, 0, 1],
#             range=[-1.2, 1.2]
#         ),
#         aspectmode='manual',
#         aspectratio=dict(x=1, y=1, z=0.5)
#     )
# )

# fig.show(config={'scrollZoom': True})