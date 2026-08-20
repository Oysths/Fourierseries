#A fourier seriers is on a non-complex form is given by a_0 + sum(1, N, n, a_n*cos(n*pi*x/L)) + sum(1, N, n, b_n*sin(n*pi*x/L))
import json
import numpy as np

x = []
y = []

center = [400, 400]

with open("drawingdata.json", "r") as file:
    data = json.load(file)

for dat in data:
    x.append(dat["x"])
    y.append(dat["y"])

x = np.array(x)
y = np.array(y)

x -= center[0]
y -= center[1]

N = 30

def a_0(funclist):
    integral_sum = 0
    L = len(funclist)
    for i in range (len(funclist)-1):
        integral_sum += (funclist[i] + funclist[i+1])/2
    a0 = integral_sum/L
    return a0    

def a(funclist, n):
    integral_sum = 0
    L = len(funclist)
    for i in range (len(funclist)-1):
        f_i = funclist[i]*np.cos(2*np.pi*n*i/L)
        f_i_plus = funclist[i+1]*np.cos(2*np.pi*n*(i+1)/L)
        integral_sum += (f_i + f_i_plus)/2
    an = (2/L)*integral_sum
    return an

def b(funclist, n):
    integral_sum = 0
    L = len(funclist)
    for i in range (len(funclist)-1):
        f_i = funclist[i]*np.sin(2*np.pi*n*i/L)
        f_i_plus = funclist[i+1]*np.sin(2*np.pi*n*(i+1)/L)
        integral_sum += (f_i + f_i_plus)/2
    bn = (2/L)*integral_sum
    return bn

x_coefs = []
y_coefs = []

x_coefs.append({"L": len(x)})
x_coefs.append({"x": center[0]})
y_coefs.append({"y": center[1]})

x_coefs.append({"a0": float(a_0(x))}) #converter til python floats (var numpy float64)
y_coefs.append({"a0": float(a_0(y))})


for i in range (1, N+1):
    x_coefs.append({"N": i, "an": float(a(x, i)), "bn": float(b(x, i))})
    y_coefs.append({"N": i, "an": float(a(y, i)), "bn": float(b(y, i))})

with open("x_coefs.json", "w") as file:
    json.dump(x_coefs, file, indent=4)

with open("y_coefs.json", "w") as file:
    json.dump(y_coefs, file, indent=4)