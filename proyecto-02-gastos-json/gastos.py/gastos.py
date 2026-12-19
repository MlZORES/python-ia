import json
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
gastos=[]
while True:
       compra=compras("ingresa que se compro:")
       cantidad=monto("ingresa la cantidad comprada:")
       nuevo_gasto={"compra":compra,"cantidad":cantidad}
       gastos.append(nuevo_gasto)
       respuesta=si_no("¿quieres ingresar otra compra?")
       if respuesta == "no":
              break
total=0
for gasto in gastos:
    total=total+gasto["cantidad"]
    print(gasto["compra"],gasto["cantidad"])
print("total=",total)
with open ("gastos.json","w") as archivo:
       json.dump(gastos,archivo)