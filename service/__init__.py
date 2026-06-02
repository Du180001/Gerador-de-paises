import random as r

def gerar_nome(complexidade:int) -> str:

    complexidade = min(3,max(complexidade, 0))

    finais = ["r","s","m","n","l"]
    modificadores = ["l","r","h"]
    vogais = ["a","e","i","o","u", "y"] # a partir de agora Y é vogal
    consoantes = [chr(i) for i in range(97,123) if chr(i) not in vogais and chr(i) != "w"]

    nome = ""

    # Prefixos
    choicePre = r.randrange(0,4)
    match choicePre:
        case 0: # CMV
            nome += r.choice([i for i in consoantes if i not in modificadores]).upper() + r.choice(modificadores) + r.choice(vogais)
        case 1: #VCV
            nome += r.choice(vogais).upper() + r.choice(consoantes) + r.choice(vogais)
        case 2: #CVF
            nome += r.choice(consoantes).upper() + r.choice(vogais) + r.choice(finais)
        case 3: #VVC
            vogal = r.choice(vogais)
            vogais_filtradas = vogais.copy()
            vogais_filtradas.remove(vogal)
            nome += vogal.upper() + r.choice(vogais_filtradas) + r.choice(consoantes)

    # Possíveis outputs -> 
    # C-M-V -> C
    # V-C-V -> C
    # C-V-F -> V
    # V-V-C -> V

    if complexidade > 0:
        if choicePre < 2: choiceInt = r.randrange(1,3) # 1 e 2
        else: choiceInt = 0

    # Intermédios
    for i in range(complexidade):
        match choiceInt:
            case 0: # VC
                nome += r.choice(vogais) + r.choice(consoantes)
            case 1: # CV
                nome += r.choice(consoantes) + r.choice(vogais)
            case 2: #CMV
                nome += r.choice(consoantes) + r.choice(modificadores) + r.choice(vogais)

        if i+1 > 1 and i+1 < complexidade:
            if choiceInt > 0: choiceInt = r.randrange(1,3) # 1 e 2
            else: choiceInt = 0
        # Se igual a 0, o for não funciona, se igual a 1 o for funciona apenas com choiceInt padronizado.

    # Possíveis outputs ->
    # V-C -> V
    # C-V -> F
    # C-M-V -> F

    # C-M-V -> F
    # V-C-V -> F
    # C-V-F -> V
    # V-V-C -> V

    # Pósficos - output do Préfixo
    if complexidade == 0:
        if choicePre < 2: choicePos = 1
        else: choicePos = 0

    # Pósfixos - output do Intermédio
    else:
        if choiceInt > 0: choicePos = 1
        else: choicePos = 0

    match choicePos:
        case 0:
            nome += r.choice(vogais)
        case 1:
            nome += r.choice(finais)

    # Possiveis padrões:

    # Prefixos: C-M-V, V-C-V, C-V-F, V-V(Não pode ser a mesma vogal do inicio)-C - "Bra", "Uru", "Col", "Aus"
    # Intermédios: V-C, C-V, C-M-V - "om", "si", "tri"
    # Pósfixos: V, F - "a", "l"

    # Como ultima parte dos prefixos eu vou "Aportugueisar" o sistema
    nome = list(nome)
    for i in range(len(nome)):
        if nome[i].lower() == "q":
            nome[i] = ("Qu" if i == 0 else "qu") + r.choice(vogais)
    
    nome = "".join(nome)

    return nome

with open("data.txt","w") as data:
    for i in range(0,100):
        data.write(f"{gerar_nome(1)}\n")

