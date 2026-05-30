cargo = input(" digite seu cargo ")
salario_bruto = 0.0
if cargo == "caixa":
    salario_bruto = 1500.00
elif cargo == "vendedor":
    salario_bruto = 2400.00
elif cargo == "gerente":
    salario_bruto = 4000.00
else:
    print( " não traba aqui")

inss = salario_bruto * 0.12
if (salario_bruto > 2000.00):
    irrf = salario_bruto * 0.14
else:
    irrf = salario_bruto * 0.08
Salliq = salario_bruto- irrf - inss
print(f" seu salario liquido é {salario_bruto})")
print(f" o inss é {inss})")
print(f" o irrf é {irrf})")
print(f"o salario final é {Salliq}")
