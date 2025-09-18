def suma():
    print(" FUNCIÓN SUMA EN PYTHON")
    try:
        a = float(input("Ingresa el primer número: "))
        b = float(input("Ingresa el segundo número: "))
        resultado = a + b
        print("La suma es:", resultado)
    except ValueError:
        print("Error: por favor ingresa solo números válidos.")


suma()
