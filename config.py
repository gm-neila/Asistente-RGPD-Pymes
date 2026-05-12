import os
from dotenv import load_dotenv

# Cargar variables de entorno desde .env
load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('FLASK_SECRET_KEY', 'una-clave-secreta-cualquiera-1234')
    HUGGINGFACE_API_KEY = os.environ.get('HUGGINGFACE_API_KEY')
