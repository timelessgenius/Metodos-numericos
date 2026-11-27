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
