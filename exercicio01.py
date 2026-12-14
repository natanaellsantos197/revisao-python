senha_do_usuario = input("Digite sua senha: ")
letra_maiuscula = 0
digito = 0


if len(senha_do_usuario) < 8:
    print("A senha deve ter pelo menos 8 caracteres.")

for caractere in senha_do_usuario:
    if caractere.isupper():
        letra_maiuscula += 1

if letra_maiuscula == 0:
    print("A senha deve conter pelo menos uma letra maiúscula.")

for caractere in senha_do_usuario:
    if caractere.isdigit():
        digito += 1

if digito == 0:
    print("A senha deve conter pelo menos um dígito.")


if len(senha_do_usuario) >= 8 and letra_maiuscula > 0 and digito > 0:
    print("Senha forte.")
else:
    print("senha fraca.")
    