def titulo(msj):
    print("\n=== Sistema de inventario ===")
    print(msj,"\n")
def menu():    
    print("1. Agregar productos")
    print("2. Buscar productos")
    print("3. Modificar stock")
    print("4. Eliminar productos")
    print("5. Mostrar inventario")
    print("0. Salir")
    
def agregar_producto(inventario):
    codigo = input("Codigo: ")
    if buscar_producto(inventario,codigo) is None:
        nombre = input("Nombre: ")
        while True:
            try:
                precio = float(input("Precio: "))
                break
            except ValueError:
                print("Precio Invalido, solo float!")
                if not respuesta("Deseas continuar con esta entrada[S/N]: "):
                    return None
        while True:
            try:
                stock = int(input("Stock: "))
                break
            except ValueError:
                print("Stock invalido, solo numeros enteros!!")
                if not respuesta("Deseas continuar con esta entrada[S/N]: "):
                    return None
        return {
            'codigo': codigo,
            'nombre' : nombre,
            'precio' : precio,
            'stock' : stock                
                }
    else:
        print("Codigo ya existe")
    
def buscar_producto(inventario,codigoBuscar):
    for producto in inventario:
        if codigoBuscar == producto['codigo']:
            return producto
    return None
                    
def mostrar_producto(producto):
    print(f"Codigo:  {producto['codigo']}")
    print(f"Nombre: {producto['nombre']}")
    print(f"Precio: ${producto['precio']}")
    print(f"Stock: {producto['stock']}")
    print("-"*30)
        
def mostrar_inventario(inventario):
    if not inventario:
        print("Inventario Vacio")
    else:
        for producto in inventario:
            mostrar_producto(producto)
            
def respuesta(mensaje):
    while True:
        continuar = input(mensaje).strip().upper()
        if continuar == "N":
            return False
        elif continuar =="S":
            return True
        else:
            print("Por favor ingresa S o N!!")
        
    
def opcion1(inventario):
    titulo("--Agregar Producto")
    while True:
        print("== nuevo producto ==")
        producto = agregar_producto(inventario)
        if producto is not None:
            inventario.append(producto)
        if not respuesta("Agregar otro producto[S/N]: "):
            break
        else :
            print("-"*30)
            
def opcion2(inventario):
    titulo("--Buscar Producto")
    while True:
        buscarProducto = input("Codigo a buscar: ")
        producto = buscar_producto(inventario,buscarProducto)
        if producto is not None:
            mostrar_producto(producto) 
        else:
            print("Producto no encontrado")  
            print("-"*25)   
        if not respuesta("Buscar otro producto [S/N]: "):
            break
def valida_menu():
    msj="Ingresa tu opcion: "
    while True:
        titulo("")
        menu()
        try:
            op_menu = int(input(msj))
            if 0<= op_menu <=5 :
                return op_menu
            else:
                msj = "Ingresa tu opcion (Recuerda solo numeros [0 a 5]!): "
        except ValueError:
            msj= "Ingresa tu opcion (Recuerda solo numeros [0 a 5]!): "   
            
def modificar_stock(inventario):
    titulo("--Modificar Stock")
    codigo= input("Ingresa codigo del Producto: ")
    producto = buscar_producto(inventario,codigo)
    if producto is not None:
        print("")
        mostrar_producto(producto)
        while True:
            try:
                nuevo_stock = int(input("Nuevo Stock: "))
                break
            except ValueError:
                print("El Valor tiene que ser un numero entero")
        
        producto['stock']=nuevo_stock
        mostrar_producto(producto)
    else:
        print("producto no encontrado..")
        
def eliminar_producto(inventario):
    titulo("--Eliminar Producto")
    codigo= input("Ingresa codigo del Producto: ")
    producto = buscar_producto(inventario,codigo)
    if producto is not None:
        inventario.remove(producto)
        print("Producto eliminado...")
    else:
        print("Producto no encontrado..")
        
        
inventario = []    
while True:
    opcion = valida_menu()
    if opcion == 1:
        opcion1(inventario)
    elif opcion ==2:
        opcion2(inventario)
    elif opcion == 3:
        modificar_stock(inventario)
    elif opcion == 4:
        eliminar_producto(inventario)
    elif opcion == 5:
        titulo("--Mostrar Inventario")
        mostrar_inventario(inventario)
    elif opcion == 0:
        break