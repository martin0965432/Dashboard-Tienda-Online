from faker import Faker
import pandas as pd
import random

# Inicializamos Faker en español (México)
fake = Faker("es_MX")

# Definimos categorías y otros parámetros
categorias = ["Electrónica", "Ropa", "Hogar", "Deportes", "Juguetes"]
metodos_pago = ["Tarjeta de crédito", "Tarjeta de débito", "PayPal", "Transferencia", "Efectivo"]
ciudades = ["CDMX", "Monterrey", "Guadalajara", "Puebla", "Mérida", "Cancún"]

# Lista para almacenar los datos
data = []

# Generamos 1000 registros ficticios
for _ in range(1000):
    fecha = fake.date_between(start_date="-1y", end_date="today")
    categoria = random.choice(categorias)
    venta = round(random.uniform(100, 5000), 2)  # monto de venta en MXN
    cliente_nuevo = random.choice([0, 1])  # 1 = nuevo, 0 = recurrente
    satisfaccion = random.randint(1, 5)  # escala 1 a 5
    metodo_pago = random.choice(metodos_pago)
    ciudad = random.choice(ciudades)

    # Agregamos la fila
    data.append([fecha, categoria, venta, cliente_nuevo, satisfaccion, metodo_pago, ciudad])

# Convertimos a DataFrame
df = pd.DataFrame(data, columns=[
    "Fecha", "Categoria", "Venta", "Cliente_Nuevo", "Satisfaccion", "Metodo_Pago", "Ciudad"
])

# Guardamos en un archivo CSV
df.to_csv("ventas_faker.csv", index=False, encoding="utf-8")

print("✅ Dataset generado correctamente: ventas_faker.csv")
