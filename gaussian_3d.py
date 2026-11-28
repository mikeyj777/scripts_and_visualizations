import numpy as np
import plotly.express as px
import plotly.graph_objects as go

max_mag = 5

x = np.linspace(-max_mag, max_mag, 50)
y = np.linspace(-max_mag, max_mag, 50)
z = np.linspace(-max_mag, max_mag, 50)

X, Y, Z = np.meshgrid(x, y, z)

w = np.exp(-(X**2 + Y**2 + Z**2)/2) / (2*np.pi)**1.5
w_flat = w.flatten()
w_norm = (w_flat - w_flat.min()) / (w_flat.max() - w_flat.min())
# fig = px.scatter_3d(
#   x=X.flatten(),
#   y=Y.flatten(),
#   z=Z.flatten(),
#   color=w_norm,
#   color_continuous_scale='Rainbow',
#   # log_x=True,
#   # log_y=True,
# )

# fig.update_traces(marker=dict(size=2, opacity=0.1))
# fig.update_layout(scene_aspectmode='cube')

fig = go.Figure(data=go.Volume(
    x=X.flatten(),
    y=Y.flatten(),
    z=Z.flatten(),
    value=w_norm,
    isomin=0.01,
    isomax=1.0,
    opacity=0.1,
    surface_count=25,
    colorscale='Rainbow',
))

fig.update_layout(scene_aspectmode='cube')


fig.show()