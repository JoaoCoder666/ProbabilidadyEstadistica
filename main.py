import matplotlib.pyplot as plt

# Datos de ejemplo
meses = ["Ene", "Feb", "Mar", "Abr", "May", "Jun"]
ventas = [120, 150, 180, 220, 210, 260]

# Crear la figura
plt.figure(figsize=(8, 4))

# Gráfico de línea
plt.plot(meses, ventas, marker="o", label="Ventas 2024")

# Configuración del gráfico
plt.title("Ventas por Mes")
plt.xlabel("Mes")
plt.ylabel("Unidades Vendidas")
plt.grid(True)
plt.legend()

# Guardar la imagen
plt.savefig("grafico_ventas.png")

# Mostrar en pantalla
plt.show()
