import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return 2*x**3+(1)*x**2+(-5)*x+(6)

t = np.arange(1,8,3)

plt.plot(t, f(t))

plt.show()