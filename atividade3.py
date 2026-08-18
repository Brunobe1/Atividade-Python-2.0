#Escreva um programa para ler as notas das duas avaliações de um aluno no semestre. Faça uma função que receba as duas notas por parâmetro e calcule e escreva a média semestral e a mensagem “PARABÉNS! Você foi aprovado!” somente se o aluno foi aprovado (considere 6.0 a média mínima para aprovação).
def media(nota1, nota2):
    conta = (nota1 + nota2) / 2
    if conta >= 6:
        return "Aprovado", conta
    else:
        return "Reprovado", conta


nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

resultado, conta = media(nota1, nota2)

print(f"Você foi {resultado}, com uma nota de {conta}")