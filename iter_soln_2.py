import cmath
import numpy as np
import plotly.express as px
from scipy.special import lambertw as w

# a**x + x = b

a_real = 0.5
a_imag = np.linspace(0, 2, 201)

b = complex(1, 0.5)
iterations = 50

results = []

for im in a_imag:

    a = complex(a_real, im)

    ans = b - w(cmath.log(a) * a**b) / cmath.log(a)

    z = 5

    for i in range(iterations):

        try:
            z = b - a**z
            diff = z - ans

            if not np.isfinite(diff):
                break

            results.append([
                diff.real,
                diff.imag,
                im,
                i
            ])

        except (OverflowError, ValueError):
            break

results = np.array(results)

# Preserve signed logarithmic methodology
diffs = results[:, :2]
signs = np.sign(diffs)

diff_logs = np.log(
    np.maximum(np.abs(diffs), 1e-32)
) * signs

x = diff_logs[:, 0]
y = diff_logs[:, 1]
z = results[:, 2]
idx = results[:, 3]

fig = px.scatter_3d(
    x=x,
    y=y,
    z=z,
    color=idx,
    color_continuous_scale='Rainbow',
    range_color=[0, iterations-1],
    labels={
        'x': 'Signed ln(|Real Error|)',
        'y': 'Signed ln(|Imaginary Error|)',
        'z': 'Imaginary(a)',
        'color': 'Iteration'
    }
)

fig.update_traces(
    marker=dict(size=2, opacity=0.8)
)

fig.update_layout(
    scene_aspectmode='cube'
)

fig.show(config={'scrollZoom': True})

pass