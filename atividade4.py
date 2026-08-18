#Faça um programa que leia a altura e o sexo (codificado da seguinte forma: 1-feminino 2-masculino) de uma pessoa. Depois faça uma função chamada pesoideal que receba a altura e o sexo via parâmetro e que calcule e retorne seu peso ideal, utilizando as seguintes fórmulas: • para homens: (72.7 * h) – 58 • para mulheres: (62.1 * h) – 44.7 Observação: Altura = h (na fórmula acima).
def calculo(sexo,altura):
  if sexo == 1:
    conta = (72.7*altura)-58
    return conta
  else:
    conta = (62.1*altura)-44.7
    return conta
sexo = int(input("Digite voce é homem ou mulher(1 para homem e 2 para mulher): "))
altura = float(input(f"Digite sua altura em metros: "))
print(f'Seu peso ideal é de {calculo(sexo,altura):.2f} Kg')
