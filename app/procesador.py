import csv
import json
import os
import datetime
import sys

VERSION = os.environ.get("VERSION", "v1.0")
INPUT_FILE = "datos.csv"
OUTPUT_FILE = "resultados.csv"
LOG_FILE = "backup.log"
FILTRO_ACTIVO = True
FILTRO_SALARIO_MIN = 30000

def timestamp():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def leer_datos(path):
    registros = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            registros.append(row)
    return registros

def filtrar_datos(registros):
    filtrados = []
    for r in registros:
        activo = r["activo"].strip().lower() == "true"
        salario = int(r["salario"])
        if activo and salario >= FILTRO_SALARIO_MIN:
            filtrados.append(r)
    return filtrados

def guardar_resultados(registros, path):
    if not registros:
        return
    campos = registros[0].keys()
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=campos)
        writer.writeheader()
        writer.writerows(registros)

def registrar_log(total_leidos, total_filtrados, version):
    entrada = f"""
========================================
BACKUP LOG — {timestamp()}
========================================
Archivo procesado : {INPUT_FILE}
Archivo resultado  : {OUTPUT_FILE}
Version/ID        : {version}
Registros leidos  : {total_leidos}
Registros filtrados: {total_filtrados}
Registros omitidos : {total_leidos - total_filtrados}
Filtros aplicados  : activo=true, salario>={FILTRO_SALARIO_MIN}
Resultado          : Se filtraron {total_filtrados} datos de {total_leidos} totales
----------------------------------------
"""
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(entrada)
    print(f"[LOG] Se filtraron {total_filtrados} datos de {total_leidos} totales")
    print(f"[LOG] Resultado guardado en {OUTPUT_FILE}")
    print(f"[LOG] backup.log actualizado — version {version}")

def main():
    print(f"[INFO] Iniciando procesador — {timestamp()}")
    print(f"[INFO] Leyendo {INPUT_FILE}")
    datos = leer_datos(INPUT_FILE)
    print(f"[INFO] {len(datos)} registros leidos")
    filtrados = filtrar_datos(datos)
    print(f"[INFO] {len(filtrados)} registros tras filtro")
    guardar_resultados(filtrados, OUTPUT_FILE)
    registrar_log(len(datos), len(filtrados), VERSION)
    print("[INFO] Procesamiento completado")

if __name__ == "__main__":
    main()
