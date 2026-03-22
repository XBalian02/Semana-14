def es_par_o_impar(numero):
    if numero % 2 == 0:
        return "par"
    else:
        return "impar"

print("=== VERIFICADOR DE NÚMEROS ===\n")

num = int(input("Ingrese un número entero: "))

resultado = es_par_o_impar(num)

print(f"\nEl número {num} es {resultado}.")