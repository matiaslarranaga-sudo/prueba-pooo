from abc import ABC, abstractmethod

# =========================
# CLASE ABSTRACTA
# =========================
class Personaje(ABC):
    def __init__(self, nombre, vida):
        self.__nombre = nombre
        self.__vida = vida

    def get_nombre(self):
        return self.__nombre

    def get_vida(self):
        return self.__vida

    def set_vida(self, vida):
        self.__vida = vida

    @abstractmethod
    def atacar(self):
        pass


# =========================
# CLASES HEREDADAS
# =========================
class Jugador(Personaje):
    def __init__(self, nombre, vida, puntos):
        super().__init__(nombre, vida)
        self.__puntos = puntos

    def atacar(self):
        return f"{self.get_nombre()} golpea al enemigo"

    def get_puntos(self):
        return self.__puntos

    def sumar_puntos(self, cantidad):
        self.__puntos += cantidad


class Enemigo(Personaje):
    def __init__(self, nombre, vida, nivel):
        super().__init__(nombre, vida)
        self.__nivel = nivel

    def atacar(self):
        return f"{self.get_nombre()} lanza un ataque"

    def get_nivel(self):
        return self.__nivel


class JefeFinal(Enemigo):
    def __init__(self, nombre, vida, nivel, poder):
        super().__init__(nombre, vida, nivel)
        self.__poder = poder

    def atacar(self):
        return f"{self.get_nombre()} usa un ataque especial"

    def get_poder(self):
        return self.__poder


# =========================
# OTRA CLASE
# =========================
class Botiquin:
    def __init__(self, curacion):
        self.__curacion = curacion

    def aplicar(self, jugador):
        nueva_vida = jugador.get_vida() + self.__curacion
        jugador.set_vida(nueva_vida)


# =========================
# SISTEMA PRINCIPAL
# =========================
class SistemaVideojuego:
    def __init__(self):
        self.__personajes = []
        self.__botiquines = []

    def registrar_personaje(self, personaje):
        self.__personajes.append(personaje)

    def registrar_botiquin(self, botiquin):
        self.__botiquines.append(botiquin)

    def mostrar_personajes(self):
        if not self.__personajes:
            print("No hay personajes registrados.")
            return

        for i, personaje in enumerate(self.__personajes, 1):
            print(f"\n[{i}] {personaje.get_nombre()}")
            print(f"Vida: {personaje.get_vida()}")
            print(f"Ataque: {personaje.atacar()}")

            if isinstance(personaje, Jugador):
                print(f"Puntos: {personaje.get_puntos()}")
            elif isinstance(personaje, Enemigo) and not isinstance(personaje, JefeFinal):
                print(f"Nivel: {personaje.get_nivel()}")
            elif isinstance(personaje, JefeFinal):
                print(f"Nivel: {personaje.get_nivel()}")
                print(f"Poder: {personaje.get_poder()}")

    def promedio_vida_jugadores(self):
        jugadores = [p for p in self.__personajes if isinstance(p, Jugador)]
        if not jugadores:
            return 0

        suma = 0
        for jugador in jugadores:
            suma += jugador.get_vida()

        return suma / len(jugadores)

    def aplicar_botiquin_al_jugador(self, nombre):
        for personaje in self.__personajes:
            if isinstance(personaje, Jugador) and personaje.get_nombre().lower() == nombre.lower():
                if self.__botiquines:
                    self.__botiquines[0].aplicar(personaje)
                    return f"{personaje.get_nombre()} fue curado."
                return "No hay botiquines registrados."
        return "Jugador no encontrado."

    def mostrar_ataques(self):
        if not self.__personajes:
            print("No hay personajes registrados.")
            return

        for personaje in self.__personajes:
            print(personaje.atacar())


# =========================
# MENÚ
# =========================
def menu():
    sistema = SistemaVideojuego()

    while True:
        print("\n=== SISTEMA VIDEOJUEGO ===")
        print("1. Registrar información")
        print("2. Mostrar información registrada")
        print("3. Ejecutar acción propia del sistema")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            print("\n1. Jugador")
            print("2. Enemigo")
            print("3. Jefe final")
            tipo = input("¿Qué desea registrar? ")

            nombre = input("Nombre: ")
            vida = int(input("Vida: "))

            if tipo == "1":
                puntos = int(input("Puntos: "))
                jugador = Jugador(nombre, vida, puntos)
                sistema.registrar_personaje(jugador)
                print("Jugador registrado.")

            elif tipo == "2":
                nivel = int(input("Nivel: "))
                enemigo = Enemigo(nombre, vida, nivel)
                sistema.registrar_personaje(enemigo)
                print("Enemigo registrado.")

            elif tipo == "3":
                nivel = int(input("Nivel: "))
                poder = int(input("Poder: "))
                jefe = JefeFinal(nombre, vida, nivel, poder)
                sistema.registrar_personaje(jefe)
                print("Jefe final registrado.")

            else:
                print("Opción inválida.")

        elif opcion == "2":
            sistema.mostrar_personajes()

        elif opcion == "3":
            print("\n1. Calcular promedio de vida de jugadores")
            print("2. Mostrar ataques de todos los personajes")
            print("3. Aplicar botiquín a un jugador")

            accion = input("Seleccione una acción: ")

            if accion == "1":
                promedio = sistema.promedio_vida_jugadores()
                print(f"Promedio de vida de jugadores: {promedio}")

            elif accion == "2":
                sistema.mostrar_ataques()

            elif accion == "3":
                nombre = input("Nombre del jugador: ")
                botiquin = Botiquin(30)
                sistema.registrar_botiquin(botiquin)
                print(sistema.aplicar_botiquin_al_jugador(nombre))

            else:
                print("Acción inválida.")

        elif opcion == "4":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción inválida.")


if __name__ == "__main__":
    menu()
