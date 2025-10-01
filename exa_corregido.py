from os import system 
class Animales: 
    def __init__(self):
        pass
    def sonido(self):
        return ""
    def descripcion(self):
        return ""

class Perro(Animales):
    def sonido(self):
        return "Guau,guau"
    def descripcion(self):
        return "Soy un perro, un animal domestico"
class Gato(Animales):
    def sonido(self):
        return "Miau,Miau"
    def descripcion(self):
        return "Soy un animal independiente y agil"
class Perico(Animales):
    def sonido(self):
        return "Poli quiere una galleta"
    def descripcion(self):
        return "Soy un ave, un animal que puede volar"




def main():

    while True:
        try:
            opciones = int(input(" == Seleccione un animal ==\n1) Perro\n2) Gato\n3) Perico\n Ingrse una opcion: "))
            break
        except:
            print("Opción no válida, se espera un valor de tipo entero")

    match opciones:
        case 1:
            
            perro1 = Perro()
           
            print(f"Descripcion: {perro1.descripcion()}")
            print(f"El sonido que emito es: {perro1.sonido()}")

        case 2:
            gato = Gato()
            print(f"Descripcion: {gato.descripcion()}")
            print(f"El sonido que emito es: {gato.sonido()}")
        case 3:
            perico = Perico()
            print(f"Descripcion: {perico.descripcion()}")
            print(f"El sonido que emito es: {perico.sonido()}")
        case 4:
            return 0
    repetir_menu = int(input("Desea escoger otro animal 1) Si - 2) No : "))
    if(repetir_menu == 1):
        system("cls") 
        return main()
    else:
        return 0



if __name__ == "__main__":
    main()
