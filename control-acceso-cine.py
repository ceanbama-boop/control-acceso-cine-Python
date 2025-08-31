edad = int(input("Por favor ingrese la edad del cliente: "))


if edad < 12:
    precio = 10
elif edad < 18:
    precio = 15
else:
    precio = 20

print(f"El precio de su entrada es: {precio}")