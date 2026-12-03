from scipy.integrate import odeint
import numpy as np
import matplotlib.pyplot as plt


m1 = 60
m2 = 70
m3 = 80
k1 = 50
k2 = 100
k3 = 50
g = 9.81


def f1(t,x1,x2,x3):
    return (m1*g + k2*(x2 - x1) - k1*x1)/m1

def f2(t,x1,x2,x3):
    return (m2*g + k3*(x3 - x2) + k2*(x1 - x2))/m2

def f3(t,x1,x2,x3):
    return (m3*g + k3*(x2 - x3))/m3

def func(Y,t):
    x1, x2, x3, v1, v2, v3 = Y
    return [v1, v2, v3, f1(t,x1,x2,x3), f2(t,x1,x2,x3), f3(t,x1,x2,x3)]


t0 = 0
tf = 30
x10 = 0
x20 = 0
x30 = 0
v10 = 0
v20 = 0
v30 = 0
n = 100
h = (tf-t0)/n

ts = np.zeros(n+1)

ts[0] = t0

for i in range (n):
    ts[i+1] = ts[i] + h

ans = odeint(func, [x10,x20,x30,v10,v20,v30], ts)

# ---------------- gráfico das posições ----------------

fig, ax = plt.subplots(figsize=(8, 5))

ax.plot(ts, ans[:,0], "-", color="#257de0", linewidth=2, label="x1(t) - odeint")
ax.plot(ts, ans[:,1], "-", color="#2e9e4f", linewidth=2, label="x2(t) - odeint")
ax.plot(ts, ans[:,2], "-", color="#d93b3b", linewidth=2, label="x3(t) - odeint")

ax.set_title("odeint: posições dos saltadores", loc="left", color="#191919")
ax.set_xlabel("t (s)", color="#666666")
ax.set_ylabel("x(t) (m)", color="#666666")
ax.tick_params(colors="#666666")
ax.grid(True, color="#e5e5e5", linewidth=0.8)
for lado in ["top", "right"]:
    ax.spines[lado].set_visible(False)
for lado in ["left", "bottom"]:
    ax.spines[lado].set_color("#cccccc")
ax.legend(frameon=False)

plt.tight_layout()

# ---------------- gráfico das velocidades ----------------

fig, ax = plt.subplots(figsize=(8, 5))

ax.plot(ts, ans[:,3], "-", color="#257de0", linewidth=2, label="v1(t) - odeint")
ax.plot(ts, ans[:,4], "-", color="#2e9e4f", linewidth=2, label="v2(t) - odeint")
ax.plot(ts, ans[:,5], "-", color="#d93b3b", linewidth=2, label="v3(t) - odeint")

ax.set_title("odeint: velocidades dos saltadores", loc="left", color="#191919")
ax.set_xlabel("t (s)", color="#666666")
ax.set_ylabel("v(t) (m/s)", color="#666666")
ax.tick_params(colors="#666666")
ax.grid(True, color="#e5e5e5", linewidth=0.8)
for lado in ["top", "right"]:
    ax.spines[lado].set_visible(False)
for lado in ["left", "bottom"]:
    ax.spines[lado].set_color("#cccccc")
ax.legend(frameon=False)

plt.tight_layout()
plt.show()
