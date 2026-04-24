import numpy as np
r1 = np.random.randn(1000)
r2 = np.random.randn(1000)
#d = (r1 < 0) & (r2 < 0)
d = (r1 < 0) | (r2 < 0)
#d = d.astype(int)
#print(d)
