DESCONTO_AVISTA = 10
TAXA_PARCELAMENTO = 6

valor = float(input("valor da compra: "))
parcelas = int(input("quantidade de parcelas: "))

desconto = valor * 10 / 100
avista = valor - desconto

acrecimo = valor * 6 / 100
parcelado = valor + acrecimo

valor_parcela = parcelado / parcelas

print("\n--- pagamneto ---")
print("desconto:", desconto)
print("total a vista:", avista)

print("\n--- parcelamento ---")
print("acrecimo:", acrecimo)
print("total parcelado:", parcelado)
print("valor de cada parcela:", valor_parcela)

