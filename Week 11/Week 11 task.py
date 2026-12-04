import math
from matplotlib import pyplot as plt

x0 = 0
y0 = 1
h = 0.05
num_steps = 20

def f(x,y):
    return 2*x**2*y

def y_exact(x):
    return math.exp((2/3)*x**3)

xn = x0
yn = y0

x_values = [x0]
y_values = [y0]

for i in range(0,num_steps):

    xnext = xn + h

    ynext = yn + h*f(xn,yn)

    print(xnext, ynext)

    x_values.append(xnext)
    y_values.append(ynext)

    xn = xnext
    yn = ynext

exact_values = []

for x in x_values:
    exact_values.append(y_exact(x))

plt.plot(x_values, y_values, label="Euler's Method")

plt.plot(x_values, exact_values, label="Exact Solution")

plt.xlabel("x")
plt.ylabel("y")
plt.title("Euler's Method vs Exact Solution")

plt.legend()
plt.grid()

plt.show()

y_estimate = yn
y_true = y_exact(1)

error = 100*((y_estimate-y_true)/y_true)

print("Estimated value:", y_estimate)
print("Exact value:", y_true)
print("Percentage error:", error, "%")
