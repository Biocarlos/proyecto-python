from functools import reduce
import math

# 1. Diccionario de frecuencia de letras en una cadena (sin espacios)
def letter_frequency(text: str) -> dict:
    """
    Devuelve un diccionario con la frecuencia de cada letra en la cadena,
    ignorando los espacios.
    """
    clean_text = text.replace(" ", "")
    freq = {}
    for char in clean_text:
        # Si el caracter ya existe, suma 1; si no, inicializa en 0 y suma 1
        freq[char] = freq.get(char, 0) + 1
    return freq

# 2. Doblar valores en una lista (usando map)
def double_values(numbers: list) -> list:
    """
    Devuelve una nueva lista con el doble del valor de cada elemento de la lista de entrada.
    """
    return list(map(lambda x: x * 2, numbers))

# 3. Filtrar palabras que contienen una palabra objetivo
def filter_containing_words(words: list, target: str) -> list:
    """
    Devuelve una lista de palabras de la lista original que contienen la palabra objetivo.
    """
    return [word for word in words if target in word]

# 4. Diferencia entre valores de dos listas (usando map)
def list_difference(list1: list, list2: list) -> list:
    """
    Calcula la diferencia entre los valores de dos listas elemento por elemento.
    Asume que las listas tienen la misma longitud.
    """
    return list(map(lambda x, y: x - y, list1, list2))

# 5. Tupla de estado de calificación del estudiante
def evaluate_grades(grades: list, passing_grade: float = 5) -> tuple:
    """
    Calcula el promedio de las notas y determina si está aprobado o suspenso.
    Devuelve una tupla (promedio, estado).
    """
    if not grades:
        return (0.0, "suspenso")
    
    avg = sum(grades) / len(grades)
    status = "aprobado" if avg >= passing_grade else "suspenso"
    return (avg, status)

# 6. Factorial recursivo
def factorial_recursive(n: int) -> int:
    """
    Calcula el factorial de un número de manera recursiva.
    """
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos")
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)

# 7. Lista de tuplas a lista de cadenas (usando map)
def tuples_to_strings(tuple_list: list) -> list:
    """
    Convierte una lista de tuplas en una lista de cadenas.
    """
    return list(map(lambda t: str(t), tuple_list)) 

# 8. División con manejo de excepciones
def interactive_division():
    """
    Pide al usuario dos números e intenta dividirlos.
    Maneja entradas no numéricas y división por cero.
    """
    try:
        num1 = float(input("Ingrese el primer número: "))
        num2 = float(input("Ingrese el segundo número: "))
        result = num1 / num2
        print(f"La división fue exitosa. Resultado: {result}")
    except ValueError:
        print("Error: Por favor, ingrese valores numéricos válidos.")
    except ZeroDivisionError:
        print("Error: No se puede dividir por cero.")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

# 9. Filtrar mascotas prohibidas (usando filter)
def filter_pets(pets: list) -> list:
    """
    Devuelve una nueva lista excluyendo las mascotas prohibidas en España.
    """
    prohibited = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    # Filtra las mascotas que NO están en la lista de prohibidas
    return list(filter(lambda pet: pet not in prohibited, pets))

# 10. Promedio de lista con excepción de lista vacía
class EmptyListError(Exception):
    pass

def strict_average(numbers: list) -> float:
    """
    Calcula el promedio de una lista de números. Lanza EmptyListError si está vacía.
    """
    if not numbers:
        raise EmptyListError("La lista está vacía, no se puede calcular el promedio.")
    return sum(numbers) / len(numbers)

# 11. Entrada de edad con validación (0-120)
def interactive_age():
    """
    Pide al usuario su edad y valida que sea numérica y esté entre 0 y 120.
    """
    try:
        age = int(input("Introduzca su edad: "))
        if age < 0 or age > 120:
            raise ValueError("La edad debe estar entre 0 y 120.")
        print(f"Edad válida: {age}")
    except ValueError as e:
        print(f"Error: {e}")

# 12. Longitud de palabras en una frase (usando map)
def word_lengths(phrase: str) -> list:
    """
    Devuelve una lista con la longitud de cada palabra en la frase.
    """
    words = phrase.split()
    return list(map(len, words))

# 13. Tuplas Mayúscula/Minúscula para caracteres únicos (map, filter/set)
def unique_upper_lower(chars: str) -> list:
    """
    Devuelve una lista de tuplas (mayúscula, minúscula) para caracteres únicos.
    """
    unique_chars = set(chars)
    return list(map(lambda c: (c.upper(), c.lower()), unique_chars))

# 14. Palabras que comienzan con una letra específica (usando filter)
def words_starting_with(words: list, letter: str) -> list:
    """
    Devuelve las palabras que comienzan con la letra especificada.
    """
    return list(filter(lambda w: w.lower().startswith(letter.lower()), words))

# 15. Lambda sumar 3
add_three = lambda x: x + 3

# 16. Palabras más largas que n (usando filter)
def words_longer_than(text: str, n: int) -> list:
    """
    Devuelve una lista de palabras del texto que son más largas que n.
    """
    words = text.split()
    return list(filter(lambda w: len(w) > n, words))

# 17. Lista de dígitos a número (usando reduce)
def digits_to_number(digits: list) -> int:
    """
    Convierte una lista de dígitos [5, 7, 2] en un número 572.
    """
    return reduce(lambda x, y: x * 10 + y, digits)

# 18. Filtrar estudiantes con calificación >= 90
def get_excellent_students(students: list) -> list:
    """
    Filtra los estudiantes (diccionarios) con calificación >= 90.
    """
    return list(filter(lambda s: s.get('calificación', 0) >= 90, students))

# 19. Lambda filtrar números impares
is_odd = lambda x: x % 2 != 0
def filter_odds(numbers: list) -> list:
    """
    Filtra los números impares de una lista.
    """
    return list(filter(is_odd, numbers))

# 20. Filtrar enteros de una lista mixta
def filter_integers(mixed_list: list) -> list:
    """
    Devuelve solo los valores enteros de una lista mixta.
    """
    return list(filter(lambda x: isinstance(x, int), mixed_list))

# 21. Cubo de un número (lambda)
cube = lambda x: x ** 3

# 22. Producto de los valores de una lista (usando reduce)
def product_of_list(numbers: list) -> float:
    """
    Calcula el producto de todos los valores en la lista.
    """
    return reduce(lambda x, y: x * y, numbers) if numbers else 0

# 23. Concatenar lista de palabras (usando reduce)
def concat_words(words: list) -> str:
    """
    Concatena una lista de palabras en una sola cadena.
    """
    return reduce(lambda x, y: x + " " + y, words) if words else ""

# 24. Diferencia total de valores (usando reduce)
def total_difference(numbers: list) -> float:
    """
    Calcula la diferencia de los valores secuencialmente.
    """
    return reduce(lambda x, y: x - y, numbers) if numbers else 0

# 25. Contar caracteres en una cadena
def count_chars(text: str) -> int:
    """
    Cuenta el total de caracteres en una cadena.
    """
    return len(text)

# 26. Lambda módulo
modulo = lambda x, y: x % y

# 27. Promedio de lista (simple)
def calculate_average(numbers: list) -> float:
    """
    Calcula el promedio de una lista de números.
    """
    return sum(numbers) / len(numbers) if numbers else 0

# 28. Primer duplicado en lista
def first_duplicate(items: list):
    """
    Devuelve el primer elemento duplicado encontrado.
    """
    seen = set()
    for item in items:
        if item in seen:
            return item
        seen.add(item)
    return None

# 29. Enmascarar cadena excepto los últimos 4 caracteres
def mask_string(text: str) -> str:
    """
    Enmascara todos los caracteres con '#' excepto los últimos 4.
    """
    s_text = str(text)
    if len(s_text) <= 4:
        return s_text
    return "#" * (len(s_text) - 4) + s_text[-4:]

# 30. Verificación de anagramas
def are_anagrams(word1: str, word2: str) -> bool:
    """
    Determina si dos palabras son anagramas.
    """
    return sorted(word1.replace(" ", "").lower()) == sorted(word2.replace(" ", "").lower())

# 31. Buscar nombre en lista con excepción
def search_name_interactive():
    """
    Pide al usuario una lista de nombres y un nombre a buscar.
    """
    try:
        names_input = input("Ingrese nombres separados por coma: ")
        names = [n.strip() for n in names_input.split(",")]
        target = input("Ingrese nombre a buscar: ")
        
        if target in names:
            print(f"{target} fue encontrado.")
        else:
            raise ValueError(f"{target} no está en la lista.")
    except Exception as e:
        print(f"Error: {e}")

# 32. Buscar trabajo de empleado
def find_employee_job(name: str, employees: list) -> str:
    """
    Busca el puesto de trabajo de un empleado por su nombre.
    """
    for emp in employees:
        if emp.get('nombre') == name:
            return emp.get('puesto')
    return "La persona no trabaja aquí"

# 33. Lambda suma de elementos correspondientes
sum_lists = lambda l1, l2: list(map(lambda x, y: x + y, l1, l2))

# 34. Clase Arbol
class Arbol:
    def __init__(self, tronco=1):
        self.tronco = tronco
        self.ramas = []

    def crecer_tronco(self):
        self.tronco += 1

    def nueva_rama(self):
        self.ramas.append(1)

    def crecer_ramas(self):
        self.ramas = [r + 1 for r in self.ramas]

    def quitar_rama(self, index: int):
        if 0 <= index < len(self.ramas):
            self.ramas.pop(index)
        else:
            print("Índice de rama inválido")

    def info_arbol(self):
        return {
            "longitud_tronco": self.tronco,
            "numero_ramas": len(self.ramas),
            "longitud_ramas": self.ramas
        }

def demonstrate_arbol():
    print("\n--- Demostración Árbol ---")
    arbol = Arbol()
    print("1. Crear un árbol.", arbol.info_arbol())
    arbol.crecer_tronco()
    print("2. Crecer tronco.", arbol.info_arbol())
    arbol.nueva_rama()
    print("3. Nueva rama.", arbol.info_arbol())
    arbol.crecer_ramas()
    print("4. Crecer ramas.", arbol.info_arbol())
    arbol.nueva_rama()
    arbol.nueva_rama()
    print("5. 2 nuevas ramas.", arbol.info_arbol())
    arbol.quitar_rama(2) 
    print("6. Quitar rama pos 2.", arbol.info_arbol())
    print("7. Info:", arbol.info_arbol())

# 35. Clase UsuarioBanco
class UsuarioBanco:
    def __init__(self, nombre: str, saldo: float, cuenta_corriente: bool):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente

    def retirar_dinero(self, cantidad: float):
        if cantidad > self.saldo:
            raise ValueError("Fondos insuficientes")
        self.saldo -= cantidad

    def transferir_dinero(self, otro_usuario, cantidad: float):
        if self.saldo < cantidad:
            raise ValueError("Fondos insuficientes para transferir")
        self.retirar_dinero(cantidad)
        otro_usuario.agregar_dinero(cantidad)

    def agregar_dinero(self, cantidad: float):
        self.saldo += cantidad

def demonstrate_banco():
    print("\n--- Demostración Banco ---")
    alicia = UsuarioBanco("Alicia", 100, True)
    bob = UsuarioBanco("Bob", 50, True)
    
    print(f"Estado inicial: Alicia={alicia.saldo}, Bob={bob.saldo}")
    
    bob.agregar_dinero(20)
    print(f"Bob agrega 20: Bob={bob.saldo}")
    
    try:
        bob.transferir_dinero(alicia, 80)
        print("Transferencia Bob->Alicia exitosa")
    except ValueError as e:
        print(f"Error transferencia Bob->Alicia: {e}")
        
    alicia.retirar_dinero(50)
    print(f"Alicia retira 50: Alicia={alicia.saldo}")

# 36. Procesar texto con opciones
def contar_palabras(texto: str) -> dict:
    words = texto.split()
    freq = {}
    for w in words:
        freq[w] = freq.get(w, 0) + 1
    return freq

def reemplazar_palabras(texto: str, original: str, nueva: str) -> str:
    return texto.replace(original, nueva)

def eliminar_palabra(texto: str, palabra: str) -> str:
    return texto.replace(palabra, "").replace("  ", " ").strip()

def procesar_texto(texto: str, opcion: str, *args):
    """
    Función que procesa texto con diferentes estrategias: contar, reemplazar, eliminar.
    """
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        if len(args) < 2:
            return "Faltan argumentos para reemplazar"
        return reemplazar_palabras(texto, args[0], args[1])
    elif opcion == "eliminar":
        if len(args) < 1:
            return "Falta argumento para eliminar"
        return eliminar_palabra(texto, args[0])
    return "Opción no válida"

def demonstrate_procesar_texto():
    print("\n--- Demostración Procesar Texto ---")
    texto = "hola mundo hola"
    print(f"Texto: '{texto}'")
    print("Contar:", procesar_texto(texto, "contar"))
    print("Reemplazar 'hola' por 'adios':", procesar_texto(texto, "reemplazar", "hola", "adios"))
    print("Eliminar 'mundo':", procesar_texto(texto, "eliminar", "mundo"))

# 37. Saludo según la hora del día
def time_of_day_greeting(hour: int) -> str:
    """
    Devuelve un saludo basado en la hora dada (0-24).
    """
    if 6 <= hour < 12:
        return "Buenos días"
    if 6 <= hour < 14:
        return "Es de día"
    elif 14 <= hour < 20:
        return "Es tarde"
    else:
        # Cubre horas de noche (20-24, 0-6)
        return "Es de noche"

# 38. Descripción de calificación del estudiante
def grade_text_description(grade: int) -> str:
    """
    Devuelve una descripción textual basada en la calificación numérica.
    """
    if 0 <= grade <= 69:
        return "insuficiente"
    elif 70 <= grade <= 79:
        return "bien"
    elif 80 <= grade <= 89:
        return "muy bien"
    elif 90 <= grade <= 100:
        return "excelente"
    else:
        return "Calificación inválida"

# 39. Área geométrica
def geometric_area(figure: str, data: tuple) -> float:
    """
    Calcula el área de una figura geométrica dada (triángulo, rectángulo, círculo).
    """
    if figure == "triangulo":
        # data = (base, altura)
        return (data[0] * data[1]) / 2
    elif figure == "rectangulo":
        # data = (base, altura)
        return data[0] * data[1]
    elif figure == "circulo":
        # data = (radio,)
        return math.pi * (data[0] ** 2)
    return 0.0

# 40. Calculadora de Descuentos Interactiva
def interactive_purchase():
    print("\n--- Calculadora de Descuentos ---")
    try:
        price = float(input("Ingrese precio original: "))
        coupon_response = input("¿Tiene cupón? (s/n): ").lower()
        
        discount = 0
        if coupon_response.startswith('s'):
            coupon_val = float(input("Ingrese valor del cupón: "))
            if coupon_val > 0:
                discount = coupon_val
            
        final_price = max(0, price - discount)
        print(f"Precio final: {final_price}")
        
    except ValueError:
        print("Error: Entrada numérica inválida.")

if __name__ == "__main__":
    # Ejecuciones de ejemplo para demostración
    # demonstrate_arbol()
    # demonstrate_banco()
    # demonstrate_procesar_texto()
    pass
