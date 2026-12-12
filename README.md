# Katas de Python (`katas.py`)

Colección de 40 ejercicios prácticos ("katas") de lógica y programación en Python que cubren desde manipulación básica de cadenas y colecciones hasta programación funcional (`map`, `filter`, `reduce`, `lambda`), manejo de excepciones y programación orientada a objetos (POO).

## Requisitos

- **Python 3.10+** (solo utiliza módulos de la biblioteca estándar: `functools` y `math`).

## Estructura del archivo

Las soluciones están organizadas en [katas.py](./katas.py) por bloques temáticos:

### 1. Funciones básicas, cadenas y listas
| # | Función / Elemento | Descripción |
|---|---|---|
| 1 | `letter_frequency(text)` | Devuelve un diccionario con la frecuencia de cada carácter en `text` ignorando los espacios. |
| 2 | `double_values(numbers)` | Devuelve una nueva lista con el doble de cada valor usando `map()`. |
| 3 | `filter_containing_words(words, target)` | Devuelve las palabras de `words` que contienen la subcadena `target`. |
| 4 | `list_difference(list1, list2)` | Calcula la diferencia elemento a elemento (`x - y`) entre dos listas usando `map()`. |
| 5 | `evaluate_grades(grades, passing_grade=5)` | Calcula la media de `grades` y devuelve una tupla `(media, estado)` con `"aprobado"` o `"suspenso"`. |
| 6 | `factorial_recursive(n)` | Calcula el factorial de `n` de manera recursiva (lanza `ValueError` si `n < 0`). |
| 7 | `tuples_to_strings(tuple_list)` | Convierte una lista de tuplas en una lista de `str` usando `map()`. |
| 9 | `filter_pets(pets)` | Filtra una lista excluyendo mascotas prohibidas (`Mapache`, `Tigre`, `Serpiente Pitón`, `Cocodrilo`, `Oso`) usando `filter()`. |
| 12 | `word_lengths(phrase)` | Devuelve la longitud de cada palabra de una frase usando `map()`. |
| 13 | `unique_upper_lower(chars)` | Para caracteres únicos (`set`), devuelve una lista de tuplas `(mayúscula, minúscula)` usando `map()`. |
| 14 | `words_starting_with(words, letter)` | Filtra palabras que comienzan por `letter` (sin distinguir mayúsculas/minúsculas) usando `filter()`. |
| 16 | `words_longer_than(text, n)` | Devuelve palabras de `text` con longitud mayor a `n` usando `filter()`. |
| 18 | `get_excellent_students(students)` | Filtra diccionarios de estudiantes cuya `'calificación'` sea `>= 90` usando `filter()`. |
| 20 | `filter_integers(mixed_list)` | Extrae solo los elementos de tipo `int` de una lista mixta usando `filter()`. |
| 25 | `count_chars(text)` | Cuenta el número total de caracteres de una cadena. |
| 27 | `calculate_average(numbers)` | Calcula el promedio de una lista de números (`0` si está vacía). |
| 28 | `first_duplicate(items)` | Devuelve el primer elemento duplicado en `items` (o `None` si no existe). |
| 29 | `mask_string(text)` | Convierte a texto y enmascara todos los caracteres con `#` excepto los últimos 4. |
| 30 | `are_anagrams(word1, word2)` | Determina si dos palabras o frases son anagramas (ignorando espacios y mayúsculas). |
| 32 | `find_employee_job(name, employees)` | Busca a `name` en una lista de diccionarios (`{'nombre', 'puesto'}`) y devuelve su puesto o `"La persona no trabaja aquí"`. |

### 2. Excepciones y programas interactivos (`input`)
| # | Función / Clase | Descripción |
|---|---|---|
| 8 | `interactive_division()` | Solicita dos números y los divide manejando `ValueError` y `ZeroDivisionError`. |
| 10 | `EmptyListError` / `strict_average(numbers)` | Calcula el promedio y lanza la excepción personalizada `EmptyListError` si la lista está vacía. |
| 11 | `interactive_age()` | Solicita la edad y valida que sea un entero entre `0` y `120`. |
| 31 | `search_name_interactive()` | Solicita una lista de nombres separados por coma y un nombre a buscar; lanza `ValueError` si no está. |
| 40 | `interactive_purchase()` | Calcula el precio final de una compra aplicando un cupón de descuento si es válido (`> 0`). |

### 3. Funciones `lambda` y `reduce()`
| # | Función / Lambda | Descripción |
|---|---|---|
| 15 | `add_three` | `lambda x: x + 3` — suma 3 a un número. |
| 17 | `digits_to_number(digits)` | Convierte una lista de dígitos (p. ej. `[5, 7, 2]`) en un entero (`572`) usando `reduce()`. |
| 19 | `is_odd` / `filter_odds(numbers)` | `lambda` que evalúa si un número es impar y función que filtra la lista con `filter()`. |
| 21 | `cube` | `lambda x: x ** 3` — calcula el cubo de un número. |
| 22 | `product_of_list(numbers)` | Calcula el producto total de los elementos usando `reduce()`. |
| 23 | `concat_words(words)` | Concatena una lista de palabras separadas por espacio usando `reduce()`. |
| 24 | `total_difference(numbers)` | Calcula la resta secuencial de los elementos usando `reduce()`. |
| 26 | `modulo` | `lambda x, y: x % y` — calcula el resto de la división entre dos números. |
| 33 | `sum_lists` | `lambda` con `map()` para sumar elementos correspondientes de dos listas. |

### 4. Programación Orientada a Objetos (POO)
| # | Clase | Métodos principales |
|---|---|---|
| 34 | `Arbol` | `__init__(tronco=1)`, `crecer_tronco()`, `nueva_rama()`, `crecer_ramas()`, `quitar_rama(index)`, `info_arbol()`. Incluye `demonstrate_arbol()`. |
| 35 | `UsuarioBanco` | `__init__(nombre, saldo, cuenta_corriente)`, `retirar_dinero(cantidad)`, `transferir_dinero(otro_usuario, cantidad)`, `agregar_dinero(cantidad)`. Incluye `demonstrate_banco()`. |

### 5. Lógica avanzada y control de flujo
| # | Función | Descripción |
|---|---|---|
| 36 | `procesar_texto(texto, opcion, *args)` | Delega en `contar_palabras()`, `reemplazar_palabras()` o `eliminar_palabra()` según `opcion` (`"contar"`, `"reemplazar"`, `"eliminar"`). Incluye `demonstrate_procesar_texto()`. |
| 37 | `time_of_day_greeting(hour)` | Indica si `"Es de día"` (6–13), `"Es tarde"` (14–19) o `"Es de noche"` (resto). |
| 38 | `grade_text_description(grade)` | Convierte una nota numérica en texto: `insuficiente` (0–69), `bien` (70–79), `muy bien` (80–89), `excelente` (90–100). |
| 39 | `geometric_area(figure, data)` | Calcula el área de `"triangulo"`, `"rectangulo"` o `"circulo"` a partir de una tupla `data`. |

## Uso

### Importar funciones en otro script o consola interactiva
```python
from katas import (
    letter_frequency,
    double_values,
    Arbol,
    procesar_texto,
)

print(letter_frequency("hola mundo"))
# {'h': 1, 'o': 2, 'l': 1, 'a': 1, 'm': 1, 'u': 1, 'n': 1, 'd': 1}

print(double_values([1, 2, 3, 4]))
# [2, 4, 6, 8]

arbol = Arbol()
arbol.crecer_tronco()
arbol.nueva_rama()
print(arbol.info_arbol())
# {'longitud_tronco': 2, 'numero_ramas': 1, 'longitud_ramas': [1]}

print(procesar_texto("hola mundo hola", "contar"))
# {'hola': 2, 'mundo': 1}
```

### Ejecutar las demostraciones integradas
El archivo `katas.py` incluye funciones de demostración (`demonstrate_arbol()`, `demonstrate_banco()`, `demonstrate_procesar_texto()`). Puedes ejecutarlas desde la terminal sin modificar el archivo:

```bash
python -c "import katas; katas.demonstrate_arbol(); katas.demonstrate_banco(); katas.demonstrate_procesar_texto()"
```
