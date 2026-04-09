meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "LMAO": "Una forma de representar de forma escrita la risa (usada comunmente en el Ingles, Coreano, etc...",
            "CREEPY": "Algo aterrador"
            }
x = 10
for i in range(x):
    word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")
    if word in meme_dict.keys():
        print(meme_dict[word])
    else:
        print("esa palabra no esta ubicada en esta lista")
