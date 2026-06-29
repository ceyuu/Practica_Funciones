envios = []

def mostrar_menu():
    print("⊹₊˚‧︵‿₊୨ MENU ୧₊‿︵‧˚₊⊹")
    print("1. Registrar envío")
    print("2. Buscar un envío")
    print("3. Actualizar estado del envío")
    print("4. Aplicar promoción a envíos")
    print("5. Informe general")
    print("6. Eliminar un envío")
    print("7. salir")

def validar_opcion(valor):
    try:
        opc = int(valor)
        if opc<1 or opc>7:
            print("Error, debe ingresar una e las opciones (1-7)")
            return -1
        return opc
    except:
        print("Debe ingresar un número")
        return -1
    
def validar_codigo_envio(valor:str,lista):
    if len(valor.strip()) != 6 or " " in valor:
        return False, "Error, debe contener 6 carácteres exactamente y no puede contenes espacios"
    elif valor[0].upper() != "E":
        return False, "Error, el código debe comenzar con la letra 'E'"
    if valor in lista:
        return False, "Error, código ya registrado"
    return True, ""

def validar_cliente(valor):
    if len(valor.strip())<5 or len(valor.strip())>40:
        return False, "Error, debe contener entre 5 y 40 carácteres"
    for caracter in valor:
        if caracter.isdigit():
            return False, "Error, solo puede contener letras y números"
    return True, ""

def validar_destino(valor):
    if valor.title() not in ('Santiago', 'Valparaíso', 'Concepción', 'la Serena', 'Puerto Montt', 'Antofagasta'):
        return False, "Error, destino no válido"
    return True, ""

def validar_peso(valor):
    try:
        peso = float(valor)
        if peso<=0 or peso>80:
            return -1, "Error, debe ingresar un peso entre 1 y 80"
        return peso, ""
    except:
        return -1, "Debe ingresar un número"
    
def validar_tipo_envio(valor):
    valor = valor.title()
    if valor not in ('Normal', 'Express', 'Prioritario'):
        return False, "Error, debe ser 'Normal', 'Express' o 'Prioritario'"
    return valor, ""

def validar_seguro(valor):
    valor = valor.title()
    if valor not in ('Si', 'No'):
        return False, "Debe ingresar 'Si' o 'No'"
    return valor, ""

def calculo_valor_envio(seguro, tipo):
    if tipo == "Normal":
        valor_envio = 2000
        if seguro == 'Si':
            valor_envio += valor_envio*0.15
            return valor_envio
        else:
            return valor_envio
    elif tipo == "Express":
        valor_envio = 3500
        if seguro == 'Si':
            valor_envio += valor_envio*0.15
            return valor_envio
        else:
            return valor_envio
    else:
        valor_envio = 5000
        if seguro == 'Si':
            valor_envio += valor_envio*0.15
            return valor_envio
        else:
            return valor_envio

def calculo_dias_estimados(tipo):
    if tipo == 'Normal':
        dias_estimados = 7
        return dias_estimados
    elif tipo == 'Express':
        dias_estimados = 3
        return dias_estimados
    else:
        dias_estimados = 1
        return dias_estimados


# registro
def registro_envio(lista):
        while True:
            codigo_envio  = input("Ingrese codigo de envio: ")
            validacion, mensajito = validar_codigo_envio(codigo_envio,lista)
            if validacion:
                break
            print(mensajito)

        while True:
            cliente = input("Ingrese nombre del cliente: ")
            validacion, mensajito = validar_cliente(cliente)
            if validacion:
                break
            print(mensajito)

        while True:
            destino = input("Ingrese destino: ")
            validacion, mensajito = validar_destino(destino)
            if validacion:
                break
            print(mensajito)

        while True:
            peso, mensajito = validar_peso(input("Ingrese peso del paquete: "))
            if peso != -1:
                break
            print(mensajito)

        while True:
            tipo_envio = input("Ingrese tipo de envio: ")
            validacion, mensajito = validar_tipo_envio(tipo_envio)
            if validacion:
                tipo_envio = validacion
                break
            print(mensajito)

        while True:
            seguro = input("¿Tiene seguro? (Si/No): ")
            validacion, mensajito = validar_seguro(seguro)
            if validacion != False:
                seguro = validacion
                break
            print(mensajito)
        
        valor_envio = calculo_valor_envio(seguro, tipo_envio)
        dias_estimados = calculo_dias_estimados(tipo_envio)

        envio = {
            "codigo_envio" :   codigo_envio,
            "cliente" :        cliente,
            "destino" :        destino,
            "peso" :           peso,
            "tipo_envio" :     tipo_envio,
            "valor_envio" :    valor_envio,
            "estado" :         'Pendiente',
            "seguro" :         seguro,
            "dias_estimados" : dias_estimados
        }

        lista.append(envio)
        print("Envío registrado exitosamente")

def el_busquedas(valor, lista):
    if not lista:
        return -1, "No hay registros"
    for posicion, envio in enumerate(lista):
        if envio["codigo_envio"] == valor:
            return posicion, ""
    return -1, "Envio no encontrado"

def actualizar_estado(posicion, lista):
    if lista[posicion]["estado"] == "Entregado":
        print("El paquete ya fue entregado, no se puede modificar")
        return
    
    if lista[posicion]["estado"] == "Pendiente":
        lista[posicion]["estado"] = "En tránsito"
        print(f"Estado del envío {lista[posicion]['codigo_envio']} actualizado")
        print("Estado actual: 'En tránsito'")

    elif lista[posicion]["estado"] == "En tránsito":
        lista[posicion]["estado"] = "Entregado"
        print(f"Estado del envío {lista[posicion]['codigo_envio']} actualizado")
        print("Estado actual: 'Entregado'")

def aplicacion_descuento_envios(lista):
    if not lista:
        print("No hay registros aún")
        return
    
    contador=0
    acum = 0
    for envio in lista:
        if envio["peso"] > 20 and envio["seguro"] == 'No':
            descuento = int(envio["valor_envio"] * 0.1)
            envio["valor_envio"] -= descuento
            contador += 1
            acum += descuento
    if contador == 0:
        print("No se encontraron envíos que cumplan con las condiciones para el descuento")
        return
    print(" Promociones aplicadas correctamente")
    print("Cantidad de envíos modificados: ",contador)
    print("Monto total descontado: ",acum)

def informe_general(lista):
    if not lista:
        print("No hay registros aún")
        return
    pendiente, transito, entregado = cant_envios_estado(lista)
    peso = peso_promedio(lista)
    normal, express, prioritario = cant_envios_tipos(lista)
    recaudado = total_recaudado(lista)
    posicion, mayor_valor = envio_mayor_valor(lista)

    print(f"Total de envíos registrados: {len(lista)}")
    print()
    print("=== Cantidad de envíos por estado ===")
    print("Estado pendiente: ",pendiente)
    print("Estado en tránsito: ",transito)
    print("Estado Entregado: ",entregado)
    print()
    print("=== PESO PROMEDIO DE TODOS LOS ENVÍOS ===")
    print("Peso promedio: ",peso)
    print()
    print("=== CANTIDAD DE ENVIOS POR TIPO ===")
    print("Tipo Normal: ",normal)
    print("Tipo Express: ",express)
    print("Tipo Prioritario: ",prioritario)
    print("=== TOTAL RECAUDADO ===")
    print("Total recaudado: ", recaudado)
    print("=== ENVÍO CON MAYOR VALOR ===")
    print(f"El envío con mayor valor fue el envío de la posición: {posicion} con un envío de {mayor_valor}")
    print()

def cant_envios_estado(lista):
    estado_pendiente = 0
    estado_transito = 0
    estado_entregado = 0
    for envio in lista:
        if envio["estado"] == 'Pendiente':
            estado_pendiente +=1
        elif envio["estado"] == 'En tránsito':
            estado_transito +=1
        elif envio["estado"] == 'Entregado':
            estado_entregado +=1
    return estado_pendiente, estado_pendiente, estado_entregado

def peso_promedio(lista):
    acum = 0
    contador = 0
    for envio in lista:
        acum += envio["peso"]
        contador +=1
    promedio = acum/contador
    return promedio
        
def cant_envios_tipos(lista):
    cont_normal = 0
    cont_express = 0
    cont_prioritario = 0
    for envio in lista:
        if envio["tipo_envio"] == 'Normal':
            cont_normal += 1
        elif envio["tipo_envio"] == 'Express':
            cont_express += 1
        elif envio["tipo_envio"] == 'Prioritario':
            cont_prioritario += 1
    return cont_normal, cont_express, cont_prioritario

def total_recaudado(lista):
    acum = 0
    for envio in lista:
        acum += envio["valor_envio"]
    return acum

def envio_mayor_valor(lista):
    mayor_valor = lista[0]["valor_envio"]
    for posicion, envio in lista:
        if envio[posicion]["valor_envio"] > mayor_valor:
            mayor_valor = envio[posicion]["valor_envio"]
    return posicion, mayor_valor

def eliminar_envio(posicion,lista):
    if lista[posicion]["estado"] == 'En tránsito' or lista[posicion]["estado"] == 'Entregado':
        print("Envío no puede eliminarse debido a su estado (En tránsito o Entregado)")
    else:
        lista.pop[posicion]
        print("Envío eliminado correctamente")

while True:
    mostrar_menu()
    opc = validar_opcion(input("Ingrese una opción (1-7): "))
    if opc == -1:
        continue
    if opc == 1:
        registro_envio(envios)
    elif opc == 2:
        posicion, mensajito = el_busquedas(input("Ingrese el código del envío: "), envios)
        if posicion != -1:
            print("Codigo: "         ,envios[posicion]["codigo_envio"])
            print("Cliente: "        ,envios[posicion]["cliente"])
            print("Destino: "        ,envios[posicion]["destino"])
            print("Peso: "           ,envios[posicion]["peso"])
            print("Tipo de envío: "  ,envios[posicion]["tipo_envio"])
            print("Valor envío: ")   ,envios[posicion]["valor_envio"]
            print("Estado: "         ,envios[posicion]["estado"])
            print("Seguro: "         ,envios[posicion]["seguro"])
            print("Dias estimados: " ,envios[posicion]["dias_estimados"])
        print(mensajito)
    elif opc == 3:
        posicion, mensajito = el_busquedas("Ingrese el código del envío: ", envios)
        if posicion != -1:
            actualizar_estado(posicion, envios)
        print(mensajito)
    elif opc == 4:
        aplicacion_descuento_envios(envios)
    elif opc == 5:
        informe_general(envios)
    elif opc == 6:
        posicion, mensajito = el_busquedas("Ingrese el código del envío: ", envios)
        if posicion != -1:
            eliminar_envio(posicion, envios)
        print(mensajito)
    else:
        print("Se despide en polaco")
        break