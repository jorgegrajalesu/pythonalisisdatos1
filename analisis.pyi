import matplotlib.pyplot as plt
import pandas as pd

# Datos ficticios del KPI de atención a usuarios
data = {
    "Mes": ["Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto"],
    "Tickets Recibidos": [320, 410, 380, 450, 500, 530],
    "Tickets Resueltos": [300, 395, 360, 440, 480, 520],
    "TPR (horas)": [2.5, 2.0, 2.3, 1.8, 1.9, 1.6],
    "TPRes (horas)": [10.2, 9.1, 9.5, 8.7, 8.5, 7.9],
    "Satisfacción (%)": [82, 85, 87, 89, 90, 92],
    "FCR (%)": [68, 72, 75, 77, 80, 83]
}

df = pd.DataFrame(data)

# --- Gráfico 1: Tickets recibidos vs resueltos ---
plt.figure(figsize=(8,5))
plt.bar(df["Mes"], df["Tickets Recibidos"], alpha=0.6, label="Recibidos")
plt.bar(df["Mes"], df["Tickets Resueltos"], alpha=0.8, label="Resueltos")
plt.title("Tickets Recibidos vs Resueltos")
plt.ylabel("Cantidad de Tickets")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# --- Gráfico 2: Evolución de TPR y TPRes ---
plt.figure(figsize=(8,5))
plt.plot(df["Mes"], df["TPR (horas)"], marker="o", label="TPR (horas)")
plt.plot(df["Mes"], df["TPRes (horas)"], marker="o", label="TPRes (horas)")
plt.title("Evolución de Tiempos de Atención")
plt.ylabel("Horas")
plt.legend()
plt.grid(True, linestyle="--", alpha=0.6)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# --- Gráfico 3: Satisfacción y FCR ---
plt.figure(figsize=(8,5))
plt.plot(df["Mes"], df["Satisfacción (%)"], marker="o", label="Satisfacción (%)")
plt.plot(df["Mes"], df["FCR (%)"], marker="o", label="FCR (%)")
plt.title("Evolución de Satisfacción y Resolución en Primer Contacto")
plt.ylabel("Porcentaje (%)")
plt.ylim(60, 100)
plt.legend()
plt.grid(True, linestyle="--", alpha=0.6)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
