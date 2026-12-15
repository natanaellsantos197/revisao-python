senha_certa = "123456"
usuario_correto = "admin"
tentativas = 0

while tentativas < 3:
    usuario = input("Digite o nome do usuario: ")
    senha = input("Digite a senha: ")

    if usuario == usuario_correto and senha == senha_certa:
        print("Acesso permitido!")
        break
    else:
        tentativas += 1
        print("Usuário ou senha incorretos. Tente novamente.")
        print(f"Tentativas restantes: {3 - tentativas}")
else: 
    print("Número máximo de tentativas atingido. Acesso negado.")