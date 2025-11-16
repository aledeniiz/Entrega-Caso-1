import numpy as np
import matplotlib.pyplot as plt

# --- Constantes ---
C1 = -0.875
C2 = 1.5833333
C3 = 0.7119161092
C4 = -1.1372725727

# --- Funciones ---
def x_opt(t):
    return t**2/4 + t**4/24 + C1*t + C2

def y_opt(t):
    return 2*(t/3 + C3)**1.5 + C4

# --- Rango de t ---
t = np.linspace(0, 3, 800)
x_vals = x_opt(t)
y_vals = y_opt(t)
dif = x_vals - y_vals

# --- Buscar TODOS los cruces (cambios de signo) ---
cruces_t = []
cruces_val = []

for i in range(len(t)-1):
    if dif[i] == 0:
        cruces_t.append(t[i])
        cruces_val.append(x_vals[i])
    else:
        if dif[i] * dif[i+1] < 0:   # cambio de signo
            # Interpolación lineal para aproximar el cruce
            t0, t1 = t[i], t[i+1]
            d0, d1 = dif[i], dif[i+1]
            t_cross = t0 - d0*(t1 - t0)/(d1 - d0)
            cruces_t.append(t_cross)
            cruces_val.append(x_opt(t_cross))

# --- Gráfico ---
plt.figure(figsize=(9,6))
plt.plot(t, x_vals, label="x(t)  (PIB)", linewidth=2.2, color="#d4a017")
plt.plot(t, y_vals, label="y(t)  (Consumo hogares)", linewidth=2.2, color="#2a6fba")

# Puntos de cruce
plt.scatter(cruces_t, cruces_val, marker="x", color="red", s=90, label="Cruces x(t)=y(t)")

for tc, vc in zip(cruces_t, cruces_val):
    plt.axvline(tc, color="red", linestyle="--", alpha=0.4)
    plt.axhline(vc, color="red", linestyle="--", alpha=0.4)

plt.title("Curvas óptimas $x(t)$ e $y(t)$ con todos los puntos de cruce", fontsize=15)
plt.xlabel("t")
plt.ylabel("Valor")
plt.grid(True, linestyle="--", linewidth=0.7, alpha=0.55)
plt.legend()
plt.tight_layout()
plt.show()

# --- Imprimir valores ---
print("Puntos de cruce encontrados:")
for tc, vc in zip(cruces_t, cruces_val):
    print(f"t ≈ {tc:.4f}   valor ≈ {vc:.4f}")
