porta_inicial = int(input("Digite a porta inicial: "))
porta_final = int(input("Digite a porta final: "))

if porta_inicial > porta_final:
    print("intervalo invalido")
else:
    for porta in range(porta_inicial, porta_final + 1):
        if porta == 22 or porta == 80 or porta == 443:
            print(f"Porta {porta} está aberta")
        else:
            print(f"Porta {porta} está fechada")
        
        