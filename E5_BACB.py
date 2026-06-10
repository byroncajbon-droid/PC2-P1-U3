import pyfiglet
Titulo = pyfiglet.figlet_format("Byron Bolaj")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTCYAN_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Clase base Marino
class Marino():
    def hablar(self):
        print(" 🐳 Hola soy un animal marino!")

class Pulpo(Marino):
    def hablar(self):
        print(" 🐙 Hola soy un pulpo!")

class Foca(Marino):
    def hablar(self, mensaje):
        self.mensaje = mensaje
        print(mensaje)

marino = Marino()
marino.hablar()

pulpo = Pulpo()
pulpo.hablar()

foca = Foca()
foca.hablar(" 🦭 Hola soy una foca!")