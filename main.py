meme_dict = {
    "CRINGE": "Algo vergonhoso ou constrangedor",
    "STALKER": "Investigar a vida de alguém online",
    "AURA": "Um cara que tirou onda em algo",
    "HYPE": "Algo muito esperado ou animado",
    "FLOP": "Algo que deu errado ou fracassou",
    "SHIPPAR": "Torcer para duas pessoas ficarem juntas",
    "GHOSTING": "Sumir e parar de responder alguém",
    "RANÇO": "Antipatia muito forte",
    "TROLL": "Alguém que provoca de propósito",
    "MEME": "Imagem ou vídeo engraçado que se espalha",
    "VIBE": "Clima ou energia de algo",
    "FANDOM": "Grupo de fãs",
    "SPOILER": "Revelar parte importante da história",
    "CANCELADO": "Pessoa rejeitada pela internet",
    "LACROU": "Arrasou, fez algo muito bom",
    "FAIL": "Erro ou fracasso",
    "STAN": "Fã muito dedicado",
    "FOMO": "Medo de ficar de fora",
    "PLOT": "Parte da história",
    "BAIT": "Armadilha para enganar alguém",
    "NPC": "Pessoa que age sem personalidade",
    "SUS": "Algo suspeito"
}

while True:
    word = input("Digite uma palavra moderna que você não entende (em maiúsculas): ")

    if word in meme_dict.keys():
        print("Significado:", meme_dict[word])
    else:
        print("Palavra não existe no dicionário")

    continuar = input("Quer continuar? (sim/não): ").lower()

    if continuar == "sim":
        print("Continuando...\n")
    elif continuar == "não":
        print("Programa encerrado 🚪")
        break
    else:
        print("Resposta inválida. Programa encerrado.")
        break
