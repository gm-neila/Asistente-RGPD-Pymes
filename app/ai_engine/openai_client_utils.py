import re

def normalize_for_email(text):
    """Normaliza un texto para usarlo en una dirección de email"""
    text = text.lower().strip()
    text = re.sub(r'\s+', '', text)
    text = re.sub(r'[^a-z0-9]', '', text)
    return text

def personalize_section_content(content, company_data, section_id):
    """Personaliza el contenido de una sección con los datos de la empresa"""
    try:
        # Verificar que tenemos contenido para personalizar
        if not content:
            return ""
            
        # Reemplazar etiquetas básicas
        content = content.replace('{company}', company_data['company_name'])
        content = content.replace('{email}', company_data['email'])
        content = content.replace('{sector}', company_data['sector_category'])
        content = content.replace('{activity}', company_data['activity'])
        
        # Reemplazar listas de datos
        if '{data_types_list}' in content:
            data_types_list = '\n'.join(f"- {data_type}" for data_type in company_data['data_types'])
            content = content.replace('{data_types_list}', data_types_list)
        
        if '{data_types}' in content:
            content = content.replace('{data_types}', ', '.join(company_data['data_types']))
        
        # Reemplazar finalidades del tratamiento
        if '{purposes_list}' in content:
            purposes_list = '\n'.join(f"- {purpose['purpose']}" for purpose in company_data['purposes'])
            content = content.replace('{purposes_list}', purposes_list)
        
        # Reemplazar bases legales específicas
        if '{purposes_with_legal_basis}' in content:
            purposes_with_legal_basis = []
            for purpose in company_data['purposes']:
                purposes_with_legal_basis.append(f"- **{purpose['purpose']}**: {purpose['legal_basis']}")
            content = content.replace('{purposes_with_legal_basis}', '\n'.join(purposes_with_legal_basis))
        
        # Reemplazar secciones específicas de DPO
        if '{dpo_text}' in content:
            if company_data.get('has_dpo'):
                dpo_text = f"La empresa ha designado un Delegado de Protección de Datos (DPD) que puede ser contactado en {company_data['dpo_email']}."
            else:
                dpo_text = "La empresa no tiene designado un Delegado de Protección de Datos al no estar obligada por el art. 37 del RGPD."
            content = content.replace('{dpo_text}', dpo_text)
        
        # Reemplazar texto de transferencias internacionales
        if '{transfer_text}' in content:
            if company_data.get('international_transfers'):
                transfer_text = "realiza transferencias internacionales de datos con las garantías adecuadas y cumpliendo los requisitos establecidos en los arts. 44-50 del RGPD."
            else:
                transfer_text = "no realiza transferencias de datos a terceros países fuera del Espacio Económico Europeo (EEE)."
            content = content.replace('{transfer_text}', transfer_text)
        
        # Reemplazar texto de categorías especiales
        if '{special_categories_text}' in content:
            if company_data.get('has_special_categories'):
                special_text = "La empresa trata categorías especiales de datos (art. 9 RGPD) para las cuales se han aplicado garantías adicionales y se han establecido medidas de seguridad reforzadas."
            else:
                special_text = "La empresa no trata categorías especiales de datos (art. 9 RGPD) en sus operaciones habituales."
            content = content.replace('{special_categories_text}', special_text)
        
        return content
    except Exception as e:
        print(f"Error personalizando sección: {e}")
        return content or ""  # Devolver contenido original o cadena vacía

def get_section_title(section_id):
    """Devuelve el título para una sección basado en su ID"""
    titles = {
        'responsable': 'Identificación del Responsable del Tratamiento',
        'definiciones': 'Definiciones y Terminología Legal',
        'finalidades': 'Finalidades del Tratamiento',
        'legitimacion': 'Legitimación y Bases Jurídicas',
        'datos': 'Categorías de Datos Tratados',
        'procedencia': 'Procedencia de los Datos',
        'conservacion': 'Criterios de Conservación',
        'destinatarios': 'Destinatarios de los Datos',
        'transferencias': 'Transferencias Internacionales',
        'derechos': 'Derechos de los Interesados',
        'procedimiento': 'Procedimiento para Ejercer sus Derechos',
        'seguridad': 'Medidas de Seguridad',
        'cookies': 'Política de Cookies',
        'modificaciones': 'Modificaciones de la Política de Privacidad'
    }
    return titles.get(section_id, section_id.capitalize())

def extract_ai_response(response, prompt):
    """Extrae la respuesta relevante generada por el modelo de IA"""
    try:
        # Eliminar el prompt de la respuesta
        if prompt in response:
            response = response.replace(prompt, "")
        
        # Limpiar la respuesta de elementos no deseados
        response = clean_ai_output(response)
        
        return response
    except Exception as e:
        print(f"Error extrayendo respuesta AI: {e}")
        return ""

def clean_ai_output(text):
    """Limpia la salida del modelo para que sea coherente"""
    if not text:
        return ""
        
    # Eliminar instrucciones o elementos del sistema
    lines = text.split('\n')
    cleaned_lines = []
    skip_mode = False
    
    for line in lines:
        # Detectar líneas de sistema o instrucciones
        if any(marker in line.lower() for marker in ['<s>', '</s>', '[inst]', '[/inst]', 'system:', 'user:', 'assistant:']):
            skip_mode = '[/inst]' not in line.lower() and '</s>' not in line.lower()
            continue
            
        if not skip_mode:
            cleaned_lines.append(line)
    
    return '\n'.join(cleaned_lines).strip()

def split_into_sections(content):
    """Divide el contenido en secciones basadas en encabezados Markdown"""
    try:
        if not content:
            return []
            
        # Identificar encabezados
        header_pattern = r'(?:\n|^)(#+\s+[^\n]+)(?:\n|$)'
        matches = list(re.finditer(header_pattern, content))
        
        if not matches:
            return [content]
        
        sections = []
        
        # Procesar sección inicial si existe (antes del primer encabezado)
        if matches[0].start() > 0:
            sections.append(content[:matches[0].start()].strip())
        
        # Procesar secciones intermedias
        for i in range(len(matches)):
            start = matches[i].start()
            end = matches[i+1].start() if i < len(matches) - 1 else len(content)
            sections.append(content[start:end].strip())
        
        return sections
    except Exception as e:
        print(f"Error dividiendo secciones: {e}")
        return [content] if content else []

def add_legal_references(client, content, doc_type, complexity):
    """Añade referencias legales y acotaciones al documento"""
    try:
        # Solo añadir para documentos de complejidad standard o advanced
        if complexity == 'basic':
            return content
        
        # Cargar referencias legales
        gdpr_references = client._load_legal_resource('gdpr_references')
        if not gdpr_references:
            return content
        
        # No añadir más de 2-3 referencias para mantener el documento limpio
        max_references = 2 if complexity == 'standard' else 3
        
        # Referencias dependiendo del tipo de documento
        if doc_type in gdpr_references:
            # Seleccionar aleatoriamente algunas secciones para añadir referencias
            doc_sections = gdpr_references[doc_type]
            if not doc_sections:
                return content
                
            # Asegurar que no intentamos seleccionar más elementos de los disponibles
            num_to_select = min(max_references, len(doc_sections))
            if num_to_select <= 0:
                return content
                
            selected_sections = random.sample(list(doc_sections.keys()), num_to_select)
            
            for section in selected_sections:
                references = doc_sections[section]
                if references:
                    reference = random.choice(references)
                    # Buscar la sección apropiada para insertar la referencia
                    section_pattern = f"{get_section_title(section)}"
                    replacement = f"{section_pattern}\n\n{reference}"
                    # Insertar solo una vez
                    content = content.replace(section_pattern, replacement, 1)
        
        return content
    except Exception as e:
        print(f"Error añadiendo referencias legales: {e}")
        return content

def determine_consent_purpose(company_data):
    """Determina la finalidad específica del consentimiento"""
    # Analizar actividad y sector para determinar finalidad
    activity = company_data.get('activity', '').lower()
    sector = company_data.get('sector', '').lower()
    
    if "newsletter" in activity or "newsletter" in sector or "boletín" in activity:
        return "suscripción a nuestro boletín informativo y recepción de comunicaciones periódicas", "Suscripción a Newsletter"
    elif "contacto" in activity or "formulario" in activity:
        return "tramitar sus solicitudes de información a través del formulario de contacto", "Formulario de Contacto"
    elif "marketing" in activity or "promociones" in activity or "comerciales" in activity:
        return "envío de comunicaciones comerciales y promocionales personalizadas sobre nuestros productos y servicios", "Marketing y Comunicaciones Comerciales"
    elif "cookie" in activity or "cookie" in sector:
        return "uso de cookies analíticas y publicitarias que nos permitan personalizar su experiencia en nuestra web", "Cookies y Tecnologías Similares"
    else:
        return "tratamiento de sus datos personales para las finalidades especificadas", "Tratamiento de Datos Personales"
