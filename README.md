# Procesador de Datos — Viktor Raúl Hernández Vargas

Programa Python que lee datos.csv, filtra empleados activos con salario >= 30000,
genera resultados.csv y registra la actividad en backup.log.

## Estructura

procesador/
  app/
    procesador.py
    datos.csv
  Dockerfile
  buildspec.yml
  README.md
  .gitignore

## Uso local

python app/procesador.py

## Variables de entorno

VERSION — identificador de version (default: v1.0)
BUCKET_NAME — nombre del bucket S3 destino
