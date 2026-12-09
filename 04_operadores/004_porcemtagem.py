valor = float(input("digite o valor:"))
porcentagem = float(input("digite um valo %: "))
calcular = (valor * porcentagem)/ 100
print("="*40)
print("CALCULO PORCEMTAGEM")
print("="*40)
print(F"Valor da compra; R$ {valor:.2f}")
print(f"porcemtagem: {porcentagem:.2f}%")
print(f"valor da multa:: R${calcular:.2f}")
