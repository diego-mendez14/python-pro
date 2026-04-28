word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

meme_dict = {
            "CRINGE": "algo excepcionalmente raro o embarazoso",
            "LOL": "una respuesta común a algo gracioso",
            "ROLF": "una respuesta a una broma",
            "SHEESH": "ligera desaprobacion",
            "CREEPY": "aterrador o siniestro"
            }

if word in meme_dict.keys():
    # ¿Qué debemos hacer si se encuentra la palabra?
    print(meme_dict[word])
else:
    # ¿Qué hacer si no se encuentra la palabra?
    print("palabra no encontrada")
