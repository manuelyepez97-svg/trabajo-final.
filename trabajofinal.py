# Matriz de artículos
#manuel yepes
#curso: fundmentos de progrmacion
#strock
#codigo propio
articulos = [
    ["A001", "Arroz", 10, 20],
    ["A002", "Aceite", 25, 15],
    ["A003", "Azúcar", 5, 18],
    ["A004", "Café", 30, 25],
    ["A005", "Leche", 8, 12]
]

# Función para calcular la cantidad a pedir

def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0
# Mostrar lista de pedidos
print("LISTA DE PEDIDOS")
print("------------------")
for articulo in articulos:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)
    print("Artículo:", nombre)
    print("Cantidad a pedir:", cantidad_pedir)
    print("------------------")
