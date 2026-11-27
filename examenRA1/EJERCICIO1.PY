edad = int(input("Dime que edad tienes: "))
dia = input("Dime el dia de la semana que es: ")
if edad <=  0:
    print("error")
else:
    if edad < 12 and dia != "miercoles":
        print ("TU precio es de 4 euros ")
    elif edad < 12 and dia == "miercoles":
        descuento = 4 - ((4 * 20)/100)
        print (f"Tu precio es de {descuento}")
    elif  12 < edad < 64 and dia != "miercoles":
        print ("TU precio es de 7 euros ")
    elif 12 <=  edad <= 64 and dia == "miercoles":
        descuento = 7 - ((7 * 20)/100)
        print (f"Tu precio es de {descuento}")
    elif  edad > 64 and dia != "miercoles":
        print ("TU precio es de 5 euros ")
    elif edad > 64 and dia == "miercoles":
        descuento = 5 - ((5 * 20)/100)
        print (f"Tu precio es de {descuento}")
