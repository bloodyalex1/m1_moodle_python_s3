import csv

def save_csv(inventory, path, include_header=True):
    """
    Guarda el inventario en un archivo CSV.

    Parámetros:
        inventory (list): Lista de diccionarios con los productos.
        path (str): Ruta donde se guardará el archivo CSV.
        include_header (bool): Si True, escribe el encabezado.

    Retorno:
        None: Solo imprime mensajes informativos.
    """
    if not inventory:
        print("No hay artículos para guardar...")
        return

    try:
        # Abre el archivo en modo escritura
        with open(path, "w", newline="", encoding="utf-8") as fl:
            writer = csv.writer(fl)

            # Escribe encabezado si corresponde
            if include_header:
                writer.writerow(["name", "price", "amount"])

            # Escribe cada artículo del inventario
            for item in inventory:
                writer.writerow([item["name"], item["price"], item["amount"]])

        print(f"Inventario guardado exitosamente en {path}")

    except PermissionError:
        print("No tienes permisos para guardar.")
    except Exception as e:
        print(f"Error inesperado: {e}")


def load_csv(path):
    """
    Carga datos desde un archivo CSV y los convierte en inventario.

    Parámetros:
        path (str): Ruta del archivo CSV a leer.

    Retorno:
        tuple:
            - list | None: Lista cargada o None si hubo error.
            - int: Cantidad de filas con errores.
    """
    inventory_loaded = []
    errors = 0

    try:
        # Abre el archivo para lectura
        with open(path, "r", encoding="utf-8") as fl:
            reader = csv.reader(fl)

            # Leer encabezado
            try:
                header = next(reader)
            except StopIteration:
                print("El archivo CSV está vacío...")
                return None, 0

            # Validar encabezado correcto
            if header != ["name", "price", "amount"]:
                print("Error: El encabezado del CSV no es válido.")
                return None, 0

            # Procesar filas
            for row in reader:
                if len(row) != 3:
                    errors += 1
                    continue

                name, price, amount = row

                try:
                    price = float(price)
                    amount = int(amount)

                    # Validaciones
                    if price < 0 or amount < 0:
                        errors += 1
                        continue

                    # Agregar producto cargado
                    inventory_loaded.append({
                        "name": name,
                        "price": price,
                        "amount": amount
                    })

                except ValueError:
                    errors += 1

        return inventory_loaded, errors

    except FileNotFoundError:
        print("El archivo no existe...")
        return None, 0
    except UnicodeDecodeError:
        print("Error al leer el archivo.")
        return None, 0
    except Exception as e:
        print(f"Error inesperado: {e}")
        return None, 0
