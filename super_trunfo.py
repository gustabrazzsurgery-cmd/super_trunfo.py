import random

# Lista de cartas
cartas = [
    {
        "nome": "Dragão",
        "forca": 90,
        "velocidade": 70,
        "inteligencia": 60
    },
    {
        "nome": "Fênix",
        "forca": 80,
        "velocidade": 90,
        "inteligencia": 85
    },
    {
        "nome": "Minotauro",
        "forca": 85,
        "velocidade": 60,
        "inteligencia": 50
    }
]

# Escolha aleatória para o computador
carta_pc = random.choice(cartas)

# Mostra as cartas para o jogador escolher
print("Suas cartas:")
for i, carta in enumerate(cartas):
    print(f"{i+1}. {carta['nome']}")

# Jogador escolhe uma carta
escolha = int(input("Escolha sua carta (1, 2 ou 3): ")) - 1
carta_jogador = cartas[escolha]

print("\nVocê escolheu:", carta_jogador["nome"])
print("Atributos disponíveis: forca, velocidade, inteligencia")
atributo = input("Escolha um atributo para competir: ").lower()

# Mostra os valores escolhidos
print(f"\nSeu {atributo}: {carta_jogador[atributo]}")
print(f"Carta do PC: {carta_pc['nome']}")
print(f"{atributo.capitalize()} do PC: {carta_pc[atributo]}")

# Verifica quem venceu
if carta_jogador[atributo] > carta_pc[atributo]:
    print("\nVocê venceu!")
elif carta_jogador[atributo] < carta_pc[atributo]:
    print("\nVocê perdeu!")
else:
    print("\nEmpate!")
