numero = int(input(" informe um valor da tabuada "))
print(f"sua tabuada é {numero}")
for i in range(1, 11):
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")
    