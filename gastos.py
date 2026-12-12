import csv
from datetime import date

# 1. Pedir datos
nombre = input("¿En qué gastaste? ")
monto = float(input("¿Cuánto gastaste? $"))
categoria = input("Categoría (comida, transporte, casa, otro): ")

# 2. Guardar en archivo
hoy = date.today()
with open("gastos.csv", "a", newline="", encoding="utf-8") as archivo:
    escritor = csv.writer(archivo)
    escritor.writerow([hoy, nombre, categoria, monto])

print(f"Guardado: {nombre} - ${monto} en {categoria} el {hoy}")

# 3. Leer todo y sacar totales
total = 0
with open("gastos.csv", "r", encoding="utf-8") as archivo:
    lector = csv.reader(archivo)
    for fila in lector:
        total += float(fila[3])

print(f"Total gastado hasta hoy: ${total}")
