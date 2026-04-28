filas = int(input("¿Cuántas filas quieres? "))

for i in range(1, filas + 1):
    linea = ""
    for j in range(1, i + 1):
        linea += str(j) + " "
    print(linea.strip())
7