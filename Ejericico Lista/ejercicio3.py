asignaturas=["Matematicas","Fisica","Quimica","Historia","Lengua"]
print(asignaturas)

for asignatura in asignaturas:
    nota= int(input("Dime tu nota de las asignatura siguientes :"))
    print("En",asignatura, "has sacado", nota)