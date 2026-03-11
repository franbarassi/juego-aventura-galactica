import random

class Jugador:
    """Representa al personaje controlado por el usuario."""

    def __init__(self, nombre):
        self.nombre = nombre
        self.salud = 100
        self.salud_max = 100
        self.nivel = 1
        self.experiencia = 0
        self.pociones = 2
        self.defendiendo = False
        self.especial_cooldown = 0

    def __str__(self):
        return f"{self.nombre} - Nivel {self.nivel} - {self.barra_salud()}"

    def atacar(self):
        """Ataque normal. El daño escala con el nivel y tiene 20% de chance de crítico."""
        dano = random.randint(10, 20) * self.nivel
        if random.random() < 0.20:
            dano = int(dano * 1.5)
            print("¡GOLPE CRÍTICO!")
        return dano

    def ataque_especial(self):
        """Ataque poderoso con 3 turnos de cooldown. Retorna 0 si no está disponible."""
        if self.especial_cooldown > 0:
            print(f"Ataque especial no disponible. Espera {self.especial_cooldown} turno(s).")
            return 0
        self.especial_cooldown = 3
        dano = random.randint(25, 40) * self.nivel
        print("¡ATAQUE ESPECIAL!")
        return dano

    def defender(self):
        """Activa defensa: el próximo daño recibido se reduce a la mitad."""
        self.defendiendo = True
        print(f"{self.nombre} se prepara para defender el próximo ataque.")

    def usar_pocion(self):
        """Consume una poción para recuperar 30 de salud (sin superar el máximo)."""
        if self.pociones <= 0:
            print("No te quedan pociones.")
            return False
        self.pociones -= 1
        curar = 30
        self.salud = min(self.salud + curar, self.salud_max)
        print(f"{self.nombre} usó una poción y recuperó {curar} de salud. (Pociones restantes: {self.pociones})")
        return True

    def recibir_dano(self, dano):
        """Aplica daño al jugador. Si está defendiendo, reduce el daño a la mitad."""
        if self.defendiendo:
            dano = dano // 2
            print(f"{self.nombre} bloqueó parte del ataque! Daño reducido a {dano}.")
            self.defendiendo = False
        self.salud -= dano
        if self.salud <= 0:
            self.salud = 0
            print(f"{self.nombre} ha muerto. Game Over.")

    def ganar_experiencia(self, experiencia):
        """Suma EXP y sube de nivel al llegar a 100. Al subir, cura completamente."""
        self.experiencia += experiencia
        print(f"{self.nombre} ha ganado {experiencia} EXP. Total EXP: {self.experiencia}")
        if self.experiencia >= 100:
            self.nivel += 1
            self.experiencia = 0
            self.salud_max += 20
            self.salud = self.salud_max
            print(f"{self.nombre} subió al nivel {self.nivel}! Salud máxima: {self.salud_max}")

    def barra_salud(self):
        """Retorna una representación visual de la salud actual."""
        largo = 20
        lleno = int(self.salud / self.salud_max * largo)
        barra = "█" * lleno + "░" * (largo - lleno)
        return f"[{barra}] {self.salud}/{self.salud_max}"

    def tick_cooldown(self):
        """Reduce el cooldown del ataque especial en 1 por turno."""
        if self.especial_cooldown > 0:
            self.especial_cooldown -= 1
