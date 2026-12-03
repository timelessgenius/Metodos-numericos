import numpy as np
import matplotlib.pyplot as plt




def f(t,y):
    x1, x2, x3, v1, v2, v3 = y
    return np.array([v1,v2,v3,(m1*g + k2*(x2 - x1) - k1*x1)/m1,(m2*g + k3*(x3 - x2) + k2*(x1 - x2))/m2,(m3*g + k3*(x2 - x3))/m3])

def Y1(y):
    return y

def Y2(y,t,h):
    return y + (h/2)*f(t,Y1(y))

def Y3(y,t,h):
    t_meio = t + h/2
    return y + (h/2)*f(t_meio,Y2(y,t,h))

def Y4(y,t,h):
    t_meio = t + h/2
    return y + h*f(t_meio,Y3(y,t,h))


t0 = 0
tf = 30
y0 = [0, 0, 0, 0, 0, 0]
n = 100
h = (tf-t0)/n

m1 = 60
m2 = 70
m3 = 80
k1 = 50
k2 = 100
k3 = 50
g = 9.81


ts = np.zeros(n+1)
ys = np.zeros((n+1, 6))

ts[0] = t0
ys[0] = y0

for i in range(n):
    t_meio = ts[i] + h/2
    ts[i+1] = ts[i]+h
    ys[i+1] = ys[i] + (h/6)*(f(ts[i],Y1(ys[i])) + 2*f(t_meio,Y2(ys[i],ts[i],h)) + 2*f(t_meio,Y3(ys[i],ts[i],h)) + f(ts[i]+h,Y4(ys[i],ts[i],h)))


# for i in range(n+1):
#     print(i,ts[i],ys[i])


# ---------------- gráfico das posições ----------------

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(ts, ys[:,0], color="#257de0", linewidth=2, label="x1(t)")
ax.plot(ts, ys[:,1], color="#2e9e4f", linewidth=2, label="x2(t)")
ax.plot(ts, ys[:,2], color="#d93b3b", linewidth=2, label="x3(t)")

ax.set_title(f"Runge-Kutta 4 (h = {h}): posições dos saltadores", loc="left", color="#191919")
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
ax.plot(ts, ys[:,3], color="#257de0", linewidth=2, label="v1(t)")
ax.plot(ts, ys[:,4], color="#2e9e4f", linewidth=2, label="v2(t)")
ax.plot(ts, ys[:,5], color="#d93b3b", linewidth=2, label="v3(t)")

ax.set_title(f"Runge-Kutta 4 (h = {h}): velocidades dos saltadores", loc="left", color="#191919")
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



