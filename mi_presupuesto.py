#iniciamos la lista
lista_de_compras=[]
lista_de_gastos=[]
#ingresar el bucle de compra
while True:
#ingresar datos de compra
 while True:
  try:
   gasto= float(input("¿de cuanto es la compra?: "))
   break
  except:
   print("solo se aceptan numeros, ingresa la cantidad")
 compra = input("¿de que fue la compra?: ")
 lista_de_compras.append(compra)
 lista_de_gastos.append(gasto)
 while True:
  respuesta= input("¿quieres agregar otro gasto?, si/no: ")
  if respuesta in["si","no"]:
    break
  else:
     print("solo se acepta si/no, intenta otra vez")
 if respuesta =="no":
    break
#ingresar datos de capital
while True:
  try:
   debito= float(input("¿cuanto dinero en debito tienes?"))
   break
  except:
    print("solo se aceptan numeros")
while True:
  try:
   credito= float(input("¿cuanto credito tienes?"))
   break
  except:
    print("solo se aceptan numeros")                    
saldo_total= credito+debito
#imprimir gastos registrados
print("tu lista de gastos es: ")
for i, compra in enumerate(lista_de_compras,start=1):
   print(i,compra,lista_de_gastos[i-1])
#imprimir el capital total
print("tu saldo total es de")
print(saldo_total)
#hacer la resta para revisar si esta dentro del presupuesto o no
saldo= saldo_total-sum(lista_de_gastos)
if saldo >= 0:
    print("esta dentro del presupuesto")
    print("tu saldo restante es de: ")
    print(saldo)
else:
    print("no esta dentro del presupuesto")
    print("tu saldo restante es de: ")
    print(saldo)

