#iniciamos la lista
lista_de_compras=[]
lista_de_gastos=[]
def pedir_si_no(mensaje):
  while True:
    respuesta= input(mensaje).lower().strip()
    if respuesta in["si","no"]:
      return respuesta
    else:
      print("solo se acepta si/no, intenta otra vez")
def pedir_numero(mensaje):
  while True:
    try:
      cantidad= float(input(mensaje))
      return cantidad
    except:
      print("solo se aceptan numeros")
#ingresar datos de compra
while True:
 gasto= pedir_numero("¿de cuanto es la compra?: ")
 compra = input("¿de que fue la compra?: ")
 lista_de_compras.append(compra)
 lista_de_gastos.append(gasto)
 respuesta= pedir_si_no("¿quieres agregar otro gasto?, si/no: ")
 if respuesta == "no":
      break
#ingresar datos de capital
debito= pedir_numero("¿cuanto dinero en debito tienes?")
credito= pedir_numero("¿cuanto credito tienes?")               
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

