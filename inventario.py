def titulo():
    print("\n=== Sistema de inventario ===\n")
def menu():    
    print("1. Agregar productos")
    print("2. Buscar productos")
    print("3. Modificar stock")
    print("4. Eliminar productos")
    print("5. Mostrar inventario")
    print("0. Salir")
    
def agregar_producto():
   codigo = input("Codigo: ")
   nombre = input("Nombre: ")
   precio = float(input("Precio: "))
   stock = int(input("Stock: "))
   return {
        'codigo': codigo,
        'nombre' : nombre,
        'precio' : precio,
        'stock' : stock                
    }
def mostrar_inventario(inventario):
    if not inventario:
        print("Inventario Vacio")
    else:
        for producto in inventario:
            print("Codigo: ", producto['codigo'])
            print("Nombre: ",producto['nombre'])
            print("Precio: $",producto['precio'])
            print("Stock: ",producto['stock'])
            print("*"*30)

    
inventario = []    
while True:
    titulo()
    menu()
    opcion = int(input("Ingrese Opcion: "))
    if opcion == 1:
        titulo()
        while True:
            print("== nuevo producto ==")
            inventario.append(agregar_producto())
            respuesta = input("Agregar otro producto[s/n]: ")
            if respuesta.upper()=="N":
                break
            else :
                print("-"*30)
    elif opcion == 5:
        titulo()
        mostrar_inventario(inventario)
    elif opcion == 0:
        break