'''
Desenvlva u, codigo py usando while que aonde digite um nome e imprima, só pare o programa ao digitar sair em maiuculo
!= ( diferente)
'''

nome = ""
while nome!= "SAIR":
    nome = input("Digite um nome (ou SAIR para fechar): ")
    
    if nome == "SAIR":
        print("Programa encerrado.")
        break
        
    print(f"Nome digitado: {nome}")
