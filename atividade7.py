#Escreva uma função que receba um número inteiro e imprima o mês correspondente ao número. Por exemplo, 2 corresponde a “fevereiro”. O procedimento deve mostrar uma mensagem de erro caso o número recebido não faça sentido. Gere também um programa que leia um valor e chame a função criada.
def mes(numero):
    meses = ["Janeiro", "Fevereiro", "Março", "Abril",
             "Maio", "Junho", "Julho", "Agosto",
             "Setembro", "Outubro", "Novembro", "Dezembro"]

    if numero >= 1 and numero <= 12:
        print(meses[numero - 1])
    else:
        print("Número inválido")

n = int(input("Digite um número: "))

mes(n)