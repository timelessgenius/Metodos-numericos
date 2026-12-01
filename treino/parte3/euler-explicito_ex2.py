import numpy as np 
import matplotlib.pyplot as plt

def f(t,u,v):
    return u + v + 3*t
def g(t,u,v):
    return 2*u - v - t*u

t0 = 0
tf = 1
u0 = 0
v0 = -1
n = 5
h = (tf-t0)/n

ts = np.zeros(n+1)
us = np.zeros(n+1)
vs = np.zeros(n+1)

ts[0] = t0
us[0] = u0
vs[0] = v0

for i in range(n):
    ts[i+1] = ts[i] + h
    us[i+1] = us[i] + h*f(ts[i],us[i],vs[i])
    vs[i+1] = vs[i] + h*g(ts[i],us[i],vs[i])


for i in range(n+1):
    print(i,ts[i],us[i],vs[i])


# ---------------- gráfico ----------------

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(ts, us, "-o", color="#257de0", linewidth=2, markersize=8,
        markeredgecolor="white", markeredgewidth=2, label="u(t)")
ax.plot(ts, vs, "-o", color="#f47230", linewidth=2, markersize=8,
        markeredgecolor="white", markeredgewidth=2, label="v(t)")

ax.set_title(f"Euler explícito: sistema u' = f(t,u,v), v' = g(t,u,v)  (h = {h})",
             loc="left", color="#191919")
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


# Anotações:
# Se eu tiver apenas 1 eq. eu vou ter apenas uma função f(x,y,z,...)
# Se eu tiver um sistema linear NxN, eu vou ter N equações. Como foi o caso do exemplo 2 do slide, onde eu tenho um sistema de u' e v' e ai eu tenho duas funções, sendo uma f(t,u,v) e a outra g(t,u,v)