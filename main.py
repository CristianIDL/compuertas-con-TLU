import matplotlib.pyplot as plt
import numpy as np

# Parte 1
def tlu(v_entrada, v_pesos, bias, umbral):
    
    # Inicializamos la sumatoria con el valor del bias
    sumatoria = bias

    for i in range(len(v_entrada)):
        sumatoria += (v_entrada[i] * v_pesos[i])
        #print(f"\tIteración {i+1}: sumatoria = {sumatoria} (entrada: {v_entrada[i]}, peso: {v_pesos[i]})")

    return 1 if sumatoria >= umbral else 0


def AND(x1, x2):
    return tlu([x1, x2], [1, 1], -1.5, umbral=0)

def OR(x1, x2):
    return tlu([x1, x2], [1, 1], 0, umbral=1)

def NOT(x):
    return tlu([x], [-1], 0.5, umbral=0)

def NAND(x1, x2):
    return NOT(AND(x1, x2))

def NOR(x1, x2):
    return NOT(OR(x1, x2))

def XOR(x1, x2):
    return AND(OR(x1, x2), NAND(x1, x2))

def tabla_verdad(compuerta):
    table = [[0, 0], [0, 1], [1, 0], [1, 1]]

    print(f"\nTabla de verdad para {compuerta}:")

    if compuerta == "NOT":
        print("| x1 | Output |")
        for x1 in [0, 1]:
            print(f"| {x1}  | {NOT(x1)}      |")
        return

    print("| x1 | x2 | Output |")

    for x1, x2 in table:
        if compuerta == "AND":
            print(f"| {x1}  | {x2}  | {AND(x1, x2)}      |")
        elif compuerta == "OR":
            print(f"| {x1}  | {x2}  | {OR(x1, x2)}      |")
        elif compuerta == "NAND":
            print(f"| {x1}  | {x2}  | {NAND(x1, x2)}      |")
        elif compuerta == "NOR":
            print(f"| {x1}  | {x2}  | {NOR(x1, x2)}      |")
        elif compuerta == "XOR":
            print(f"| {x1}  | {x2}  | {XOR(x1, x2)}      |")

# PARTE 4

def CUSTOM(x1, x2, x3):
    return AND(NOT(x1), XOR(x2, x3))

def tabla_verdad_custom():
    entradas = [
        [0, 0, 0], [0, 0, 1], [0, 1, 0], [0, 1, 1],
        [1, 0, 0], [1, 0, 1], [1, 1, 0], [1, 1, 1]
    ]

    print("\nTabla de verdad para función personalizada:")
    print("| x1 | x2 | x3 | Output |")
    for x1, x2, x3 in entradas:
        print(f"| {x1}  | {x2}  | {x3}  | {CUSTOM(x1, x2, x3)}      |")

# PARTE 5

def graficar_frontera(compuerta, funcion, pesos=None, bias=None):
    fig, ax = plt.subplots(figsize=(5, 5))
    
    entradas = [[0,0], [0,1], [1,0], [1,1]]
    
    for x1, x2 in entradas:
        salida = funcion(x1, x2)
        color = 'green' if salida == 1 else 'red'
        ax.scatter(x1, x2, color=color, s=200, zorder=5)
        ax.annotate(str(salida), (x1, x2), textcoords="offset points",
                    xytext=(10, 5), fontsize=12)
    
    # Frontera de decisión: w1·x1 + w2·x2 + bias = 0
    # Despejando x2: x2 = (-w1·x1 - bias) / w2
    if pesos and bias is not None and compuerta != "XOR":
        x1_vals = np.linspace(-0.5, 1.5, 100)
        x2_vals = (-pesos[0] * x1_vals - bias) / pesos[1]
        ax.plot(x1_vals, x2_vals, 'b--', label='Frontera de decisión')
    else:
        ax.text(0.5, 0.5, 'No separable\nlinealmente',
                ha='center', va='center', fontsize=10,
                color='blue', transform=ax.transAxes)
    
    ax.set_xlim(-0.5, 1.5)
    ax.set_ylim(-0.5, 1.5)
    ax.set_xlabel('x1')
    ax.set_ylabel('x2')
    ax.set_title(f'Frontera de decisión: {compuerta}')
    ax.legend(handles=[
        plt.Line2D([0],[0], marker='o', color='w', markerfacecolor='green',
                   markersize=10, label='Salida = 1'),
        plt.Line2D([0],[0], marker='o', color='w', markerfacecolor='red',
                   markersize=10, label='Salida = 0'),
    ])
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(f'frontera_{compuerta}.png')
    plt.show()

def graficar_parte5():
    # Pesos y bias de cada compuerta para dibujar la línea
    graficar_frontera("AND",  AND,  pesos=[1, 1],  bias=-1.5)
    graficar_frontera("OR",   OR,   pesos=[1, 1],  bias=-0.5)
    graficar_frontera("NAND", NAND, pesos=[-1, -1], bias=1.5)
    graficar_frontera("NOR",  NOR,  pesos=[-1, -1], bias=0.5)
    graficar_frontera("XOR",  XOR)  # No lineal, sin frontera recta


def main():

    v_entrada = [1, 1]
    v_pesos = [0.5, 0.5]
    bias = 0

    print("Datos de entrada:")
    print("- Vector de entrada:", v_entrada)
    print("- Vector de pesos:", v_pesos)
    print("- Bias:", bias)

    print("\nCalculando la TLU...")
    sumatoria = tlu(v_entrada, v_pesos, bias, umbral=0)
    print("\nResultado de la TLU:", sumatoria)

    print("\nGenerando tablas de verdad para las compuertas lógicas (Parte 3):")
    tabla_verdad("AND")
    tabla_verdad("OR")
    tabla_verdad("NOT")

    print("\nGenerando tablas de verdad para las compuertas compuestas (Parte 4):")
    tabla_verdad("NAND")
    tabla_verdad("NOR")
    tabla_verdad("XOR")

    print("\nGenerando tabla de verdad para la función personalizada (Parte 5):")
    print("\tCreamos la función personalizada utilizando compuertas lógicas")
    print("\tCUSTOM(x1, x2, x3) = AND(NOT(x1), XOR(x2, x3))")
    tabla_verdad_custom()

    print("\nGraficando fronteras de decisión (Parte 5):")
    graficar_parte5()

if __name__ == "__main__":
    main()
    