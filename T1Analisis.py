import random

entrenador1 = None
pokemon1 = None
entrenador2 = None
pokemon2 = None
victorias = 0
derrotas = 0

class Entrenador:
     def __init__(self, nombreEntreador):
        self.nombreEntreador = nombreEntreador

class Pokemon:
    def __init__(self, nombrePokemon):
        self.nombrePokemon = nombrePokemon
        self.ataqueMax = random.randint(20, 100)
        self.vidaMax = random.randint(150, 400)
        self.vidaActual = self.vidaMax

    def recuperar(self):
        self.vidaActual = self.vidaMax
            

def crearEntrenadorPokemon(num):
    global entrenador1, entrenador2, pokemon1, pokemon2
    
    nombreEntrenador = input(f"Ingresar nombre del entrenador {num}: ")
    nombrePokemon = input("Ingrese el nombre de su pokemon: ")
    
    if num == 1:
        entrenador1 = Entrenador(nombreEntrenador)
        pokemon1 = Pokemon(nombrePokemon)
        print(f"\nEntrenador: {entrenador1.nombreEntreador} / Pokemon: {pokemon1.nombrePokemon}")
        print(f"Estadísticas de pokemon: Ataque máximo: {pokemon1.ataqueMax}, Vida: {pokemon1.vidaMax}\n")
    else:
        entrenador2 = Entrenador(nombreEntrenador)
        pokemon2 = Pokemon(nombrePokemon)
        print(f"\nEntrenador: {entrenador2.nombreEntreador} / Pokemon: {pokemon2.nombrePokemon}")
        print(f"Estadísticas de pokemon: Ataque máximo: {pokemon2.ataqueMax}, Vida: {pokemon2.vidaMax}\n")

def valorDeAtaque(num):
    if num == 1:
        return random.randint(0, pokemon1.ataqueMax)
    else:
        return random.randint(0, pokemon2.ataqueMax)

def defender(num, ataque):
    numeroalAzar = random.randint(1,6)
    
    if numeroalAzar == 6:
        ataque = 0
        print("0 daño")    
    if num == 1:
        pokemon1.vidaActual = pokemon1.vidaActual - ataque
        return pokemon1.vidaActual
    else:
        pokemon2.vidaActual = pokemon2.vidaActual - ataque
        return pokemon2.vidaActual
    
def Main():
    global victorias, derrotas
    print("Bienvenido a BATALLA POKEMON")
    crearEntrenadorPokemon(1)
    
    while True:
        opcion = input("Ingrese (P) para PELEAR o (F) para FINALIZAR. ").upper()
        
        if opcion == "P":
            pokemon1.recuperar()
            crearEntrenadorPokemon(2)
            turno = random.randint(1,2)
            
            while pokemon1.vidaActual > 0 and pokemon2.vidaActual > 0:
                if turno == 1:
                    print(f"\nTurno de {pokemon1.nombrePokemon}")
                    ataque = valorDeAtaque(1)
                    print(f"{pokemon1.nombrePokemon} ataca con {ataque} puntos.")
                    vida = defender(2, ataque)
                    print(f"Vida de {pokemon2.nombrePokemon}: {vida}")
                    turno = 2
                else:
                    print(f"\nTurno de {pokemon2.nombrePokemon}")
                    ataque = valorDeAtaque(2)
                    print(f"{pokemon2.nombrePokemon} ataca con {ataque} puntos.")
                    vida = defender(1, ataque)
                    print(f"Vida de {pokemon1.nombrePokemon}: {vida}")
                    turno = 1

            if pokemon1.vidaActual > 0:
                print(f"\n{entrenador1.nombreEntreador} y {pokemon1.nombrePokemon} GANARON la batalla")
                victorias += 1
            else:
                print(f"\n{entrenador2.nombreEntreador} y {pokemon2.nombrePokemon} GANARON la batalla")
                derrotas += 1

        elif opcion == "F":
            print("\n=== Fin del juego ===")
            print(f"Entrenador: {entrenador1.nombreEntreador}")
            print(f"Pokémon: {pokemon1.nombrePokemon}")
            print(f"Ataque máximo: {pokemon1.ataqueMax}")
            print(f"Vida máxima: {pokemon1.vidaMax}")
            print(f"Victorias: {victorias}, Derrotas: {derrotas}")
            break
        else:
            print("Opción inválida, elija P o F.")


if __name__ == "__main__":
    Main()









    