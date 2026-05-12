# Asistente RGPD para PYMES

Aplicación web para generar documentos legales adaptados al RGPD utilizando IA.

## Requisitos previos

- Python 3.8 o superior
- Cuenta de OpenAI con acceso a API

## Instalación

1. Crear un entorno virtual:
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

2. Instalar dependencias:
pip install -r requirements.txt

3. Crear un archivo .env en la raíz del proyecto con el siguiente contenido:
OPENAI_API_KEY=tu-api-key-de-openai
FLASK_SECRET_KEY=una-clave-aleatoria-para-la-sesion

4. Ejecutar la aplicación:
python run.py

5. Visitar http://127.0.0.1:5000 en el navegador
