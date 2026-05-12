from flask import Blueprint, render_template, request, jsonify, session, redirect, url_for
import uuid
from datetime import datetime
import markdown

from app.models.company import Company, LegalForm, DataCategory, LegalBasis, Purpose, SecurityMeasure, DPOInfo
from app.ai_engine.openai_client_main import AIClient
from app.ai_engine.prompt_manager import PromptManager
from app.utils.document_storage import DocumentStorage

# Crear el Blueprint antes de cualquier ruta
bp = Blueprint('main', __name__)

# Inicializar servicios
ai_client = AIClient()
document_storage = DocumentStorage()

@bp.route('/')
def index():
    """Página principal"""
    print("Ruta index llamada")
    return render_template('index.html', title="Asistente RGPD para PYMES")

@bp.route('/company_profile', methods=['GET', 'POST'])
def company_profile():
    """Gestionar el perfil de empresa mejorado"""
    # Obtener enumeraciones para el formulario
    legal_forms = [{'name': form.name, 'value': form.value} for form in LegalForm]
    legal_bases = [{'name': basis.name, 'value': basis.value} for basis in LegalBasis]
    data_categories = [{'name': cat.name, 'value': cat.value} for cat in DataCategory]
    
    if request.method == 'POST':
        # Procesar formulario de perfil de empresa
        data = process_company_form(request.form)
        
        # Crear ID único si es empresa nueva
        if not data.get('id'):
            data['id'] = str(uuid.uuid4())
            data['created_at'] = datetime.now().isoformat()
        else:
            data['updated_at'] = datetime.now().isoformat()
        
        # Crear objeto Company
        company = Company.from_dict(data)
        
        # Guardar en la sesión
        session['company'] = company.to_dict()
        
        # Redirigir a la página de generación de documentos
        return redirect(url_for('main.generate_document'))
    
    # GET: Mostrar formulario
    company_data = session.get('company', None)
    return render_template('company_profile.html', 
                          company=company_data,
                          legal_forms=legal_forms,
                          legal_bases=legal_bases,
                          data_categories=data_categories)

def process_company_form(form):
    """Procesa y normaliza los datos del formulario de empresa"""
    data = {}
    
    # Procesar campos simples
    simple_fields = [
        'id', 'name', 'legal_name', 'tax_id', 'legal_form', 
        'address', 'postal_code', 'city', 'province', 'country',
        'email', 'phone', 'website', 'sector', 'activity', 
        'cnae_code', 'employees_count', 'transfer_safeguards'
    ]
    
    for field in simple_fields:
        if field in form:
            data[field] = form.get(field)
    
    # Procesar campos tipo lista
    list_fields = [
        'data_categories', 'transfer_countries', 'sector_regulations',
        'certifications', 'codes_of_conduct'
    ]
    
    for field in list_fields:
        data[field] = form.getlist(field)
    
    # Procesar campos booleanos
    bool_fields = ['has_dpo', 'international_transfers']
    
    for field in bool_fields:
        data[field] = field in form
    
    # Procesar DPO info
    if 'has_dpo' in form:
        dpo_info = {
            'name': form.get('dpo_info.name', ''),
            'email': form.get('dpo_info.email', ''),
            'phone': form.get('dpo_info.phone', ''),
            'external': 'dpo_info.external' in form,
            'company': form.get('dpo_info.company', '')
        }
        data['dpo_info'] = dpo_info
    
    # Procesar finalidades
    purposes = []
    purpose_prefix = 'purposes['
    purpose_indices = set()
    
    # Identificar todos los índices de finalidades en el formulario
    for key in form:
        if key.startswith(purpose_prefix) and '].description' in key:
            index = key[len(purpose_prefix):key.find(']')]
            purpose_indices.add(index)
    
    # Procesar cada finalidad
    for index in purpose_indices:
        base_key = f'purposes[{index}]'
        
        # Verificar que existe la descripción (campo obligatorio)
        description = form.get(f'{base_key}.description')
        if not description:
            continue
            
        # Construir objeto de finalidad
        purpose = {
            'description': description,
            'legal_basis': form.get(f'{base_key}.legal_basis', 'CONSENT'),
            'retention_period': form.get(f'{base_key}.retention_period', ''),
            'recipients': form.getlist(f'{base_key}.recipients'),
            'details': form.get(f'{base_key}.details', '')
        }
        
        purposes.append(purpose)
    
    data['purposes'] = purposes
    
    # Procesar medidas de seguridad
    security_measures = []
    measure_prefix = 'security_measures['
    measure_indices = set()
    
    # Identificar todos los índices de medidas en el formulario
    for key in form:
        if key.startswith(measure_prefix) and '].name' in key:
            index = key[len(measure_prefix):key.find(']')]
            measure_indices.add(index)
    
    # Procesar cada medida
    for index in measure_indices:
        base_key = f'security_measures[{index}]'
        
        # Verificar que existe el nombre (campo obligatorio)
        name = form.get(f'{base_key}.name')
        if not name:
            continue
            
        # Construir objeto de medida
        measure = {
            'name': name,
            'category': form.get(f'{base_key}.category', 'técnica'),
            'description': form.get(f'{base_key}.description', '')
        }
        
        security_measures.append(measure)
    
    data['security_measures'] = security_measures
    
    return data

@bp.route('/generate_document', methods=['GET', 'POST'])
def generate_document():
    """Generar un documento RGPD"""
    if request.method == 'POST':
        # Obtener datos de la empresa desde la sesión
        company_data = session.get('company', {})
        if not company_data:
            return redirect(url_for('main.company_profile'))
        
        # Obtener tipo de documento
        document_type = request.form.get('document_type')
        
        # Generar prompt según tipo de documento
        if document_type == 'privacy_policy':
            prompt = PromptManager.create_privacy_policy_prompt(company_data)
        elif document_type == 'consent_clause':
            purpose = request.form.get('purpose', '')
            prompt = PromptManager.create_consent_clause_prompt(company_data, purpose)
        elif document_type == 'processing_register':
            prompt = PromptManager.create_data_processing_register_prompt(company_data)
        else:
            return render_template('error.html', error="Tipo de documento no válido")
        
        # Llamar a la API pasando el tipo de documento explícitamente
        document_content = ai_client.generate_document(prompt, company_data, document_type=document_type, max_tokens=2048)
        
        if not document_content:
            return render_template('error.html', error="Error al generar el documento. Por favor, intenta de nuevo.")
        
        # Guardar usando el almacenamiento persistente
        document_id = document_storage.save_document(
            document_type=document_type,
            content=document_content,
            company_id=company_data.get('id')
        )
        
        return redirect(url_for('main.view_document', document_id=document_id))
    
    # GET: Mostrar formulario de generación
    return render_template('generate_document.html', 
                          company=session.get('company', {}))

@bp.route('/document/<document_id>')
def view_document(document_id):
    """Ver un documento generado"""
    document = document_storage.get_document(document_id)
    
    if not document:
        return "Documento no encontrado", 404
    
    # Convertir markdown a HTML para mostrar
    if document.get('content'):
        document['content'] = markdown.markdown(document['content'])
    
    return render_template('view_document.html', document=document)

@bp.route('/export_document/<document_id>/<format>')
def export_document(document_id, format):
    """Exportar documento en diferentes formatos"""
    document = document_storage.get_document(document_id)
    
    if not document:
        return "Documento no encontrado", 404
    
    content = document.get('content', '')
    
    if format == 'html':
        return f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <title>Documento RGPD</title>
            <style>
                body {{ font-family: Arial, sans-serif; line-height: 1.6; max-width: 800px; margin: 0 auto; padding: 20px; }}
                h1, h2, h3 {{ color: #2c3e50; }}
                h1 {{ border-bottom: 1px solid #eee; padding-bottom: 10px; }}
            </style>
        </head>
        <body>
            {markdown.markdown(content)}
        </body>
        </html>
        """
    
    # Por defecto, devolver markdown
    return content
