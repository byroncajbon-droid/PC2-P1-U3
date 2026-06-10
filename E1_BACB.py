import pyfiglet
Titulo = pyfiglet.figlet_format("Byron Bolaj")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTCYAN_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)


#Crear una clase Alumno con nombre y promedio en Python

# Se define la clase Llamada Alumno

class Alumno:
# Metodo constructor que se ejecuta automaticamente al crear un nuevo objeto
    def __init__(self, nombre, promedio):

        # Se crea un atributo llamado 'nombre' y se le asigna el valor recibido por parametro
        self.nombre = nombre
        # Se crea un atributo llamado 'promedio' y se le asigna el valor recibido por parametro
        self.promedio = promedio

    # Metodo para obtener el nombre del alumno (getter)
    def obtener_nombre(self):
        return self.nombre # Devuelve el nombre almacenado en el atributo

    # Método para obtener el promedio del alumno (getter)
    def obtener_promedio(self): 
        return self.promedio # Devuelve el promedio almacenado

    # Metodo para modificar el promedio del alumno (setter)
    def cambiar_promedio(self, nuevo_promedio):
        self.promedio = nuevo_promedio # Se actualiza el valor del atributo 'promedio'

# Se solicita al usuario que ingrese el su nombre
nombre_ingresado = input("😊Ingrese el nombre del alumno: ")


# Se solicita al usuario que ingrese el promedio del alumno, convirtiéndolo a float
promedio_ingresado = float(input("👌Ingrese el promedio del alumno: "))

# Se crea un objeto de la clase Alumno con los datos ingresados por el usuario
alumno1 = Alumno(nombre_ingresado, promedio_ingresado)

# Se muestra el nombre del alumno usando el metodo obtener_nombre()
print("🙂 Nombre del alumno:", alumno1.obtener_nombre())

# Se muestra el promedio del alumno usando el método obtener_promedio()
print("🤔 Promedio del alumno:", alumno1.obtener_promedio())

# Se solicita un nuevo promedio al usuario para modificar el dato existente
nuevo_promedio = float(input("🤞 Ingrese un nuevo promedio para el alumno: "))

# Se llama al metodo cambiar promedio para actualizar el promedio del alumno
alumno1.cambiar_promedio(nuevo_promedio)

# Se muestra el nuevo promedio actualizado
print("😂 Nuevo promedio actualizado:", alumno1.obtener_promedio())