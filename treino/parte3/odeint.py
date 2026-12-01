from scipy.integrate import odeint
import numpy as np
import matplotlib.pyplot as plt


def f(t,u,v):
    return u + v + 3*t

def g(t,u,v):
    return 2*u - v- t*u

def func(Y,t):
    u, v = Y
    return [f(t,u,v),g(t,u,v)]


t0 = 0
tf = 1
u0 = 0
v0 = -1
n = 5
h = (tf-t0)/n

ts = np.zeros(n+1) 

ts[0] = t0

for i in range (n):
    ts[i+1] = ts[i] + h

ans = odeint(func, [u0,v0], ts)

# ---------------- gráfico ----------------

fig, ax = plt.subplots(figsize=(8, 5))

ax.plot(ts, ans[:,0], "-o", color="#257de0", linewidth=2, markersize=8,
        markeredgecolor="white", markeredgewidth=2, label="u(t) - odeint")
ax.plot(ts, ans[:,1], "-o", color="#f47230", linewidth=2, markersize=8,
        markeredgecolor="white", markeredgewidth=2, label="v(t) - odeint")

ax.set_title("odeint: sistema u' = f(t,u,v), v' = g(t,u,v)", loc="left", color="#191919")
ax.set_xlabel("t", color="#666666")
ax.set_ylabel("valor", color="#666666")
ax.tick_params(colors="#666666")
ax.grid(True, color="#e5e5e5", linewidth=0.8)
for lado in ["top", "right"]:
    ax.spines[lado].set_visible(False)
for lado in ["left", "bottom"]:
    ax.spines[lado].set_color("#cccccc")
ax.legend(frameon=False)

plt.tight_layout()
plt.show()