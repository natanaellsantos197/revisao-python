senha_do_usuario = input("Digite sua senha: ")
tem_tamanho = len(senha_do_usuario) >= 8
letra_maiuscula = False
digito = False


for caractere in senha_do_usuario:
    if caractere.isupper():
        letra_maiuscula = True
    elif caractere.isdigit():
        digito = True

if tem_tamanho and letra_maiuscula and digito:
    print("senha forte")
else:
    print("senha fraca")
    if not tem_tamanho:
        print("A senha deve ter pelo menos 8 caracteres.")
    if not letra_maiuscula:
        print("A senha deve conter pelo menos uma letra maiúscula.")
    if not digito:
        print("A senha deve conter pelo menos um dígito.")
        