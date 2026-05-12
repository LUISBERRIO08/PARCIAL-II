import random
import time

class Personaje:
    def __init__(self, nombre, vida, ataque, defensa):
        self.nombre = nombre
        self.__vida = 0
        self.__ataque = ataque
        self.__defensa = defensa
        self.vida = vida

    @property
    def vida(self):
        return self.__vida

    @vida.setter
    def vida(self, valor):
        self.__vida = max(0, min(100, int(valor)))

    @property
    def ataque(self):
        return self.__ataque

    @property
    def defensa(self):
        return self.__defensa

    def esta_vivo(self):
        return self.vida > 0

    def recibir_daño(self, daño):
        self.vida -= max(0, int(daño))

    def ataque_critico(self):
        return random.random() < 0.2

    def aplicar_daño(self, objetivo, daño, permitir_critico=True):
        if permitir_critico and self.ataque_critico():
            daño *= 2
            print("💥 ¡Golpe crítico!")

        daño = int(daño)
        objetivo.recibir_daño(daño)
        print(f"{self.nombre} hace {daño} de daño a {objetivo.nombre}")

    def curarse(self):
        return False


class Guerrero(Personaje):
    def atacar(self, objetivo):
        daño = max(0, self.ataque * 1.2 - objetivo.defensa)
        print(f"{self.nombre} ataca con fuerza ⚔️")
        self.aplicar_daño(objetivo, daño)

    def habilidad_especial(self, objetivo):
        daño = self.ataque * 1.5
        print("🛡️ GOLPE BRUTAL")
        self.aplicar_daño(objetivo, daño, permitir_critico=False)


class Mago(Personaje):
    def atacar(self, objetivo):
        daño = self.ataque
        print(f"{self.nombre} lanza hechizo 🔮")
        self.aplicar_daño(objetivo, daño)

    def habilidad_especial(self, objetivo):
        daño = self.ataque * 1.3
        print("🔥 BOLA DE FUEGO")
        self.aplicar_daño(objetivo, daño, permitir_critico=False)

    def curarse(self):
        if self.vida >= 100:
            return False

        cura = random.randint(10, 20)
        self.vida += cura
        print(f"✨ {self.nombre} se cura {cura} de vida")
        return True


class Arquero(Personaje):
    def atacar(self, objetivo):
        if self.ataque > objetivo.defensa:
            daño = self.ataque * 2
        else:
            daño = self.ataque - objetivo.defensa

        daño = max(0, daño)
        print(f"{self.nombre} dispara 🏹")
        self.aplicar_daño(objetivo, daño)

    def habilidad_especial(self, objetivo):
        print("🏹 LLUVIA DE FLECHAS")
        for i in range(3):
            daño = self.ataque * 0.7
            # SIN críticos para evitar abuso
            self.aplicar_daño(objetivo, daño, permitir_critico=False)


# ------------------ JUEGO ------------------

def mostrar_menu_clases():
    print("Elige tu clase de personaje:")
    print("1. Guerrero ⚔️ (Fuerte ataque, alta defensa)")
    print("2. Mago 🔮 (Ataque mágico, puede curarse)")
    print("3. Arquero 🏹 (Ataque preciso, lluvia de flechas)")
    return input("Selecciona (1-3): ").strip()

def elegir_clase(opcion, nombre):
    if opcion == "1":
        return Guerrero(nombre, 100, 30, 20)
    elif opcion == "2":
        return Mago(nombre, 100, 25, 15)
    elif opcion == "3":
        return Arquero(nombre, 100, 35, 10)
    else:
        print("Opción inválida, elige Guerrero por defecto.")
        return Guerrero(nombre, 100, 30, 20)

# Menú principal
print("¡Bienvenido al Juego de Arcade!")
nickname = input("Ingresa tu nickname: ").strip() or "Jugador"

opcion_clase = ""
while opcion_clase not in ["1", "2", "3"]:
    opcion_clase = mostrar_menu_clases()

jugador = elegir_clase(opcion_clase, nickname)

# Enemigo aleatorio
enemigos_posibles = [
    ("Merlín", Mago),
    ("Orco", Guerrero),
    ("Elfo Oscuro", Arquero)
]
nombre_enemigo, clase_enemigo = random.choice(enemigos_posibles)
enemigo = clase_enemigo(nombre_enemigo, 80, 40, 10)

turno = 1

while jugador.esta_vivo() and enemigo.esta_vivo():
    print(f"\n===== TURNO {turno} =====")
    print(f"{jugador.nombre}: {jugador.vida} ❤️")
    print(f"{enemigo.nombre}: {enemigo.vida} ❤️")

    print("\n1. Ataque normal")
    print("2. Habilidad especial")

    opcion = ""
    while opcion not in ["1", "2"]:
        opcion = input("Elige acción (1 o 2): ")

    if opcion == "1":
        jugador.atacar(enemigo)
    else:
        jugador.habilidad_especial(enemigo)

    if not enemigo.esta_vivo():
        print(f"\n🏆 {jugador.nombre} GANA")
        break

    time.sleep(1)

    # IA mejorada
    print(f"\nTurno de {enemigo.nombre}...")
    time.sleep(1)

    if enemigo.vida < 40 and random.random() < 0.5:
        if not enemigo.curarse():
            enemigo.atacar(jugador)
    else:
        if random.random() < 0.5:
            enemigo.atacar(jugador)
        else:
            enemigo.habilidad_especial(jugador)

    if not jugador.esta_vivo():
        print(f"\n💀 {enemigo.nombre} GANA")
        break

    turno += 1
    time.sleep(1)