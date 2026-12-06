# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia (UNAD)
Curso: Fundamentos de Programación (213022) - Grupo 213022_561
Fase 5 - Evaluación Final POA
Problema 2: Promoción en el menú de un restaurante

Estudiante: Robier Stiven Vargas Ortiz
Tutor: José Gerli Lara Anaya

Descripción:
    Un restaurante gestiona su menú en una matriz con el formato
    [Nombre del producto, Categoría, Precio base]. El programa aplica un
    descuento del 15 % a los productos que pertenecen a la categoría
    objetivo Y cuyo precio base es mayor que un umbral establecido.
    Si no se cumplen ambas condiciones, se mantiene el precio base.
"""

# ---------------------------------------------------------------------------
# CONSTANTES DE LA REGLA DE NEGOCIO
# ---------------------------------------------------------------------------
CATEGORIA_OBJETIVO = "Plato fuerte"   # Categoría definida previamente
UMBRAL_PRECIO = 20000                 # Precio base mínimo (exclusivo), en COP
PORCENTAJE_DESCUENTO = 0.15           # 15 % de descuento

# ---------------------------------------------------------------------------
# MATRIZ DEL MENÚ: [Nombre del producto, Categoría, Precio base]
# ---------------------------------------------------------------------------
menu = [
    ["Bandeja paisa",       "Plato fuerte", 38000],
    ["Sancocho de gallina", "Plato fuerte", 32000],
    ["Arroz con pollo",     "Plato fuerte", 20000],
    ["Pechuga a la plancha", "Plato fuerte", 19000],
    ["Ensalada de la casa", "Entrada",      14000],
    ["Empanadas x3",        "Entrada",       9000],
    ["Limonada de coco",    "Bebida",        8500],
    ["Jugo natural",        "Bebida",        7000],
    ["Tres leches",         "Postre",       12000],
]


# ---------------------------------------------------------------------------
# MÓDULO (FUNCIÓN): cálculo del precio final de un producto
# ---------------------------------------------------------------------------
def calcular_precio_final(categoria, precio_base):
    """Retorna el precio final de un producto.

    Parámetros:
        categoria   (str):   categoría a la que pertenece el producto.
        precio_base (float): precio base del producto.

    Regla de negocio:
        Si categoria == CATEGORIA_OBJETIVO y precio_base > UMBRAL_PRECIO,
        se aplica el 15 % de descuento; de lo contrario, se mantiene el
        precio base.
    """
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        precio_final = precio_base * (1 - PORCENTAJE_DESCUENTO)
    else:
        precio_final = precio_base
    return round(precio_final, 2)


def formatear_pesos(valor):
    """Devuelve el valor con formato de pesos colombianos: $38.000"""
    return "$" + f"{valor:,.0f}".replace(",", ".")


# ---------------------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------------------
def main():
    print("=" * 74)
    print("RESTAURANTE - REPORTE DE PRECIOS CON PROMOCIÓN")
    print(f"Promoción: {int(PORCENTAJE_DESCUENTO * 100)} % de descuento en "
          f"'{CATEGORIA_OBJETIVO}' con precio base mayor a "
          f"{formatear_pesos(UMBRAL_PRECIO)}")
    print("=" * 74)
    print(f"{'Producto':<24}{'Precio base':>14}{'Precio final':>16}   Promoción")
    print("-" * 74)

    total_base = 0
    total_final = 0

    for producto in menu:                      # Estructura repetitiva
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(categoria, precio_base)

        if precio_final < precio_base:         # Estructura condicional
            estado = "Sí (-15 %)"
        else:
            estado = "No"

        total_base += precio_base
        total_final += precio_final

        print(f"{nombre:<24}{formatear_pesos(precio_base):>14}"
              f"{formatear_pesos(precio_final):>16}   {estado}")

    print("-" * 74)
    print(f"{'TOTAL DEL MENÚ':<24}{formatear_pesos(total_base):>14}"
          f"{formatear_pesos(total_final):>16}")
    print(f"Ahorro total por promoción: "
          f"{formatear_pesos(total_base - total_final)}")
    print("=" * 74)


if __name__ == "__main__":
    main()
