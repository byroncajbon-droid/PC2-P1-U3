import pyfiglet
Titulo = pyfiglet.figlet_format("Byron Bolaj")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTCYAN_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Se crea la clase llamda Estudiante
class Estudiante():
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

    # Imprime los datos de nombre y nota
    def imprimir(self):
        print(f"😉 Nombre: {self.nombre} \n👌 Nota: {self.nota}")

    # Muestra si has aprobado o no
    def resultados(self):
        if self.nota >= 60:
            print("😃 ¡Has APROBADO!")
        else:
            print("😼 ¡Has REPROBADO!")

# Crear el primer onjeto Estudiante
estudiante1 = Estudiante("Byron", 60)
estudiante1.imprimir()
estudiante1.resultados()
