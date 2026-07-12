#PRINCIPIO = VARIABLES
import random

seguir = "si"

while seguir == "si":
    num1 = random.randint(1, 6)
    num2 = random.randint(1, 6)
    num3 = random.randint(1, 6)
    nums = num1 + num2 + num3

    print(num1, "<--- 1er dado")
    print(num2, "<--- 2do dado")
    print(num3, "<--- 3er dado")
    print("La suma de los numeros es de:", nums)

    # VERIFICACION DE JUGADAS
    if nums == 7:
        print("Numero de la suerte")
    elif nums % 2 == 0 and nums > 3:
        print("Buena Jugada")
    elif nums >= 8:
        print("Mala suerte")

    seguir = input("Desea tirar de nuevo? (si/no):")

    if seguir == "no":
        break