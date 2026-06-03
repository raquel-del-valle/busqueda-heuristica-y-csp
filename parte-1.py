import sys
from constraint import Problem


def read_binairo_instance(filename):
    """lee una instancia del fichero de entrada y devuelve:
            n: tamaño de la cuadrícula (n x n)
            initial_grid: matriz n x n con valores:
                '·' = vacío
                'O' = blanco (0)
                'X' = negro (1)
    """
    with open(filename, 'r') as f:
        lines = [line.strip() for line in f.readlines() if line.strip()]

    n = len(lines)
    grid = []
    for line in lines:
        row = list(line.replace(" ", ""))   #elimina espacios si existen
        grid.append(row)
    return n, grid


def show_grid(grid, n):
    """Muestra la cuadrícula de forma visual"""
    print("+---" * n + "+")
    for row in grid:
        print("|", end='')
        for cell in row:
            display_cell = ' ' if cell == '.' else cell
            print(f" {display_cell} |", end='')
        print()
        print("+---" * n + "+")


def validate_initial_grid(initial_grid, n):
    """
        Valida que la instancia inicial no viole restricciones básicas:
            No más de n/2 blancos o negros en ninguna fila/columna
            No hay 3 iguales consecutivos
    """
    # Validar R2: filas
    for i in range(n):
        row = initial_grid[i]
        count_O = row.count('O')
        count_X = row.count('X')

        # Más de la mitad de O o de X hace imposible el balance
        if count_O > n / 2:
            print(f"\nError: la fila {i} tiene {count_O} 'O' (blancos), pero el máximo permitido son {n // 2}")
            sys.exit(1)
        if count_X > n / 2:
            print(f"\nError: la fila {i} tiene {count_X} 'X' (negros), pero el máximo permitido son {n // 2}")
            sys.exit(1)

    # Validar R2: columnas
    for j in range(n):
        col = [initial_grid[i][j] for i in range(n)]
        count_O = col.count('O')
        count_X = col.count('X')

        # Más de la mitad de O o de X hace imposible el balance
        if count_O > n / 2:
            print(f"\nError: la columna {j} tiene {count_O} 'O' (blancos), pero el máximo permitido son {n // 2}")
            sys.exit(1)
        if count_X > n / 2:
            print(f"\nError: la columna {j} tiene {count_X} 'X' (negros), pero el máximo permitido son {n // 2}")
            sys.exit(1)

    # Validar R3: no 3 iguales seguidos en filas
    for i in range(n):
        row = initial_grid[i]
        for k in range(n-2):
            if row[k] == row[k+1] == row[k+2] and row[k] in ['O', 'X']:
                print("\nError: La fila {i} ya contiene 3 '{row[k]}' consecutivos lo que viola la 3º restricción")
                sys.exit(1)

    # Validar R3: no 3 iguales seguidos en columnas
    for j in range(n):
        for k in range(n-2):
            c1 = initial_grid[k][j]
            c2 = initial_grid[k+1][j]
            c3 = initial_grid[k+2][j]
            if c1 == c2 == c3 and c1 in ['O', 'X']:
                print("\nError: La columna {j} ya contiene 3 '{c1}' consecutivos lo que viola la 3º restricción")
                sys.exit(1)


def create_binairo_problem(n, initial_grid):
    """
        Crea y configura el problema CSP para BINAIRO
        Variables: x_ij para cada casilla (i, j)
        Dominio: 
            {0, 1} si la casilla está vacía ('.')
            {0} si la casilla tiene 'O' (blanco)
            {1} si la casilla tiene 'X' (negro)
        
        Restricciones:
            R1: No debe quedar ninguna posición vacía
            R2: El número de discos blancos y negros en cada fila, y en cada columna, debe ser el mismo
            R3: No es posible disponer más de dos discos del mismo color consecutivamente en una fila o columna
    """
    problem = Problem()

    # -------------------- VARIABLES Y DOMINIOS --------------------
    # Creamos 1 variable por cada casilla (i, j)
    for i in range(n):
        for j in range(n):
            var_name = f"x_{i}_{j}"
            cell_value = initial_grid[i][j]

            if cell_value == '.':
                #Casilla vacía: puede ser 0 (banco) o 1 (negro)
                problem.addVariable(var_name, [0, 1])
            elif cell_value == 'O':
                # Casilla con blanco: solo puede ser 0
                problem.addVariable(var_name, [0])
            elif cell_value == 'X':
                # Casilla con negro: solo puede ser 1
                problem.addVariable(var_name, [1])

    # -------------------- R2: Mismo número blancos (0) y negros (1) por cada fila/columna --------------------
    # Para cada fila: suma de valores = n/2 (mitad blancos, mitad negros)
    for i in range(n):
        row_vars = [f"x_{i}_{j}" for j in range(n)]
        problem.addConstraint(
            lambda *values: sum(values) == n / 2, row_vars
        )

    # Para cada columna: suma de valores = n/2 (mitad blancos, mitad negros)
    for j in range(n):
        col_vars = [f"x_{i}_{j}" for i in range(n)]
        problem.addConstraint(
            lambda *values: sum(values) == n / 2, col_vars
        )

    # -------------------- R3: No más de 2 casillas seguidas del mismo color --------------------
    # No puede haber tres 0s consecutivos (tres blancos)
    # No puede haber tres 1s consecutivos (tres negros)

    # Para filas
    for i in range(n):
        for k in range(n - 2):          # k va de 0 a n-3
            three_vars = [f"x_{i}_{k}", f"x_{i}_{k+1}", f"x_{i}_{k+2}"]
            # La suma de 3 consecutivos debe ser 1 o 2
            problem.addConstraint(
                lambda a, b, c: (a + b + c) in [1, 2], three_vars
            )

    # Para columnas
    for j in range(n):
        for k in range(n - 2):          # k va de 0 a n-3
            three_vars = [f"x_{k}_{j}", f"x_{k+1}_{j}", f"x_{k+2}_{j}"]
            # La suma de 3 consecutivos debe ser 1 o 2
            problem.addConstraint(
                lambda a, b, c: (a + b + c) in [1, 2], three_vars
            )

    return problem


def solution_to_grid(solution, n):
    """Convierte el diccionario de solución en la salida legible"""
    grid = []
    for i in range(n):
        row = []
        for j in range(n):
            value = solution[f"x_{i}_{j}"]
            symbol = 'O' if value == 0 else 'X'
            row.append(symbol)
        grid.append(row)
    return grid


def save_solution(filename, n, initial_grid, solution_grid):
    """
        Guarda en el fichero de salida:
            la instancia original
            una línea en blanco
            la solución encontrada
    """
    with open(filename, 'w') as f:
        # escribir instancia original
        f.write("+---" * n + "+\n")
        for row in initial_grid:
            f.write("|")
            for cell in row:
                f.write(f" {cell} |")
            f.write("\n")
            f.write("+---" * n + "+\n")
        
        f.write("\n")

        # escribir solución
        f.write("+---" * n + "+\n")
        for row in solution_grid:
            f.write("|")
            for cell in row:
                f.write(f" {cell} |")
            f.write("\n")
            f.write("+---" * n + "+\n")


# -------------------- MAIN --------------------
if __name__ == '__main__':
    # Verificar argumentos de línea de comandos
    if len(sys.argv) != 3:
        print("Uso: python parte-1.py <fichero-entrada> <fichero-salida>")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    # Leer la instancia
    n, initial_grid = read_binairo_instance(input_file)

    # Valizar dimensión par
    if n % 2 != 0:
        print(f"\nError: La dimensión n = {n} es impar.")
        print(f"\nBIANIRO requiere mismo número de blancos que de negros por lo que el tablero debe tener dimensión par")
        sys.exit(1)

    # Validar matriz cuadrada
    row_lengths = [len(row) for row in initial_grid]
    if any(length != n for length in row_lengths):
        print(f"\nError: La instancia no es cuadrada {n}x{n}.")
        sys.exit(1)
    
    # Validar restricciones en la entrada
    validate_initial_grid(initial_grid, n)

    # Mostrar instancia inicial
    show_grid(initial_grid, n)

    # Resolver el problema CSP
    problem = create_binairo_problem(n, initial_grid)
    solutions = problem.getSolutions()

    # Mostrar número de soluciones
    num_solutions = len(solutions)
    print(f"\n# {num_solutions} soluciones encontradas")

    # Mostrar la primera solución
    if num_solutions > 0:
        solution_grid = solution_to_grid(solutions[0], n)
        show_grid(solution_grid, n)

        # Guardar en fichero de salida
        save_solution(output_file, n, initial_grid, solution_grid)