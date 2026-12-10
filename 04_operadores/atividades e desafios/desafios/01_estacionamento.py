VALOR_HORA = 8
TAXA_FIXA = 5

hora = float(input("Horas utilizadas: "))
vhoras = hora * VALOR_HORA
total = TAXA_FIXA + (VALOR_HORA * hora)
print("="*40)
print(f"valor das horas: R$ {vhoras:.2f}")
print(f"taxa fixa: {TAXA_FIXA:.2f}")
print(f"total a pagar: R$ {total:.2f}")
print("="*40)
