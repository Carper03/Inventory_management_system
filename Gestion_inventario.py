#Registro de usuarios
def user(name_user, password):
    usuario = name_user
    contraseña = password
    
    print("Su usuario se ha registrado correctamente")
    return usuario, contraseña

#Opciones menú administrador
def menu_admin():
    print("1: Agregar producto y precio")
    print("2: Modificar precio de producto")
    print("3: Eliminar eliminar producto")
    print("4: Mostrar inventario")
    print("0: Cerrar programa")
    elegir_opcion=int(input("elegir opcion: "))
    
    return elegir_opcion

#agregar producto    
def agregar(productos):
    while True:
        producto=str(input("nombre del producto a agregar: "))
        for i in productos:
            if producto == i[0]:
                print("El producto ya se encuentra en inventario.")
                break
        else:
            precio=int(input("Precio de producto que agregó: "))
            productos.append([producto, precio])
        
        salir=str(input("Deseas agregar otro producto? s/n"))
        if salir == "n":
            break

#modificar precios de productos
def modificar(modificacion):
    print(modificacion)
    
    while True:
        producto=str(input("Producto que desea modificar: "))    
        for i in modificacion:
            if producto == i[0]:
                nuevo_precio=int(input("nuevo precio de producto: "))
                i[1] = nuevo_precio
                print("Producto modificado correctamente.")
                break
        else:
            print("Producto no dsponible en inventario.")
        
        salir=str(input("Deseas modificar otro producto? s/n"))
        if salir == "n":
            break

def eliminar(eliminacion):
    print(eliminacion)
    
    while True:
        ask=str(input("Producto que desea eliminar: "))
        for i in eliminacion:
            if ask == i[0]:
                eliminacion.remove(i)
                print("producto eliminado correctamente")
                break
        else:
            print("Producto no disponible en inventario")

        salir=str(input("Deseas eliminar otro producto? s/n"))
        if salir == "n":
            break

def inventario (productos):
    print("=====LISTA DE INVENTARIO=====")
    for i in productos:
        print(f"Producto: {i[0]} | Precio: {i[1]}")

base_datos_productos=[]
users=[]

#bucle menú
while True:
    print("                                 (BIENVENIDO A SU GESTOR DE INVENTARIO)                                  ")
    
    print("1: Registrar usuario")
    print("2: Iniciar sesion")
    print("0: Cerrar el programa")
    elegir_opcion = int(input("Digite opcion que desea usar: "))

    #Registro de usuarios.
    if elegir_opcion == 1:
        user_regis = str(input("Nombre de usuario para registrar: "))

        pass_regis = str(input("Contraseña para registrar: "))  
        
        usuario, contraseña = user(user_regis, pass_regis)
        users.append([usuario,contraseña])
        
    #Validar el inicio de sesión.    
    elif elegir_opcion == 2:
        while True:
            valida_usuario=str(input("Digite Usuario: "))
            valida_contraseña=str(input("Digite Contraseña: "))
            for i in users:
                if [valida_usuario,valida_contraseña] == i:
                    print(f"                               BIENVENIDO {valida_usuario}                                  ")
                    
                    while True:
                        opcion_menu=menu_admin()
                        if opcion_menu == 1:
                            agregar(base_datos_productos)
                        
                    
                        elif opcion_menu == 2:
                            modificar(base_datos_productos)
                        
                    
                        elif opcion_menu == 3:
                            eliminar(base_datos_productos)

                        elif opcion_menu == 4:
                            inventario(base_datos_productos)
                        
                        elif opcion_menu == 0:
                            exit()
                        
                        else:
                            print("Opcion no valida")
            else:
                print("Usuario o contraseña Incorrectos")        
           
    
    
    
    #Validar una entrada que no exista.
    elif elegir_opcion not in [0,1,2]:
        print("Opcion no valida")
    
    #Finaliza el programa
    else:
        print("                                          PROGRAMA FINALIZADO                                        ")
        break