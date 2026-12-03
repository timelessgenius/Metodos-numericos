import numpy as np
import matplotlib.pyplot as plt

def f1(t,x1,x2):
    return (m1*g + k2*(x2 - x1) - k1*x1)/m1
def f2(t,x1,x2,x3):
    return (m2*g + k3*(x3 - x2) + k2*(x1 - x2))/m2
def f3(t,x2,x3):
    return (m3*g + k3*(x2 - x3))/m3

t0 = 0
tf = 30
x10 = 0 # posições iniciais
x20 = 0
x30 = 0
v10 = 0 # velocidades iniciais
v20 = 0
v30 = 0
m1 = 60
m2 = 70
m3 = 80
k1 = 50
k2 = 100
k3 = 50
g = 9.81
n = 10000 # Se eu colocasse n = 100, isso aqui vai explodir
h = (tf-t0)/n

ts = np.zeros(n+1)
x1s = np.zeros(n+1)
x2s = np.zeros(n+1)
x3s = np.zeros(n+1)
v1s = np.zeros(n+1)
v2s = np.zeros(n+1)
v3s = np.zeros(n+1)

ts[0] = t0
x1s[0] = x10
x2s[0] = x20
x3s[0] = x30
v1s[0] = v10
v2s[0] = v20
v3s[0] = v30

for i in range(n):
    ts[i+1] = ts[i] + h
    x1s[i+1] = x1s[i] + h*v1s[i]
    x2s[i+1] = x2s[i] + h*v2s[i]
    x3s[i+1] = x3s[i] + h*v3s[i]
    v1s[i+1] = v1s[i] + h*f1(ts[i],x1s[i],x2s[i])
    v2s[i+1] = v2s[i] + h*f2(ts[i],x1s[i],x2s[i],x3s[i])
    v3s[i+1] = v3s[i] + h*f3(ts[i],x2s[i],x3s[i])


# for i in range(n+1):
#     print(i,ts[i],x1s[i],x2s[i],x3s[i],v1s[i],v2s[i],v3s[i])


# ---------------- gráfico das posições ----------------

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(ts, x1s, color="#257de0", linewidth=2, label="x1(t)")
ax.plot(ts, x2s, color="#2e9e4f", linewidth=2, label="x2(t)")
ax.plot(ts, x3s, color="#d93b3b", linewidth=2, label="x3(t)")

ax.set_title(f"Euler explícito (h = {h}): posições dos saltadores", loc="left", color="#191919")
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
ax.plot(ts, v1s, color="#257de0", linewidth=2, label="v1(t)")
ax.plot(ts, v2s, color="#2e9e4f", linewidth=2, label="v2(t)")
ax.plot(ts, v3s, color="#d93b3b", linewidth=2, label="v3(t)")

ax.set_title(f"Euler explícito (h = {h}): velocidades dos saltadores", loc="left", color="#191919")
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
