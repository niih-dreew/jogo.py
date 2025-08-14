import random

print("🎯 Bem-vindo ao jogo de adivinhação!")
print("Estou pensando em um número entre 1 e 100...")

# Gera número aleatório
numero_secreto = random.randint(1, 100)
tentativas = 0

while True:
    palpite = input("Digite seu palpite: ")

    # Garante que a entrada é um número
    if not palpite.isdigit():
        print("⚠️ Digite apenas números!")
        continue

    palpite = int(palpite)
    tentativas += 1

    if palpite < numero_secreto:
        print("📉 O número é maior!")
    elif palpite > numero_secreto:
        print("📈 O número é menor!")
    else:
        print(f"🎉 Parabéns! Você acertou em {tentativas} tentativas.")
        break

