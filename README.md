# Sistema de Similitud de Perfiles (Backend)
Este proyecto es una API REST construida en Python para registrar usuarios y encontrar perfiles similares basados en habilidades técnicas.

## Cómo correr el código

Sigue estos pasos para ejecutar la API en tu equipo:

Instalar las librerías necesarias: Abre una terminal y ejecuta:

Bash
```
pip install fastapi uvicorn
```

Iniciar el servidor: En la misma carpeta donde está el archivo main.py, ejecuta:

Bash
```
python -m uvicorn main:app --reload
```

## Usar la API: 
Abre tu navegador e ingresa a la siguiente dirección para ver la documentación interactiva:  http://127.0.0.1:8000/docs

## Notas sobre los Endpoints 


POST /user: Registra un nombre, email y 3 habilidades (del 0 al 100). Los datos se guardan en un archivo JSON local.


POST /match: Envías puntajes objetivo y el sistema devuelve al usuario más similar usando lógica de distancia euclidiana.


**Formato: Todas las entradas y salidas son en formato JSON.**