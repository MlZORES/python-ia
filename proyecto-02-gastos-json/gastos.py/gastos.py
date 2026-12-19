import json
try:
 with open("gastos.json","r") as archivo:
  gastos=json.load(archivo)
except:
    gastos=[]
def pedir_opcion(mensaje):
      while True:
            opcion=input(mensaje).strip()
            if opcion in["1","2","3"]:
                return opcion
            else:
                print("selecciona una de las opciones disponibles")
def compras(mensaje):
            compra=input(mensaje).strip().lower()
            return compra
def monto(mensaje):
        while True:
                try:
                        cantidad=float(input(mensaje))
                        return cantidad
                except:
                        print("solo se aceptan numeros")
def si_no(mensaje):
        while True:
                respuesta=input(mensaje).strip().lower()
                if respuesta in ["si","no"]:
                 return respuesta
                else:
                 print("solo se acepta si/no, intenta de nuevo")
while True:
    print("1.Agregar gasto")
    print("2.ver gastos y total")
    print("3.salir")
    opcion=pedir_opcion("selecciona una opcion")
    if opcion == "1":
     while True:
       compra=compras("ingresa que se compro:")
       cantidad=monto("ingresa la cantidad comprada:")
       nuevo_gasto={"compra":compra,"cantidad":cantidad}
       gastos.append(nuevo_gasto)
       respuesta=si_no("¿quieres ingresar otra compra?")
       if respuesta == "no":
              break
    elif opcion =="2":      
        total=0
        for gasto in gastos:
         total=total+gasto["cantidad"]
         print(gasto["compra"],gasto["cantidad"])
         print("total=",total)
    elif opcion =="3":
     with open ("gastos.json","w") as archivo:
       json.dump(gastos,archivo)
     break
     