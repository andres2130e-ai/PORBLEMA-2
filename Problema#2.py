# Matriz del menú
menu = [
    ["Hamburguesa", "Comida Rápida", 25000],
    ["Pizza", "Comida Rápida", 32000],
    ["Ensalada", "Saludable", 18000],
    ["Pasta", "Italiana", 28000],
    ["Sushi", "Japonesa", 40000],
    ["Perro Caliente", "Comida Rápida", 15000]
]

# Función para calcular precio final
def calcular_precio_final(categoria, precio):

    categoria_objetivo = "Comida Rápida"
    umbral = 20000

    if categoria == categoria_objetivo and precio > umbral:
        descuento = precio * 0.15
        precio_final = precio - descuento
    else:
        precio_final = precio

    return precio_final

# Informe final
print("INFORME DE PROMOCIONES DEL RESTAURANTE")
print("--------------------------------------")

for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio = producto[2]

    precio_final = calcular_precio_final(categoria, precio)

    print("Producto:", nombre)
    print("Categoría:", categoria)
    print("Precio Base: $", precio)
    print("Precio Final: $", precio_final)
    print("--------------------------------------")