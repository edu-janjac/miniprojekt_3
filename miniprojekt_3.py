import turtle

def rita_kvadrat(t, sida, färg):
    t.pencolor(färg)
    for _ in range(4):
        t.forward(sida)
        t.left(90)


def rita_triangel(t, sida, färg):
    t.pencolor(färg)
    for _ in range(3):
        t.forward(sida)
        t.left(120)


def rita_cirkel(t, radie, färg):
    t.pencolor(färg)
    t.circle(radie)


def rita_blomma(t, kronblad, sida, färg):
    vinkel = 360 / kronblad
    for _ in range(kronblad):
        rita_kvadrat(t, sida, färg)
        t.left(vinkel)


def huvudprogram():
    t = turtle.Turtle()
    t.speed(5)

    while True:
        print("\n--- TURTLE MÖNSTER ---")
        print("1. Rita kvadrat")
        print("2. Rita triangel")
        print("3. Rita cirkel")
        print("4. Rita blomma")
        print("5. Avsluta")

        val = input("Välj: ")

        if val == "1":
            sida = int(input("Sida: "))
            farg = input("Färg (engelska): ")
            rita_kvadrat(t, sida, farg)

        elif val == "2":
            sida = int(input("Sida: "))
            farg = input("Färg (engelska): ")
            rita_triangel(t, sida, farg)

        elif val == "3":
            radie = int(input("Radie: "))
            farg = input("Färg (engelska): ")
            rita_cirkel(t, radie, farg)

        elif val == "4":
            kronblad = int(input("Antal kronblad: "))
            sida = int(input("Sida: "))
            farg = input("Färg (engelska): ")
            rita_blomma(t, kronblad, sida, farg)

        elif val == "5":
            turtle.done()
            break

        else:
            print("Ogiltigt val, försök igen.")


if __name__ == "__main__":
    huvudprogram()