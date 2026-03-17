valor = float(input("qual o valor do produto ? "))

desconto = float(input("quantos porcento você tem de desconto ? "))

resultado = valor * (1 - desconto / 100)

print(f"com {desconto}% de desconto o produto fica no valor de R${resultado:.2f}")  