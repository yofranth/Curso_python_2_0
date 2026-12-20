import math
import random
import csv
import os
import statistics

def calcular_cuadrado(x):
    return x * x

def proceso_cuadrado(x, resultado, indice):
    resultado[indice] = x * x

def calcular_factorial(n):
    return math.factorial(n)

def generar_csv(i, num_filas=200000):
    """Genera un fichero CSV con num_filas filas."""
    filename = f"salida/datos_{i}.csv"
    os.makedirs(os.path.dirname(filename), exist_ok=True)

    with open(filename, 'w', newline='', encoding='utf8') as f:
        writer = csv.writer(f)
        writer.writerow(['id', 'grupo', 'valor'])
        for j in range(num_filas):
            writer.writerow([
                i * num_filas + j + 1,
                random.choice(['A', 'B', 'C', 'D']),
                round(random.uniform(0, 100), 2)
            ])
    return filename

def calcular_metricas(content):
    lines = len(content.splitlines())
    words = len(content.split())
    return lines, words

def leer_csv_archivo(filename):
    """Lee un CSV y devuelve métricas: num_filas, media, desviación estándar, conteo por grupo."""
    with open(filename, 'r', encoding='utf8') as f:
        reader = csv.DictReader(f)
        valores = []
        conteo = {'A': 0, 'B': 0, 'C': 0, 'D': 0}
        for fila in reader:
            val = float(fila['valor'])
            valores.append(val)
            grupo = fila['grupo']
            if grupo in conteo:
                conteo[grupo] += 1

    if valores:
        media = statistics.mean(valores)
        desviacion = statistics.stdev(valores) if len(valores) > 1 else 0
    else:
        media = 0
        desviacion = 0

    return {
        'num_filas': len(valores),
        'media': media,
        'desviacion': desviacion,
        'conteo_grupos': conteo
    }

def escribir_resumen_individual(i, data):
    """Escribe resumen individual de un archivo."""
    filename = f"salida/resumen_individual.csv"
    # Verificamos si el archivo existe para escribir header solo la primera vez
    file_exists = os.path.exists(filename)

    with open(filename, 'a', newline='', encoding='utf8') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(['archivo', 'num_filas', 'media', 'desviacion', 'conteo_A', 'conteo_B', 'conteo_C', 'conteo_D'])
        writer.writerow([
            f"datos_{i}.csv",
            data['num_filas'],
            round(data['media'], 2),
            round(data['desviacion'], 2),
            data['conteo_grupos']['A'],
            data['conteo_grupos']['B'],
            data['conteo_grupos']['C'],
            data['conteo_grupos']['D']
        ])
    return filename

def escribir_resumen_global(total_filas, media_global, desviacion_global, conteos_globales):
    """Escribe resumen global consolidado."""
    os.makedirs("salida", exist_ok=True)
    with open("salida/resumen_global.txt", "w", encoding="utf8") as f:
        f.write("RESUMEN GLOBAL\n")
        f.write(f"Total filas: {total_filas}\n")
        f.write(f"Media global de valor: {media_global:.2f}\n")
        f.write(f"Desviación estándar global: {desviacion_global:.2f}\n")
        f.write(f"Conteo por grupo: {conteos_globales}\n")

def registrar_error(mensaje):
    """Registra un error en errores.log."""
    os.makedirs("salida", exist_ok=True)
    with open("salida/errores.log", "a", encoding="utf8") as f:
        f.write(f"{mensaje}\n")