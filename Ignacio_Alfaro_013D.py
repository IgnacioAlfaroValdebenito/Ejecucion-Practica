# Ignacio Alfaro 

# Diccionarios Principales
recorridos = {
    'R001': ['Santiago', 'Valparaiso', 120, 'normal', 'dia', True],
    'R002': ['Santiago', 'Concepcion', 500, 'cama', 'noche', True],
    'R003': ['La Serena ', 'Coquimbo', 15, 'normal', 'dia', False],
    'R004': ['Temuco', 'Valdivia', 165, 'semi-cama', 'dia', True],
    'R005': ['Iquique', 'Arica', 310, 'cama', 'noche', False],
    'R006': ['Santiago', 'Rancagua', 90, 'normal', 'dia', True],
}

venta = {
    'R001': [7990, 20],
    'R002': [25990, 0],
    'R003': [1990, 35],
    'R004': [12990, 8],
    'R005': [18990, 3],
    'R006': [4990, 12],
}

def mostrar_menu():
    print('\n================ MENU PRINCIPAL ================')
    print('1. Asientos por ciudad de origen.')
    print('2. Busqueda de recorridos por rango de precio.')
    print('3. Actualizar precio por recorrido.')
    print('4. Agregar recorrido.')
    print('5. Eliminar recorrido.')
    print('6. Salir.')
    print('================================================')

def asientos_origen():
    nombre_ciudad = input('Ingrese ciudad de origen a consultar: ').strip().lower()
    encontrado = False
    
    print(f"\nResultados para origen '{nombre_ciudad.capitalize()}':")
    for codigo, datos in recorridos.items():
        origen_recorrido = datos[0].strip().lower()
        
        if origen_recorrido == nombre_ciudad:
            encontrado = True
            if codigo in venta:
                asientos_disp = venta[codigo][1]
                destino = datos[1]
                print(f"- Recorrido {codigo} hacia {destino}: {asientos_disp} asientos disponibles.")
            else:
                print(f"- Recorrido {codigo}: No registra datos de ventas.")
                
    if not encontrado:
        print("No se encontraron recorridos con esa ciudad de origen.")

def busqueda_precio():
    print("Por favor, ingrese los precios solo en valores enteros.")
    try:
        precio_min = int(input('Ingrese precio minimo: '))
        precio_max = int(input('Ingrese precio maximo: '))
    except ValueError:
        print("Error: Los precios deben ser números enteros.")
        return

    lista_resultados = []
    
    for codigo, datos_venta in venta.items():
        precio_actual = datos_venta[0]
        
        if precio_min <= precio_actual <= precio_max:
            if codigo in recorridos:
                origen = recorridos[codigo][0]
                destino = recorridos[codigo][1]
                lista_resultados.append(f"{origen} a {destino} (Código: {codigo}) - Precio: ${precio_actual}")

    if lista_resultados:
        lista_resultados.sort()
        print("\nRecorridos encontrados en ese rango de precio:")
        for r in lista_resultados:
            print(f"- {r}")
    else:
        print("No hay recorrido con esas condiciones.")

def buscar_codigos():
    while True:
        codigo_recorrido = input('Ingrese codigo del recorrido: ').strip().upper()
        
        if codigo_recorrido in venta:
            try:
                nuevo_precio = int(input(f'Ingrese el nuevo precio para {codigo_recorrido}: '))
                venta[codigo_recorrido][0] = nuevo_precio
                print(f"¡Precio actualizado con éxito! Nuevo precio de {codigo_recorrido}: ${nuevo_precio}")
            except ValueError:
                print("Error: El precio debe ser un número entero.")
        else:
            print("El codigo de recorrido no existe en el sistema.")
            
        repetir = input('¿Desea actualizar otro precio? (s/n): ').strip().lower()
        if repetir != 's':
            break

def validar_codigo(codigo):
    if not codigo or str(codigo).isspace():
        return False
    if codigo in recorridos: 
        return False
    return True

def validar_origen_destino(texto):
    return bool(texto and not str(texto).isspace())

def validar_distancia(distancia):
    try:
        valor = float(distancia)
        return valor > 0
    except ValueError:
        return False

def validar_tipo_bus(tipo_bus):
    opciones = ["cama", "normal", "semi-cama", "semi cama"]
    return tipo_bus.strip().lower() in opciones

def ejecutar_opcion_agregar():
    print("\n--- REGISTRO DE NUEVO RECORRIDO ---")

    codigo = input("Ingrese código del recorrido (Ej: R007): ").strip().upper()
    origen = input("Ingrese ciudad de origen: ").strip()
    destino = input("Ingrese ciudad de destino: ").strip()
    distancia = input("Ingrese distancia (en km): ").strip()
    tipo_bus = input("Ingrese tipo de bus (cama, normal, semi-cama): ").strip()

    if not validar_codigo(codigo):
        print("Error: Código inválido o ya registrado.")
        return
    if not validar_origen_destino(origen) or not validar_origen_destino(destino):
        print("Error: El origen/destino no pueden estar vacíos.")
        return
    if not validar_distancia(distancia):
        print("Error: La distancia debe ser un número mayor a 0.")
        return
    if not validar_tipo_bus(tipo_bus):
        print("Error: Tipo de bus inválido.")
        return


    recorridos[codigo] = [origen, destino, int(float(distancia)), tipo_bus.lower(), 'dia', True]
    
    venta[codigo] = [0, 40] 
    
    print(f"¡Recorrido {codigo} registrado exitosamente en el sistema!")

def eliminar_recorrido():
    print("\n--- ELIMINAR RECORRIDO ---")
    codigo = input("Ingrese el código del recorrido a eliminar: ").strip().upper()
    
    if codigo in recorridos:
        del recorridos[codigo]
        if codigo in venta:
            del venta[codigo]
        print(f"¡El recorrido {codigo} ha sido eliminado con éxito!")
    else:
        print("Error: El código de recorrido no existe.")


while True:
    mostrar_menu()
    op = input('Seleccione una opcion (1-6): ').strip()

    if op == '1':
        asientos_origen()
    elif op == '2': 
        busqueda_precio()
    elif op == '3':
        buscar_codigos()
    elif op == '4':
        ejecutar_opcion_agregar()
    elif op == '5':
        eliminar_recorrido()
    elif op == '6': 
        print('Programa finalizado.')
        break
    else:
        print('Ingrese una opción válida (1-6).')
