import numpy as np
import matplotlib.pyplot as plt


def f(t,y):
    return y - t**2 + 1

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
y0 = 0.5
n = 10
h = 0.2

ts = np.zeros(n+1)
ys = np.zeros(n+1)

ts[0] = t0
ys[0] = y0 

for i in range(n):
    t_meio = ts[i] + h/2
    ts[i+1] = ts[i]+h
    ys[i+1] = ys[i] + (h/6)*(f(ts[i],Y1(ys[i])) + 2*f(t_meio,Y2(ys[i],ts[i],h)) + 2*f(t_meio,Y3(ys[i],ts[i],h)) + f(ts[i],Y4(ys[i],ts[i],h)))


for i in range(n+1):
    print(i,ts[i],ys[i])


# ---------------- gráfico ----------------

# solução exata (só vale para y' = y - t^2 + 1, y(0) = 0.5)
t_fino = np.linspace(ts[0], ts[-1], 200)
y_exato = (t_fino + 1)**2 - 0.5*np.exp(t_fino)

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(t_fino, y_exato, color="#257de0", linewidth=2, label="Solução exata")
ax.plot(ts, ys, "o", color="#f47230", markersize=8, markeredgecolor="white",
        markeredgewidth=2, label=f"Runge-Kutta 4 (h = {h})")

ax.set_title("Runge-Kutta 4: y' = y - t² + 1, y(0) = 0.5", loc="left", color="#191919")
ax.set_xlabel("t", color="#666666")
ax.set_ylabel("y(t)", color="#666666")
ax.tick_params(colors="#666666")
ax.grid(True, color="#e5e5e5", linewidth=0.8)
for lado in ["top", "right"]:
    ax.spines[lado].set_visible(False)
for lado in ["left", "bottom"]:
    ax.spines[lado].set_color("#cccccc")
ax.legend(frameon=False)

plt.tight_layout()
plt.show()



