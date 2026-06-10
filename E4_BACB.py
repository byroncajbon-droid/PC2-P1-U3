import pyfiglet
Titulo = pyfiglet.figlet_format("Byron Bolaj")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTCYAN_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Clase base Fabrica
class Fabrica():
    def __init__(self, llantas, color, precio):
        self._llantas = llantas
        self._color = color
        self._precio = precio

class Moto(Fabrica):
    def cantidad(self):
        print("🤖 La cantidad de llantas: {}\n 🙀 El color es: {}\n 🤔 El precio es: {}".format(
                self._llantas, self._color, self._precio))

class Carro(Fabrica):
    def cantidad(self):
        print("😼La cantidad de llantas: {}\n 😃El color es {}\n 🙌El precio es: {}".format(
                    self._llantas, self._color, self._precio))

# Crear objeto tipo Moto
print("OBJETO = moto")
moto = Moto(2, "Gris", "Q.200")
moto.cantidad()

# Crear objeto tipo Carro
print("\nOBJETO = carro")
carro = Carro(4, "Negro", "Q.600")
carro.cantidad()