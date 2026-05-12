import os
import json
import uuid
from datetime import datetime

class DocumentStorage:
    """Clase para almacenar y gestionar documentos generados"""
    
    def __init__(self):
        """Inicializa el sistema de almacenamiento de documentos"""
        # Crear directorio para almacenar documentos si no existe
        base_dir = os.path.abspath(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
        self.storage_dir = os.path.join(base_dir, 'documents')
        os.makedirs(self.storage_dir, exist_ok=True)
        
        # Iniciar registro de documentos o cargarlo si existe
        self.documents_registry_path = os.path.join(self.storage_dir, 'documents_registry.json')
        self.registry = self._load_registry()
        
    def _load_registry(self):
        """Carga el registro de documentos o crea uno nuevo si no existe"""
        if os.path.exists(self.documents_registry_path):
            try:
                with open(self.documents_registry_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error al cargar registro de documentos: {e}")
                return {}
        else:
            return {}
    
    def _save_registry(self):
        """Guarda el registro de documentos"""
        try:
            with open(self.documents_registry_path, 'w', encoding='utf-8') as f:
                json.dump(self.registry, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Error al guardar registro de documentos: {e}")
    
    def save_document(self, document_type, content, company_id=None, title=None):
        """
        Guarda un documento y lo registra
        
        Args:
            document_type (str): Tipo de documento (privacy_policy, consent_clause, etc.)
            content (str): Contenido del documento
            company_id (str, optional): ID de la empresa asociada
            title (str, optional): Título personalizado para el documento
            
        Returns:
            str: ID del documento guardado
        """
        # Generar ID único para el documento
        document_id = str(uuid.uuid4())
        
        # Crear nombre de archivo basado en tipo y fecha
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{document_type}_{timestamp}.md"
        file_path = os.path.join(self.storage_dir, filename)
        
        # Determinar título basado en tipo de documento si no se proporciona
        if not title:
            type_titles = {
                'privacy_policy': 'Política de Privacidad',
                'consent_clause': 'Cláusula de Consentimiento',
                'processing_register': 'Registro de Actividades de Tratamiento'
            }
            title = type_titles.get(document_type, 'Documento RGPD')
        
        # Guardar documento en disco
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            # Registrar documento
            self.registry[document_id] = {
                'id': document_id,
                'type': document_type,
                'title': title,
                'company_id': company_id,
                'filename': filename,
                'created_at': timestamp,
                'file_path': file_path
            }
            
            # Guardar registro actualizado
            self._save_registry()
            
            return document_id
        except Exception as e:
            print(f"Error al guardar documento: {e}")
            return None
    
    def get_document(self, document_id):
        """
        Recupera un documento por su ID
        
        Args:
            document_id (str): ID del documento a recuperar
            
        Returns:
            dict: Información del documento, incluyendo su contenido, o None si no existe
        """
        # Verificar si el documento existe en el registro
        if document_id not in self.registry:
            return None
        
        document_info = self.registry[document_id].copy()
        
        # Cargar contenido del archivo
        try:
            with open(document_info['file_path'], 'r', encoding='utf-8') as f:
                document_info['content'] = f.read()
            return document_info
        except Exception as e:
            print(f"Error al recuperar documento {document_id}: {e}")
            return None
    
    def get_company_documents(self, company_id):
        """
        Recupera todos los documentos asociados a una empresa
        
        Args:
            company_id (str): ID de la empresa
            
        Returns:
            list: Lista de documentos de la empresa (sin el contenido completo)
        """
        if not company_id:
            return []
        
        return [
            {k: v for k, v in doc.items() if k != 'content'}
            for doc_id, doc in self.registry.items()
            if doc.get('company_id') == company_id
        ]
    
    def delete_document(self, document_id):
        """
        Elimina un documento del sistema
        
        Args:
            document_id (str): ID del documento a eliminar
            
        Returns:
            bool: True si se eliminó correctamente, False en caso contrario
        """
        if document_id not in self.registry:
            return False
        
        try:
            # Eliminar archivo físico
            file_path = self.registry[document_id]['file_path']
            if os.path.exists(file_path):
                os.remove(file_path)
            
            # Eliminar del registro
            del self.registry[document_id]
            self._save_registry()
            
            return True
        except Exception as e:
            print(f"Error al eliminar documento {document_id}: {e}")
            return False
