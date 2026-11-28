import numpy as np

base = 1
ans = []
starting_cube = 1
while True:
  length = base
  arr = 2 * np.arange(length) + starting_cube
  cube = base ** 3
  cube_by_odd_sum = arr.sum()
  diff = cube_by_odd_sum - cube
  ans.append({
    'base': base,
    'cube': cube,
    'cube_by_odd_sum': cube_by_odd_sum,
    'diff': diff
  })
  if diff != 0:
    apple = 1
  base += 1
  starting_cube = arr.max() + 2
  if base % 10000 == 0:
    print(f'{base} so far so good {ans[-1]}')
