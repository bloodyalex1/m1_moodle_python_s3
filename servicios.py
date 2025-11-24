def add_item(inventory):
    """
    Agrega un nuevo producto al inventario.

    Parámetros:
        inventory (list): Lista donde se agregará el producto.

    Retorno:
        None
    """
    name = input("Nombre del Artículo: ")
    price = float(input("Precio: "))
    amount = int(input("Cantidad: "))

    # Crear diccionario del producto
    inventory_list = {
        "name": name,
        "price": price,
        "amount": amount
    }

    inventory.append(inventory_list)
    print("Producto agregado correctamente.")


def show_inventory(inventory):
    """
    Muestra todos los productos registrados.

    Parámetros:
        inventory (list): Lista del inventario.

    Retorno:
        None
    """
    if not inventory:
        print("No hay artículos en el inventario...")
        return

    # Mostrar cada producto con índice
    for i, item in enumerate(inventory, start=1):
        print(f' {i}) Nombre: {item["name"]} - Precio: ${item["price"]:,.0f} - Cantidad: {item["amount"]}')
    print()


def search_inventory(inventory, name):
    """
    Busca un producto por nombre (ignorando mayúsculas/minúsculas).

    Parámetros:
        inventory (list): Lista del inventario.
        name (str): Nombre del producto a buscar.

    Retorno:
        dict | None: Producto encontrado o None si no existe.
    """
    for p in inventory:
        if p["name"].lower() == name.lower():
            return p
    return None


def update_product(inventory, name, new_price=None, new_amount=None):
    """
    Actualiza el precio o la cantidad de un producto existente.

    Parámetros:
        inventory (list): Lista del inventario.
        name (str): Nombre del artículo a actualizar.
        new_price (float): Nuevo precio.
        new_amount (int): Nueva cantidad.

    Retorno:
        bool: True si se actualizó, False si no se encontró.
    """
    product = search_inventory(inventory, name)

    if product:
        if new_price is not None:
            product["price"] = new_price
        if new_amount is not None:
            product["amount"] = new_amount
        return True

    return False


def delete(inventory, name):
    """
    Elimina un producto del inventario.

    Parámetros:
        inventory (list): Lista del inventario.
        name (str): Nombre del artículo a eliminar.

    Retorno:
        bool: True si se eliminó, False si no existe.
    """
    product = search_inventory(inventory, name)
    if product:
        inventory.remove(product)
        return True
    return False


def calculate_statistics(inventory):
    """
    Calcula estadísticas del inventario.

    Parámetros:
        inventory (list): Lista del inventario.

    Retorno:
        dict | None: Diccionario con estadísticas o None si está vacío.
    """
    if not inventory:
        return None

    total_uni = sum(p["amount"] for p in inventory)
    total_cost = sum(p["price"] * p["amount"] for p in inventory)

    # Producto más caro
    product_hight_cost = max(inventory, key=lambda p: p["price"])

    # Producto con más unidades
    product_hight_stock = max(inventory, key=lambda p: p["amount"])

    return {
        "Unidades_totales": total_uni,
        "Valor_total": total_cost,
        "Producto_mas_caro": product_hight_cost,
        "Producto_con_mas_stock": product_hight_stock
    }
