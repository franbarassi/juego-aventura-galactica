import random

from clases.jugador import Jugador
from clases.enemigo import Enemigo

def main():
    nombre_jugador = input("Bienvenido a la aventura en el espacio! Por favor, ingrese su nombre: ")
    jugador = Jugador(nombre_jugador)

    # Enemigos normales con dificultad progresiva
    enemigos = [
        Enemigo("Insecto Espacial", 30, 5),
        Enemigo("Robot Centinela", 40, 8),
        Enemigo("Alien Explorador", 50, 10),
        Enemigo("Monstruo de las Sombras", 60, 12),
        Enemigo("Cyborg Mercenario", 75, 15),
    ]

    # Boss final: aparece cuando derrotas a todos los demás
    boss = Enemigo("Emperador Galáctico", 150, 23)

    print("Comienza la aventura!")

    # Loop principal: se repite mientras queden enemigos vivos
    while enemigos:
        enemigo_actual = random.choice(enemigos)

        print(f"\nTe encuentras con un {enemigo_actual.nombre} en tu camino")
        print(enemigo_actual)

        # Loop de combate: se repite mientras el enemigo siga vivo
        while enemigo_actual.salud > 0:
            accion = input("¿Qué deseas hacer? (atacar/especial/defender/curar/huir): ").lower()

            if accion == "atacar":
                dano_jugador = jugador.atacar()
                print(f"Has causado {dano_jugador} de daño al {enemigo_actual.nombre}")
                enemigo_actual.recibir_dano(dano_jugador)

            elif accion == "especial":
                dano_jugador = jugador.ataque_especial()
                # Solo aplicamos daño si el especial estaba disponible
                if dano_jugador > 0:
                    print(f"Has causado {dano_jugador} de daño al {enemigo_actual.nombre}")
                    enemigo_actual.recibir_dano(dano_jugador)

            elif accion == "defender":
                jugador.defender()

            elif accion == "curar":
                jugador.usar_pocion()

            elif accion == "huir":
                print("Has decidido huir del combate.")
                break

            # El enemigo contraataca después de cualquier acción (si sigue vivo)
            if enemigo_actual.salud > 0 and accion != "huir":
                dano_enemigo = enemigo_actual.atacar()
                print(f"El {enemigo_actual.nombre} te atacó y te causó {dano_enemigo} de daño")
                jugador.recibir_dano(dano_enemigo)

            if accion != "huir":
                print(enemigo_actual)
                print(jugador)

            jugador.tick_cooldown()

            # Si el jugador murió, salimos del combate
            if jugador.salud <= 0:
                break

        # Si el jugador murió, terminamos el juego
        if jugador.salud <= 0:
            print("Perdiste la partida.")
            break

        # Si derrotamos al enemigo, lo sacamos de la lista y ganamos experiencia
        if enemigo_actual.salud <= 0:
            enemigos.remove(enemigo_actual)
            jugador.ganar_experiencia(20)
            jugador.pociones += 1
            print(f"Encontraste una poción! (Pociones: {jugador.pociones})")

        continuar = input("¿Quieres seguir explorando? (si/no): ").lower()

        if continuar != "si":
            print("Gracias por haber jugado!")
            break

    # Si derrotamos a todos los enemigos normales, aparece el boss
    if not enemigos and jugador.salud > 0:
        print("\n¡Has derrotado a todos los enemigos!")
        print("Pero una presencia oscura se acerca...")
        print(f"\n>>> BOSS FINAL: {boss.nombre} <<<")
        print(boss)

        # Loop de combate contra el boss (mismo sistema)
        while boss.salud > 0:
            accion = input("¿Qué deseas hacer? (atacar/especial/defender/curar/huir): ").lower()

            if accion == "atacar":
                dano_jugador = jugador.atacar()
                print(f"Has causado {dano_jugador} de daño al {boss.nombre}")
                boss.recibir_dano(dano_jugador)

            elif accion == "especial":
                dano_jugador = jugador.ataque_especial()
                if dano_jugador > 0:
                    print(f"Has causado {dano_jugador} de daño al {boss.nombre}")
                    boss.recibir_dano(dano_jugador)

            elif accion == "defender":
                jugador.defender()

            elif accion == "curar":
                jugador.usar_pocion()

            elif accion == "huir":
                print("No puedes huir del boss final!")
                continue

            if boss.salud > 0 and accion != "huir":
                dano_enemigo = boss.atacar()
                print(f"El {boss.nombre} te atacó y te causó {dano_enemigo} de daño")
                jugador.recibir_dano(dano_enemigo)

            if accion != "huir":
                print(boss)
                print(jugador)

            jugador.tick_cooldown()

            if jugador.salud <= 0:
                print("Has perdido la partida. El Emperador Galáctico ha ganado.")
                break

        if boss.salud <= 0:
            print("\n¡FELICIDADES! Has derrotado al Emperador Galáctico y salvado la galaxia!")

# Punto de entrada: solo se ejecuta si corremos este archivo directamente
if __name__ == "__main__":
    main()
            