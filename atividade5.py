#Escreva um programa para ler o número de lados de um polígono regular e a medida do lado (em cm). Faça uma função que receba como parâmetro o número de lados e a medida do lado deste polígono e calcule e imprima o seguinte: • Se o número de lados for igual a 3, escrever TRIÂNGULO e o valor do seu perímetro. • Se o número de lados for igual a 4, escrever QUADRADO e o valor da sua área. • Se o número de lados for igual a 5, escrever PENTÁGONO.
def poligono(n, lado):
    if n == 3:
        perimetro = n * lado
        print("TRIÂNGULO")
        print("Perímetro:", perimetro, "cm")

    elif n == 4:
        area = lado * lado
        print("QUADRADO")
        print("Área:", area, "cm²")

    elif n == 5:
        print("PENTÁGONO")


n = int(input("Digite o número de lados: "))
lado = float(input("Digite a medida do lado (cm): "))

poligono(n, lado)