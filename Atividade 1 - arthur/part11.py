produtos = {
    "arroz": 5.50,
    "feijao": 7.20,
    "leite": 4.00,
    "pao": 2.50
}

busca = input("Digite o nome do produto: ").lower()

if busca in produtos:
    print(f"Preço: R$ {produtos[busca]:.2f}")
else:
    print("Não encontrado")