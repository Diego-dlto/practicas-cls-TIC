#programa de venta/renta de DVD´S

print("----/VENTA/RENTA DE DVDs/----")

DVDs=[]
carcompr=[]
opmenu=0
subtotal=0
while opmenu != 8:
    #requisito 1 menu de opciones
    print("-/-/-/-/-/-/-/-/-/-/-/-/-/-/-/-/-/-/-/-/-")
    print("Menu de opciones")
    print("1. Reguistrar algun DVD") 
    print("2. Eliminar algun DVD")
    print("3. Mostrar todos los DVDs registrados")
    print("4. Buscar un DVD para agregar a la lista de compra")
    print("5. Buscar un DVD para rentarlo")
    print("6. devolver DVD rentado")
    print("7. finalizar la compra")
    print("8. salir del programa")
    print("-/-/-/-/-/-/-/-/-/-/-/-/-/-/-/-/-/-/-/-/-")
    opmenu=int(input("Ingrese una opcion: "))
    nombrDvd=0
    precioDvd=0
    cantDvd=0
    registrado=False
    elimCod=0
    compsino=0
    encontrado=False
    #aqui se cumple el reqisito 3
    if opmenu == 1:
        print("--/registrar un dvd/--")
        nombrDvd=input("Ingrese el nombre del DVD: ")
        precioDvd=float(input("Ingrese el precio del DVD: "))
        cantDvd=int(input("Ingrese la cantidad de DVD´S que se agregaran: "))
        codDvd=int(input("Ingrese el codigo del DVD: "))

        for dvd in DVDs:
            if dvd["codigo"]==codDvd:
                dvd["cantidad"]= dvd["cantidad"] + cantDvd
                registrado=True
                break

        if registrado==False:
            DVDs.append({
                "nombre": nombrDvd,
                "precio": precioDvd,
                "cantidad": cantDvd,
                "codigo": codDvd,
                "rentado":False
            })
            registrado=True

        if registrado==True:
            print("DVD registrado con exito")

    #aqui se cumple el requisito 4 
    elif opmenu== 2:
        print("--/Eliminar un dvd/--")
        if len(DVDs)== 0:
            print("no hay DVD´S registrados")
        else:
            elimCod=int(input("Ingrese el codigo del DVD que desea eliminar: "))
            eliminado=False
            for dvd in DVDs:
                if dvd["codigo"]==elimCod:
                    DVDs.remove(dvd)
                    eliminado=True
                    break
                    
            if eliminado==True:
                print("DVD eliminado del registro con exito")
            else:
                print("el DVD no se encuntra en el registro")

    #Aqui se cumple el requisito 5 
    elif opmenu== 3:
        print("--/Mostrar todos los dvds registrados/--")
        if len(DVDs)==0:
            print("No hay DVDs registrados para motrar :(")

        else:
            for dvd in DVDs:
                for clave, valor in dvd.items():
                    print(clave, ":", valor)
                print("/----------------------/")
                
    #Aqui se cumple el requisito 6
    elif opmenu== 4:
        print("--/Buscar un DVD para agregar a la lista de compra/--")
        if len(DVDs)==0:
            print("no hay DVDs registrados :(")

        else:
            codBuscar=int(input("Ingrese el codigo del DVD que desea buscar: "))
            for dvd in DVDs:
                #aqui se cumple el requisito 7
                if dvd["codigo"]==codBuscar:
                    for clave, valor in dvd.items():
                        print(clave, ":", valor)
                    cantComp=int(input("Ingrese la cantidad que va a comprar: "))
                    if cantComp<=dvd["cantidad"] and cantComp > 0:
                        dvd["cantidad"]= dvd["cantidad"] - cantComp
                        subtotal+=dvd["precio"] * cantComp
                        carcompr.append({
                            "nombre":dvd["nombre"],
                            "cantidad":cantComp
                        })
                        print("El subtotal es: ", subtotal)
                        print("DVD agregado a la lista de compra")
                        break
                    else:
                        print("la cantidd ingresada es superior a la disponible")
                        break
            else:
                print("El codigo ingresado no se encuentra en el registro")

    #Aqui se cumple una parte del requisito 10
    elif opmenu== 5:
        print("--/Rentar un dvd/--")
        if len(DVDs)==0:
            print("No hay DVDs en el registro")

        else:
            codBuscar=int(input("Ingrese el codigo del dvd que busca: "))
            for dvd in DVDs:
                if codBuscar==dvd["codigo"]:
                    encontrado=True
                    if dvd["cantidad"]>0:
                        dvd["cantidad"]= dvd["cantidad"]-1
                        dvd["rentado"]=True
                        print("DVD rentado con exito devolver en 2 semanas")
                    else:
                        print("no hay dvds disponibles para rentar") 
                    break
            if encontrado == False:
                print("el codigo no se encuentra en el registro")

    #Aqui se cumple otra parte del requisito 10
    elif opmenu== 6:
        print("--/devolver un DVD rentado/--")
        if len(DVDs)==0:
            print("no hay dvds en el registro")

        else:
            codBuscar=int(input("Ingrese el codigo del DVD que va a devolver: "))
            for dvd in DVDs:
                if dvd["codigo"]==codBuscar:
                    encontrado=True
                    if dvd["rentado"]==True:
                        print("gracias por devolver el DVD")
                        dvd["cantidad"]= dvd["cantidad"] + 1
                        dvd["rentado"]=False  
                        break
                    else:
                        print("eL DVD del codigo ingresado no ah sido rentado")
                        break

            if encontrado ==False:
                print("el codigo ingresado no se encuentra rentado")

    #aqui se cumple el requisito 8
    elif opmenu== 7:
        print("--/Finalizar la compra/--")
        if len(carcompr)==0:
            print("no hay dvds en el carrito de compra")
        else:
            for car in carcompr:
                print("DVD:", car["nombre"])
                print("Cantidad", car["cantidad"])
            print("el total es: ", subtotal)
            #aqui se cumple el requisito 9
            pago=float(input("ingrese la cantidad con la que va a pagar: "))
            if pago>=subtotal:
                cambio=pago-subtotal
                print("Su cambio es de: ", cambio)
                print("compra realizada conn exito")
                subtotal=0
                cambio=0
                pago=0
                carcompr.clear()
            else:
                print("el pago no es suficiente para hacer la compra")

    #aqui se cumple el requisito 2
    elif opmenu==8:
        print("--/Saliendo del programa/--")
    else:
        print("Opcion no valida")