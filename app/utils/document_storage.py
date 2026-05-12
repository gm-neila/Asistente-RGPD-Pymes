import os
import json
import uuid
from datetime import datetime

class DocumentStorage:
    """Clase para gestionar almacenamiento de documentos en disco"""
    
    def __init__(self, storage_dir=None):
        """Inicializar el almacenamiento"""
        if storage_dir is None:
            # Directorio predeterminado en la carpeta del proyecto
            base_dir = os.path.abspath(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
            storage_dir = os.path.join(base_dir, 'documents_storage')
        
        self.storage_dir = storage_dir
        self.docs_dir = os.path.join(storage_dir, 'docs')
        self.meta_file = os.path.join(storage_dir, 'metadata.json')
        
        # Crear directorios si no existen
        os.makedirs(self.docs_dir, exist_ok=True)
        
        # Cargar metadatos si existen
        self.metadata = {}
        if os.path.exists(self.meta_file):
            try:
                with open(self.meta_file, 'r') as f:
                    self.metadata = json.load(f)
            except:
                self.metadata = {}
    
    def save_document(self, document_type, content, company_id=None):
        """Guardar un documento y sus metadatos"""
        # Generar ID único
        doc_id = str(uuid.uuid4())
        
        # Guardar contenido
        doc_path = os.path.join(self.docs_dir, f"{doc_id}.md")
        with open(doc_path, 'w') as f:
            f.write(content)
        
        # Guardar metadatos
        doc_meta = {
            "id": doc_id,
            "type": document_type,
            "path": doc_path,
            "company_id": company_id,
            "created_at": datetime.now().strftime("%d/%m/%Y %H:%M")
        }
        
        self.metadata[doc_id] = doc_meta
        
        # Actualizar archivo de metadatos
        with open(self.meta_file, 'w') as f:
            json.dump(self.metadata, f, indent=2)
        
        return doc_id
    
    def get_document(self, doc_id):
        """Obtener un documento por su ID"""
        if doc_id not in self.metadata:
            return None
        
        doc_meta = self.metadata[doc_id]
        
        # Leer contenido
        try:
            with open(doc_meta["path"], 'r') as f:
                content = f.read()
            
            # Añadir contenido al diccionario de metadatos
            doc_data = doc_meta.copy()
            doc_data["content"] = content
            return doc_data
        except:
            return None
