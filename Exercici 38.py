import random

codi_secret = ""
for i in range(4):
    codi_secret += str(random.randint(0, 9))

print("Benvingut al MasterMind! Endevina el codi secret de 4 xifres.")
intent = ""
intents_totals = 0

while intent != codi_secret:
    intent = input("\nIntrodueix un codi de 4 xifres: ")
    
    if len(intent) != 4 or not intent.isdigit():
        print("Error: Has d'introduir exactament 4 xifres numèriques.")
        continue

    intents_totals += 1
    encerts = 0
    coincidencies = 0

    secret_usat = [False, False, False, False]
    intent_usat = [False, False, False, False]

    for i in range(4):
        if intent[i] == codi_secret[i]:
            encerts += 1
            secret_usat[i] = True
            intent_usat[i] = True

    for i in range(4):
        if not intent_usat[i]:
            for j in range(4):
                if not secret_usat[j] and intent[i] == codi_secret[j]:
                    coincidencies += 1
                    secret_usat[j] = True
                    break

    if encerts == 4:
        print(f"Enhorabona! Has endevinat el codi {codi_secret} en {intents_totals} intents!")
    else:
        print(f"Encerts (posició correcta): {encerts} | Coincidències (posició incorrecta): {coincidencies}")
