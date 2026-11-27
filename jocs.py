import random
import robot

def janken():
    
    oponent = robot.robot()

    print("\n--- PEDRA, PAPER, TISORA ---")
    print("Com vols jugar?")
    print("1. El primer que arribi a 3 victòries")
    print("2. Al millor de 5 rondes")
    
    mode = input("Tria el mode (1 o 2): ").strip()
    while mode not in ["1", "2"]:
        mode = input("Opció incorrecta. Tria 1 o 2: ").strip()

    punts_usuari = 0
    punts_robot = 0
    rondes_jugades = 0
    opcions_valides = ["pedra", "paper", "tisora"]

    while True:
        
        if mode == "1" and (punts_usuari == 3 or punts_robot == 3):
            break
        if mode == "2" and (rondes_jugades == 5 or punts_usuari == 3 or punts_robot == 3):
            break

        print(f"\nMarcador -> Tu: {punts_usuari} | Robot: {punts_robot}")
        jugada_usuari = input("Tria (pedra, paper, tisora): ").strip().lower()

        if jugada_usuari not in opcions_valides:
            print("Entrada no vàlida. Escriu pedra, paper o tisora.")
            continue

        
        jugada_robot = oponent.playing()
        print(f"El robot ha triat: {jugada_robot}")

        if jugada_usuari == jugada_robot:
            print("Empat en aquesta ronda!")
        elif (jugada_usuari == "pedra" and jugada_robot == "tisora") or \
             (jugada_usuari == "paper" and jugada_robot == "pedra") or \
             (jugada_usuari == "tisora" and jugada_robot == "paper"):
            print("Guanyes aquesta ronda!")
            punts_usuari += 1
        else:
            print("El robot guanya aquesta ronda!")
            punts_robot += 1

        rondes_jugades += 1

   
    print("\n--- FI DE LA PARTIDA ---")
    print(f"Resultat final -> Tu: {punts_usuari} | Robot: {punts_robot}")
    if punts_usuari > punts_robot:
        print("Has guanyat la partida!")
    elif punts_robot > punts_usuari:
        print("El robot guanya la partida...")
    else:
        print("La partida ha acabat en empat!")


def nana():
    print("\n--- ENDEVINA EL NÚMERO ---")
    numero_secret = random.randint(1, 100)
    intents = 0

    print("He pensat un número entre 1 i 100. Intenta endevinar-lo!")

    while True:
        entrada = input("Introdueix un número: ").strip()
        
        if not entrada.isdigit():
            print("Si us plau, introdueix un número enter vàlid.")
            continue

        numero_usuari = int(entrada)
        intents += 1

        if numero_usuari < numero_secret:
            print("Massa baix!")
        elif numero_usuari > numero_secret:
            print("Massa alt!")
        else:
            print(f"Enhorabona! Has endevinat el número {numero_secret} en {intents} intents.")
            break