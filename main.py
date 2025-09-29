# main.py
"""
JOGO PALAVRA SECRETA - TEMA COMIDA
"""

# Cabeçalho e regras do jogo
print("------JOGO PALAVRA SECRETA - TEMA COMIDA------")
print("VOCÊ TEM TRÊS TENTATIVAS, PARA ACERTAR A PALAVRA")

# Lista das palavras secretas que o jogador deve adivinhar
palavras_secretas = ["CHOCOLATE", "BISCOITO", "SUCO", "LARANJA"]

# Lista para armazenar as palavras que o jogador acertou
palavras_certas = list()

# Variáveis de controle
score = 0  # Pontuação do jogador
tentativas = 1  # Contador de erros (tentativas que o jogador *perdeu*)

# Loop principal do jogo. 'while True' significa que o loop rodará indefinidamente
# até que um comando 'break' seja executado.
while True:
    # Solicita um palpite ao usuário.
    # str(input(...)) garante que a entrada é uma string.
    # .upper() converte o palpite para MAIÚSCULAS para que a comparação seja case-insensitive.
    palpite = str(input("INFORME SEU PALPITE: ")).upper()

    # Verifica se o palpite está na lista de palavras secretas.
    # O resultado é um valor booleano (True ou False).
    acertou = bool(palpite in palavras_secretas)

    # Se o jogador acertou:
    if acertou:
        print("VOCÊ ACERTOU!")
        score = score + 1  # Aumenta a pontuação
        palavras_certas.append(
            palpite)  # Adiciona o palpite à lista de palavras certas
        palavras_secretas.remove(
            palpite
        )  # Remove a palavra da lista de secretas (para não ser adivinhada novamente)

        # Verifica quantas palavras restam
        qtd_palavras = len(palavras_secretas)

        # Se não houver mais palavras secretas, o jogo acaba.
        if qtd_palavras == 0:
            print("O JOGO ACABOU!")
            break  # Sai do loop 'while True'

    # Se o jogador errou:
    else:
        # Verifica se o limite de 3 tentativas de erro foi atingido.
        if tentativas == 3:
            print("Game Over")
            break  # Sai do loop 'while True'

        # Informa o número da tentativa perdida e que errou.
        print(f"{tentativas}ª Tentativa")
        print("Você Errou!!!")

        # Incrementa o contador de erros.
        tentativas += 1

# --- FIM DO JOGO ---

# Imprime o resultado final após o loop ter sido encerrado
print(f"Seu score foi de: {score}")
print("Você acertou as seguintes palavras: ", palavras_certas)
