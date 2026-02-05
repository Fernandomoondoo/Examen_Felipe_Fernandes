import random as rand
suel_menor8=0
suled_entre8y2=0
suld_mayor=0
totalsueldos=0
sueldo= rand.randint(300000,2500000)
trabajadores = ["Juan Pérez","María García","Carlos López","Ana Martínez","Pedro Rodríguez","Laura Hernández","Miguel Sánchez","Isabel Gómez","Francisco Díaz","Elena Fernández"] 
listsueldos=[]
def sueldos_asignar(x):
    import random as rand
    global listsueldos
    for i in range(len(x)):
        listsueldos.append(sueldo)
    sueldos_asignar(trabajadores)


def   medias_desueldos():
    total_sueldos=sum(listsueldos)
    mayor=max(listsueldos)
    menor=min(listsueldos)
    nume=len(listsueldos)
    promedio= total_sueldos/nume
    print(diccionario_medias={"sueldo mas bajo": menor, "sueldo mas alto" : mayor, "promedio de sueldos" : promedio})


def reporte_de_sueldos():
    for i in range(len(trabajadores)):
        
        des_sa=sueldo*0.07
        salud= sueldo-des_sa
        des_afp= salud*0.12
        afp= salud-des_afp
        sueldo_liq=afp
        print(diccionario_reporte={"nombre empleado" : trabajadores, "sueldo base" : listsueldos, "descuento salud": des_sa, "descuento afp" : des_afp, "sueldo liquido": sueldo_liq})
    

    
    



try:
    while True:
        print("menu de opcines de sueldos")
        print("-"*40)
        print("1)Asignar sueldo aleatorio")
        print("2)Clasificar sueldos")
        print("3)Ver estadistica")
        print("4)reporte de sueldos")
        print("5)salir")
        opcion=int(input("Ingrese la opcion deseada: "))
        print("-"*40)

        match opcion:
            case 1:
                sueldos_asignar(trabajadores)
            case 2:
                if len(listsueldos) < 800000:
                    for i in range(len(listsueldos)<80000):
                        cont= range(len(listsueldos)<80000)
                        suel_menor8+cont
                        print("Sueldos menores a 800000  TOTAL:  ", suel_menor8,)
                        diccionario_sueldos ={"Nombre":trabajadores,"Sueldo": listsueldos }
            case 3:
                medias_desueldos()
            case 4:
                reporte_de_sueldos()
            case 5:
                print("Finalizando programa...")
                print("Desarrollado por Felipe Fernandes ")
                print("RUT 21.038.098-1")
                break
            case _:
                print("Error, la opción ingresada no es valida.")
except ValueError:
    print("Error. el dato dato ingresado no es valido  ")

except FileNotFoundError:
    print("Error no se ha encontrado el archivo buscado")

finally:
    print("-"*40)