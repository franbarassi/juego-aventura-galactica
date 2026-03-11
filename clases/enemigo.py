import random

class Enemigo:
    """Representa a un enemigo que el jugador debe enfrentar."""

    def __init__(self, nombre, salud, dano):
        self.nombre = nombre
        self.salud = salud
        self.salud_max = salud
        self.dano = dano

    def __str__(self):
        return f"{self.nombre} - {self.barra_salud()}"

    def atacar(self):
        """Ataque con daño variable basado en su stat base, con 20% de chance de crítico."""
        dano = random.randint(max(1, self.dano - 3), self.dano + 5)
        if random.random() < 0.20:
            dano = int(dano * 1.5)
            print("¡GOLPE CRÍTICO del enemigo!")
        return dano

    def recibir_dano(self, dano):
        """Aplica daño al enemigo. Retorna True si murió."""
        self.salud -= dano
        if self.salud <= 0:
            self.salud = 0
            print(f"Has derrotado a {self.nombre}!")
            return True
        return False

    def barra_salud(self):
        """Retorna una representación visual de la salud actual."""
        largo = 20
        lleno = int(self.salud / self.salud_max * largo)
        barra = "█" * lleno + "░" * (largo - lleno)
        return f"[{barra}] {self.salud}/{self.salud_max}"
    