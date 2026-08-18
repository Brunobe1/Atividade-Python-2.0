#Criar uma função que calcule e retorne o MAIOR entre dois valores recebidos como parâmetros. Um programa para testar tal função deve ser criado.
def maior(a, b):

    if a > b:
        return a
    else:
        return b

n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))

print("Maior valor:", maior(n1, n2))