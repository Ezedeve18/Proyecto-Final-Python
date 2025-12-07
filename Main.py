from utils.Helpers import *
from utils import Db_manager
import sys

def mostrar_tabla(productos):
    if not productos:
        print("No se encontraron productos")
        return
    
    print(f"{'ID':<5} {'NOMBRE':<20} {'CATEGORIA':<15} {'PRECIO':<10} {'CANTIDAD':<10}")
    print("-" * 65)
    for prod in productos:
        print(f"{prod[0]:<5} {prod[1][:18]:<20} {prod[5][:13]:<15} ${prod[4]:<9.2f} {prod[3]:<10}")
    print("-" * 65)    

def menu_registrar():
    mostrar_titulo("Registrar nuevo producto")
    nombre = validar_input_string("Ingresa el nombre del producto: ")
    desc = input("Ingresa la descripcion (opcional):").strip() 
    categ = validar_input_string("Ingresa la categoria: ")
    cantidad = validar_input_int("Cantidad inicial: ")
    precio = validar_input_float("Precio unitario: ")

    if Db_manager.registrar_producto(nombre,desc,categ,cantidad,precio):
        mostrar_correcto("Producto registrado exitosamente")

def menu_mostrar():
    mostrar_titulo("Listado de productos")
    productos = Db_manager.obtener_producto()
    mostrar_tabla(productos)

def menu_actualizar():
    mostrar_titulo("Actualizar producto")
    menu_mostrar()
    id_prod = validar_input_int("Ingrese el Id del producto que quiera cambiar: ")
    lista_producto = Db_manager.buscar_producto_id(id_prod)
    if not lista_producto:
        mostrar_error("Producto no encontrado")
        return
    producto_actual = lista_producto[0]
    print(f"Editando: {producto_actual[1]}")
    print("Deja vacio el campo que no quiere modificar")

    nuevo_nombre = input(f"Nombre [{producto_actual[1]}]: ").strip() or producto_actual[1]
    nuevo_desc = input(f"Descripcion [{producto_actual[2]}]: ").strip() or producto_actual[2]
    nuevo_cat = input(f"Categoria [{producto_actual[5]}]: ").strip() or producto_actual[5]
    cant_str = input(f"Cantidad [{producto_actual[3]}]: ").strip() 
    nueva_cant = int(cant_str) if cant_str.isdigit() else producto_actual[3]
    precio_str = input(f"Precio[{producto_actual[4]}]: ").strip()
    nuevo_precio = float(precio_str) if precio_str else producto_actual[4]

    if Db_manager.actualizar_producto(id_prod,nuevo_nombre,nuevo_desc,nueva_cant,nuevo_precio,nuevo_cat):
        mostrar_correcto("Producto actualizado correctamente")
    else:
        mostrar_error("Error al actualizar.")

def menu_eliminar():
    mostrar_titulo("Eliminar producto")
    menu_mostrar()

    id_prod = validar_input_int("ID del producto a eliminar")

    confirm = input(f"¿Seguro que desea eliminar el ID {id_prod}? (S/N): ").lower()
    if confirm == 's':
        if Db_manager.eliminar_producto(id_prod):
            mostrar_correcto("Producto eliminado correctamente.")
        else:
            mostrar_error("No se encontro el ID.")

def menu_buscar():
    mostrar_titulo("Busqueda de producto")
    print("1. Buscar por ID")
    print("2. Buscar por Nombre o Categoria")
    opcion = input("Opcion: ")

    if opcion == "1":
        id_prod = validar_input_int("ID")
        res = Db_manager.buscar_producto_id(id_prod)
        if res:
            mostrar_tabla(res)
        else:
            mostrar_error("No encontrado.")
    elif opcion == "2":
        termino = validar_input_string("Termino de busqueda")
        res = Db_manager.buscar_producto_texto(termino)
        mostrar_tabla(res)
    else:
        mostrar_error("Opcion incorrecta.")

def menu_reporte():
    mostrar_titulo("Reporte de Bajo Stock")
    limite = validar_input_int("Ingrese el limite de cantidad para el reporte")
    res = Db_manager.reporte_bajo_stock(limite)
    if res:
        mostrar_correcto(f"Se encontraron {len(res)} productos con stock <={limite}")
        mostrar_tabla(res)
    else:
        mostrar_correcto("Todos los productos superan el limite de stock.")

def main():
    Db_manager.iniciar_db()
       
    while True:

        print("\n" + "="*30)
        print("   GESTION DE INVENTARIO")
        print("="*30)
        print("1. Registrar Producto")
        print("2. Mostrar todo")
        print("3. Actualizar Producto")
        print("4. Eliminar Producto")
        print("5. Buscar Producto")
        print("6. Reporte Bajo Stock") 
        print("7. Salir") 

        opcion = input("\nSeleccione una opción: ")

        if opcion == '1':
            menu_registrar()
        elif opcion == '2':
            menu_mostrar()
        elif opcion == '3':
            menu_actualizar()
        elif opcion == '4':
            menu_eliminar()
        elif opcion == '5':
            menu_buscar()
        elif opcion == '6':
            menu_reporte()
        elif opcion == '7':
            print("Saliendo del sistema...")
            sys.exit()
        else:
            mostrar_error("Opcion no valida, intente nuevamente.")

if __name__ == "__main__":
    main()                                    

