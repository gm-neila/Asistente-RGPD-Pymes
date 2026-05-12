import os
from flask import Flask

def create_app(test_config=None):
    # Crear y configurar la aplicación
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY='dev',
        DATABASE=os.path.join(app.instance_path, 'database.sqlite'),
    )

    # Asegurar que existe el directorio instance
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass
    
    # Verificar existencia del directorio de plantillas
    template_dir = os.path.join(app.root_path, 'templates')
    print(f"Directorio de plantillas: {template_dir}")
    print(f"¿Existe? {os.path.exists(template_dir)}")
    
    if os.path.exists(template_dir):
        print("Archivos en el directorio de plantillas:")
        for item in os.listdir(template_dir):
            print(f" - {item}")
    
    # Cargar configuración de la aplicación desde .env y config.py
    from config import Config
    app.config.from_object(Config)
    
    # Registrar blueprints para las rutas
    from app.routes import bp
    app.register_blueprint(bp)
    
    return app
