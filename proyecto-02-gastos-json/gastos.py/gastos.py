import json
try:
 with open("gastos.json","r") as archivo:
  gastos=json.load(archivo)
except:
    gastos=[]
def pedir_opcion(mensaje):
      while True:
            opcion=input(mensaje).strip()
            if opcion in["1","2","3","4"]:
                return opcion
            else:
                print("selecciona una de las opciones disponibles")
def guardar_gastos(gastos):
     with open ("gastos.json","w") as archivo:
            json.dump(gastos,archivo)
def calcular_total (gastos):
     total=0
     for gasto in gastos:
          total=total+gasto["cantidad"]
     return total
     
def mostrar_gastos(gastos):
    for indice,gasto in enumerate(gastos):
             print(indice+1,gasto["compra"],gasto["cantidad"])
def pedir_entero(mensaje):
     while True:
          try:
               entero=int(input(mensaje))
               return entero
          except:
               print("solo acepta numeros enteros")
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
    print("3.borrar gastos")
    print("4.salir")
    opcion=pedir_opcion("selecciona una opcion")
    if opcion == "1":
     while True:
       compra=compras("ingresa que se compro:")
       cantidad=monto("ingresa la cantidad comprada:")
       nuevo_gasto={"compra":compra,"cantidad":cantidad}
       gastos.append(nuevo_gasto)
       respuesta=si_no("¿quieres ingresar otra compra?")
       if respuesta == "no":
              guardar_gastos(gastos)
              break
    elif opcion =="2":      
     mostrar_gastos(gastos)
     print("total=",calcular_total(gastos))
    elif opcion =="3":
         if len(gastos) == 0:
            print("no hay gastos para borrar")
         else:
          mostrar_gastos(gastos)
          numero=pedir_entero("numero a borrar:")
          indice=numero-1
          if 0 <=indice <len(gastos):
              gastos.pop(indice)
              guardar_gastos(gastos)
              print("gasto borrado")
          else:
              print("ese numero no existe")
    elif opcion =="4":
     guardar_gastos(gastos)
     break
     