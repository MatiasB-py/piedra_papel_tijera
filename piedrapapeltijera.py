from multiprocessing.dummy import JoinableQueue

nombre_1 = input("Nombre del jugador 1: ")
nombre_2 = input("Nombre del jugadorr 2: ")

jugador_1 = input(f"Hola {nombre_1}, que eliges? piedra, papel o tijera?").lower()
jugador_2 = input(f"Hola {nombre_2}, que eliges? piedra, papel o tijera?").lower()





if jugador_1 == jugador_2:
    print("Ha sido un empate")
elif (jugador_1 == "piedra" and jugador_2 == "tijera" or jugador_1 == "papel" and jugador_2 == "piedra" or jugador_1 == "tijera" and jugador_2 == "papel"):
    print("Ha ganado:", nombre_1)
else:
    print("Ha ganado:", nombre_2)
