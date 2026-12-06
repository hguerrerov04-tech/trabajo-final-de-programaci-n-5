"""

- Nombre: Heidy Carolina Guerrero Vasquez
- Grupo: [NÚMERO DE GRUPO]
- Programa: Ingenieria multimedia
- Código Fuente: autoría propia
- Curso: Fundamentos de Programación (213022)
- Fase 5 - Evaluación Final POA
- Problema 2: Menú de un restaurante con promoción del 15 %

"""


# función que calcula el precio final de un producto
def calcular_precio_final(precio_base, categoria, categoria_objetivo, umbral):
    if categoria == categoria_objetivo and precio_base > umbral:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base
    return round(precio_final)


# matriz del menú: [nombre, categoría, precio base]
menu = [
    ["Hamburguesa clásica", "Platos fuertes", 22000],
    ["Pizza personal", "Platos fuertes", 28000],
    ["Pasta alfredo", "Platos fuertes", 20000],
    ["Filete de res", "Platos fuertes", 35000],
    ["Ensalada César", "Entradas", 15000],
    ["Limonada natural", "Bebidas", 7000],
    ["Jugo de mora", "Bebidas", 9000],
    ["Brownie con helado", "Postres", 14000],
]

# promoción: categoría objetivo y umbral de precio
categoria_objetivo = "Platos fuertes"
umbral = 20000

print("=== MENÚ DEL RESTAURANTE ===")
print("Promoción: 15 % de descuento en", categoria_objetivo, "con precio base mayor a $", umbral)
print()

productos_con_promocion = 0

# recorrer todos los productos del menú
for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(precio_base, categoria, categoria_objetivo, umbral)

    if precio_final != precio_base:
        productos_con_promocion = productos_con_promocion + 1
        print(nombre, "| Precio base: $", precio_base, "| Precio final: $", precio_final, "(con promoción)")
    else:
        print(nombre, "| Precio base: $", precio_base, "| Precio final: $", precio_final)

print()
print("Productos con promoción:", productos_con_promocion)
