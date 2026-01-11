# Proyecto de Curso Cursor - Tópicos de Software

**Estudiante:** Cristhian David Huanca Olazabal  
**Curso:** Tópicos de Software

Este proyecto es una aplicación web desarrollada con Flask que implementa tres ejercicios prácticos demostrando el uso de herramientas de IA para la generación de código.

## Ejercicios Implementados

### A: Calculadora Simple
Una calculadora web que permite realizar operaciones básicas (suma, resta, multiplicación, división).
- Lógica encapsulada en `calculator.py`.
- Manejo de errores como división por cero.

### B: FizzBuzz
Visualización del clásico problema FizzBuzz para los números del 1 al 50.
- Muestra "Fizz", "Buzz" o "FizzBuzz" con estilos visuales distintivos.
- Implementado en Python y renderizado dinámicamente en HTML.

### C: Análisis de Datos
Un módulo de análisis de datos que procesa un archivo CSV local `data.csv`.
- Calcula media, mediana y desviación estándar usando `pandas`.
- Genera un gráfico de dispersión (Scatter Plot) usando `matplotlib`, renderizado como una imagen base64 directamente en la página.

## Instalación y Ejecución

1.  **Requisitos:** Asegúrate de tener Python instalado.
2.  **Instalar dependencias:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Ejecutar la aplicación:**
    ```bash
    python app.py
    ```
4.  **Abrir en el navegador:**
    Visita `http://127.0.0.1:5000` en tu navegador favorito.

## Estructura del Proyecto

- `app.py`: Punto de entrada de la aplicación Flask.
- `calculator.py`: Lógica de la calculadora.
- `analisis.py`: Lógica de análisis de datos y generación de gráficos.
- `templates/`: Archivos HTML con Jinja2 (Diseño con Glassmorphism).
- `static/style.css`: Estilos CSS premium.
- `data.csv`: Datos de ejemplo para el ejercicio C.
