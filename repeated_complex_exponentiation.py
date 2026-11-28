import cmath
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px

r=0.01
im = 0

a = []


  
while im <= 2:
  im += 0.1
  val = complex(r,im)
  a.append([val.real, val.imag, im, 0])
  for i in range(1,101):
      val = val**val
      a.append([val.real, val.imag, im, i])

a = np.array(a)
a = np.abs(a)
x = a[:,0]
y = a[:,1]
z_vals = a[:,2]
cols = a[:,3]

# fig = px.scatter_3d(
#   x=x,
#   y=y,
#   z=z_vals,
#   color=z_vals,
#   color_continuous_scale='Rainbow',
#   log_x=True,
#   log_y=True,
# )

fig = px.line_3d(
    x=np.abs(a[:, 0]),
    y=np.abs(a[:, 1]),
    z=a[:, 2],
    line_group=a[:, 2].astype(str),
    color=a[:, 2].astype(str),
    color_discrete_sequence=px.colors.sample_colorscale(
        'Rainbow',
        np.linspace(0, 1, len(np.unique(a[:, 2])))
    ),
    labels={
        'x': '|Real(z)|',
        'y': '|Imag(z)|',
        'z': 'Initial Imaginary Component',
        'color': 'Initial Im(z)'
    },
    log_x=True,
    log_y=True
)

fig.update_traces(line=dict(width=4))

fig.show()