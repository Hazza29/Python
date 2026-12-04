import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit

data = np.loadtxt("curve-data.csv", delimiter=",")

x = data[:, 0]
y = data[:, 1]

def cubic(x, a, b, c, d):
    return a*x**3 + b*x**2 + c*x + d

popt, pcov = curve_fit(cubic, x, y)

a, b, c, d = popt

print("Cubic function:")
print(f"y = {a:.8f}x^3 + {b:.8f}x^2 + {c:.8f}x + {d:.8f}")

x_fit = np.linspace(min(x), max(x), 500)
y_fit = cubic(x_fit, a, b, c, d)

plt.scatter(x, y, label="Original data")
plt.plot(x_fit, y_fit, label="Fitted cubic curve")

plt.xlabel("x")
plt.ylabel("y")
plt.title("Cubic Curve Fitting")

plt.legend()
plt.grid()
plt.show()
