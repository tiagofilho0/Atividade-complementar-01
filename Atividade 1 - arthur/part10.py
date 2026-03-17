def estatisticas(lista):
    maior = max(lista)
    menor = min(lista)
    soma = sum(lista)
    
    return maior, menor, soma

numeros = []

for i in range(5):
    n = float(input(f"Digite o {i+1}º número: "))
    numeros.append(n)

maior, menor, soma = estatisticas(numeros)

print("Maior valor:", maior)
print("Menor valor:", menor)
print("Soma total:", soma)