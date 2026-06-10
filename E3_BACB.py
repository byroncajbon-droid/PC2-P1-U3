import pyfiglet
Titulo = pyfiglet.figlet_format("Byron Bolaj")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTCYAN_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Definicion de la clase Persona
class Persona:
    def __init__(self, n, e):
        self.nombre = n # Asigna el nombre recibido
        self.edad = e # Asigna la edad recibida

    def cumpleaños(self):
        self.edad += 1 # incrementa la edad en 1

p = Persona(input("😁 Ingrese nombre: "), int(input("😉Ingrese edad: ")))

# Llama dos veces al metodo cumpleaños para sumar 2 años
p.cumpleaños()
p.cumpleaños()

# Muestra el resultado con un mensaje bien formado
print(f"😁 {p.nombre} cumple {p.edad} años")