#Faça uma função para converter uma temperatura em graus Fahrenheit para Celsius. A temperatura em Fahrenheit é o dado de entrada e a temperatura em Celsius é o dado de saída. Utilize a fórmula C = (F - 32) * 5/9, onde F é a temperatura em Fahrenheit e C é a temperatura em Celsius.
def conversao(fahre):
  calculo = (fahre-32) * 5/9
  return calculo


fahre = int(input(f"Digite sua temperatura em fahreheint"))
print(conversao(fahre))