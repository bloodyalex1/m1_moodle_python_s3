# menu principal

from servicios import *
from archivos import *

inventory = []   # Lista donde se almacenará el inventario

# Bucle principal
while True:
    # Menú principal
    print(" === Menu Principal ===\n1. Agregar\n2. Mostrar\n3. Buscar\n4. Actualizar\n5. Eliminar\n6. Estadisticas\n7. Guardar CSV\n8. Cargar CSV\n9. Cerrar sistema\n")

    option = int(input("Ingresa tu opcion: "))

    # 1. Agregar producto
    if option == 1:
        add_item(inventory)

    # 2. Mostrar lista completa
    elif option == 2:
        show_inventory(inventory)

    # 3. Buscar producto por nombre
    elif option == 3:
        name = input("Ingresa el nombre del producto que deseas buscar: ")
        product = search_inventory(inventory, name)
        print(product if product else "Producto no encontrado o no agregado...")

    # 4. Actualizar precio y cantidad
    elif option == 4:
        name = input("Nombre del producto a actualizar: ")
        new_price = float(input("Nuevo precio: "))
        new_amount = int(input("Nueva cantidad: "))
        if update_product(inventory, name, new_price, new_amount):
            print("Datos actualizados")
        else:
            print("Producto no encontrado...")

    # 5. Eliminar producto
    elif option == 5:
        name_delete = input("Ingresa el nombre del articulo a eliminar: ")
        if delete(inventory, name_delete):
            print("Producto eliminado...")
        else:
            print("Producto no existente")

    # 6. Estadísticas
    elif option == 6:
        stats = calculate_statistics(inventory)
        if not stats:
            print("Inventario vacío...")
        else:
            print(f"""
Unidades totales: {stats["Unidades_totales"]}
Valor total: {stats["Valor_total"]:,.0f}
Producto más caro: {stats["Producto_mas_caro"]}
Producto con más stock: {stats["Producto_con_mas_stock"]}
""")

    # 7. Guardar CSV
    elif option == 7:
        path = input("Ruta del archivo CSV: ")
        save_csv(inventory, path)

    # 8. Cargar CSV
    elif option == 8:
        path = input("Ruta del archivo CSV a cargar: ")
        uploader, errors = load_csv(path)

        if uploader is None:
            continue

        print(f"Archivo cargado. Filas erróneas: {errors}")

        decision = input("¿Quieres sobreescribir el inventario actual? (SI/NO): ").lower()
        if decision in ["s", "si"]:
            inventory = uploader
        else:
            for p in uploader:
                existing = search_inventory(inventory, p["name"])
                if existing:
                    existing["amount"] += p["amount"]
                    existing["price"] = p["price"]
                else:
                    inventory.append(p)

        print("Inventario actualizado")

    # 9. Salir
    elif option == 9:
        print("Cerrando sistema...")
        break

    else:
        print("Opción no válida")
