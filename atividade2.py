#Faça uma função que calcule a hipotenusa. Os catetos são os dados de entrada e a hipotenusa é o dado de saída.  hipotenusa = -catetoA2 + catetoB2
def hipotenusa(cate1,cate2):
  if cate1 <= 0 or cate2 <= 0:
    return 0
  else:
    conta = ((cate1**2)+(cate2**2))**(1/2)
    return conta

cate1 = float(input(f"Digite o primeiro cateto: "))
cate2 = float(input(f"Digite o segundo cateto: "))
print(hipotenusa(cate1,cate2))