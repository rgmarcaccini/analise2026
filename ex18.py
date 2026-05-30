dsemana = input(" escreva o dia da semana ").lower()
H = int(input(" digite a o horario no formado 24 horas - "))
if dsemana == "sexta" and H == 21:
    print(" Sextou! Você merece 1 chopp")
elif dsemana == "sexta" and H == 22:
    print(" Sextou! Você merece pelo menmos 2 chopps")
else:
    print("Ainda não sextou! Não saia da rotina, e vá estudar")