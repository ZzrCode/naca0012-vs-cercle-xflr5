import numpy as np

n = 120
t = np.linspace(0, 2 * np.pi, n)

f = open("cercle.dat", "w")
f.write("Cercle\n")

for i in range(n):
    x = 0.5 + 0.5 * np.cos(t[i])
    y = 0.5 * np.sin(t[i])
    f.write(f"{x:.6f} {y:.6f}\n")

f.close()
print("eh voila !")