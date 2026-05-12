import os

def check_directory(path, name):
    print(f"\n--- Verificando {name} ---")
    print(f"Ruta: {path}")
    
    if os.path.exists(path):
        print(f"✅ El directorio {name} existe")
        print("Contenido:")
        for item in os.listdir(path):
            item_path = os.path.join(path, item)
            type_str = "📁 " if os.path.isdir(item_path) else "📄 "
            print(f"  {type_str}{item}")
    else:
        print(f"❌ El directorio {name} NO existe")

# Verificar directorios principales
base_dir = os.path.abspath(os.path.dirname(__file__))
app_dir = os.path.join(base_dir, 'app')

check_directory(base_dir, "directorio raíz")
check_directory(app_dir, "directorio app")
check_directory(os.path.join(app_dir, 'templates'), "directorio de plantillas")
check_directory(os.path.join(app_dir, 'models'), "directorio de modelos")
check_directory(os.path.join(app_dir, 'ai_engine'), "directorio de motor IA")

# Verificar archivos clave
print("\n--- Verificando archivos clave ---")
key_files = [
    os.path.join(base_dir, 'run.py'),
    os.path.join(base_dir, 'config.py'),
    os.path.join(base_dir, '.env'),
    os.path.join(app_dir, '__init__.py'),
    os.path.join(app_dir, 'routes.py'),
    os.path.join(app_dir, 'models', 'company.py'),
    os.path.join(app_dir, 'ai_engine', 'openai_client.py'),
    os.path.join(app_dir, 'ai_engine', 'prompt_manager.py'),
]

for file_path in key_files:
    if os.path.exists(file_path):
        print(f"✅ {os.path.basename(file_path)} existe")
    else:
        print(f"❌ {os.path.basename(file_path)} NO existe")

# Verificar estructura de plantillas
print("\n--- Verificando plantillas HTML ---")
templates_dir = os.path.join(app_dir, 'templates')
required_templates = ['base.html', 'index.html', 'company_profile.html', 'generate_document.html', 'view_document.html']

if os.path.exists(templates_dir):
    templates = os.listdir(templates_dir)
    for template in required_templates:
        if template in templates:
            print(f"✅ {template} existe")
        else:
            print(f"❌ {template} NO existe")
else:
    print("❌ No se puede verificar las plantillas porque el directorio no existe")
