import numpy as np 

def f(t ,u):
    return u - t

t0 = 0 # meu t0 no começo, depois eu vou alterando ele até chegar ao final do programa.
tf = 1
u0 = 2 # meu u(t0) = u(0)
n = 4 # número de iterações
h = (tf-t0)/n # Esse h é calculado como: (tempo final - tempo inicial)/ n° de iterações que forem pedidas no enunciado

ts = np.zeros(n + 1)
us = np.zeros(n + 1)

ts[0] = t0
us[0] = u0

for i in range(n):
    ts[i + 1] = ts[i] + h
    us[i + 1] = us[i] + h*(f(ts[i],us[i]))


for i in range(n+1):
    print(i,ts[i],us[i])


# ---------------- gráfico ----------------
import matplotlib.pyplot as plt

# solução exata (só vale para u' = u - t, u(0) = 2): u(t) = t + 1 + e^t
t_fino = np.linspace(ts[0], ts[-1], 200)
u_exato = t_fino + 1 + np.exp(t_fino)

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(t_fino, u_exato, color="#257de0", linewidth=2, label="Solução exata")
ax.plot(ts, us, "-o", color="#f47230", linewidth=2, markersize=8,
        markeredgecolor="white", markeredgewidth=2, label=f"Euler explícito (h = {h})")

ax.set_title("Euler explícito: u' = u - t, u(0) = 2", loc="left", color="#191919")
ax.set_xlabel("t", color="#666666")
ax.set_ylabel("u(t)", color="#666666")
ax.tick_params(colors="#666666")
ax.grid(True, color="#e5e5e5", linewidth=0.8)
for lado in ["top", "right"]:
    ax.spines[lado].set_visible(False)
for lado in ["left", "bottom"]:
    ax.spines[lado].set_color("#cccccc")
ax.legend(frameon=False)

plt.tight_layout()
plt.show()
