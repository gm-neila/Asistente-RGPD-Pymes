import random
from .openai_client_utils import personalize_section_content, get_section_title, add_legal_references, determine_consent_purpose
from .openai_client_fallbacks import privacy_policy_fallback, consent_clause_fallback, processing_register_fallback

def generate_privacy_policy(client, company_data, complexity):
    """Genera una política de privacidad personalizada con nivel legal profesional"""
    try:
        # Cargar recursos legales
        legal_sections = client._load_legal_resource('legal_sections').get('privacy_policy', {})
        legal_clauses = client._load_legal_resource('legal_clauses').get('privacy_policy', {})
        gdpr_references = client._load_legal_resource('gdpr_references')
        
        # Si no se pueden cargar los recursos, usar plantilla de respaldo
        if not legal_sections:
            return privacy_policy_fallback(company_data)
        
        # Seleccionar variaciones según complejidad
        if complexity == 'basic':
            sections_to_include = ['responsable', 'finalidades', 'legitimacion', 'datos', 'conservacion', 
                                'destinatarios', 'derechos', 'seguridad']
            title_format = "# Política de Privacidad de {company}"
            section_format = "## {title}"
        elif complexity == 'advanced':
            sections_to_include = ['responsable', 'definiciones', 'finalidades', 'legitimacion', 'datos', 
                                'procedencia', 'conservacion', 'destinatarios', 'transferencias', 
                                'derechos', 'procedimiento', 'seguridad', 'cookies', 'modificaciones']
            title_format = "# POLÍTICA DE PROTECCIÓN DE DATOS Y PRIVACIDAD\n## {company}"
            section_format = "### {title}"
        else:  # standard
            sections_to_include = ['responsable', 'finalidades', 'legitimacion', 'datos', 'conservacion', 
                                'destinatarios', 'transferencias', 'derechos', 'seguridad', 'modificaciones']
            title_format = "# Política de Privacidad\n## {company}"
            section_format = "### {title}"
        
        # Comenzar a construir el documento
        document = []
        
        # Título principal
        document.append(title_format.format(company=random.choice(company_data['legal_variants'])))
        document.append("")  # Línea en blanco
        
        # Introducción personalizada según complejidad
        intros = client._load_legal_resource('variant_intros').get('privacy_policy', {})
        intro_options = intros.get(complexity, intros.get('standard', []))
        if intro_options:
            intro = random.choice(intro_options)
            # Personalizar la introducción
            intro = intro.format(
                company=company_data['company_name'],
                sector=company_data['sector_category'],
                activity=company_data['activity']
            )
            document.append(intro)
            document.append("")  # Línea en blanco
        
        # Fecha de última actualización
        document.append("*Fecha de última actualización: Mayo 2025*")
        document.append("")  # Línea en blanco
        
        # Añadir secciones principales
        for section_id in sections_to_include:
            section_options = legal_sections.get(section_id, {}).get(complexity, [])
            if not section_options:
                section_options = legal_sections.get(section_id, {}).get('standard', [])
            
            if section_options:
                # Título de sección
                section_title = section_format.format(title=get_section_title(section_id))
                document.append(section_title)
                document.append("")  # Línea en blanco
                
                # Contenido de sección
                section_content = random.choice(section_options)
                
                # Personalizar el contenido
                section_content = personalize_section_content(section_content, company_data, section_id)
                
                # Añadir referencias al RGPD según complejidad
                if complexity == 'advanced' and random.random() < 0.7:
                    rgpd_refs = gdpr_references.get('privacy_policy', {}).get(section_id, [])
                    if rgpd_refs and random.random() < 0.8:
                        ref = random.choice(rgpd_refs)
                        section_content += f"\n\n{ref}"
                
                document.append(section_content)
                document.append("")  # Línea en blanco
                
                # Añadir cláusulas especiales en algunas secciones (solo para avanzado o estándar)
                if complexity != 'basic' and section_id in legal_clauses:
                    clause_options = legal_clauses.get(section_id, [])
                    if clause_options and random.random() < 0.7:
                        clause = random.choice(clause_options)
                        clause = personalize_section_content(clause, company_data, section_id)
                        document.append(clause)
                        document.append("")  # Línea en blanco
        
        # Unir todo el documento
        return "\n".join(document)
    except Exception as e:
        print(f"Error generando política de privacidad: {e}")
        return privacy_policy_fallback(company_data)

def generate_consent_clause(client, company_data, complexity):
    """Genera una cláusula de consentimiento personalizada"""
    try:
        # Cargar recursos legales
        legal_clauses = client._load_legal_resource('legal_clauses').get('consent', {})
        legal_phrases = client._load_legal_resource('legal_phrases').get('consent', {})
        
        # Si no se pueden cargar los recursos, usar plantilla de respaldo
        if not legal_clauses:
            return consent_clause_fallback(company_data)
        
        # Determinar finalidad específica del consentimiento
        purpose_text, purpose_title = determine_consent_purpose(company_data)
        
        # Seleccionar formato según complejidad
        if complexity == 'basic':
            template = legal_clauses.get('basic', [""])[0]
            introduction = legal_phrases.get('intro', {}).get('basic', [""])[0]
            footer = legal_phrases.get('footer', {}).get('basic', [""])[0]
        elif complexity == 'advanced':
            template = legal_clauses.get('advanced', [""])[0]
            introduction = legal_phrases.get('intro', {}).get('advanced', [""])[0]
            footer = legal_phrases.get('footer', {}).get('advanced', [""])[0]
        else:  # standard
            template = legal_clauses.get('standard', [""])[0]
            introduction = legal_phrases.get('intro', {}).get('standard', [""])[0]
            footer = legal_phrases.get('footer', {}).get('standard', [""])[0]
        
        # Si no tenemos plantilla, usar plantilla de respaldo
        if not template:
            return consent_clause_fallback(company_data)
        
        # Personalizar campos
        document = template.format(
            company=company_data['company_name'],
            purpose_title=purpose_title,
            purpose=purpose_text,
            email=company_data['email'],
            data_types=', '.join(company_data['data_types']),
            conservation_period="durante el tiempo necesario para cumplir con la finalidad para la que fueron recabados y para determinar las posibles responsabilidades que se pudieran derivar de dicha finalidad",
            introduction=introduction.format(company=company_data['company_name']),
            footer=footer.format(company=company_data['company_name']),
            current_year="2025"
        )
        
        return document
    except Exception as e:
        print(f"Error generando cláusula de consentimiento: {e}")
        return consent_clause_fallback(company_data)

def generate_processing_register(client, company_data, complexity):
    """Genera un registro de actividades de tratamiento personalizado"""
    try:
        # Usar directamente la plantilla de respaldo para garantizar consistencia
        # Esto evita problemas con contenido extraño generado por la IA
        base_template = """
# {title}

*{subtitle}*

*Fecha de elaboración: Mayo 2025*

## Datos del Responsable del Tratamiento

| Campo | Valor |
|-------|-------|
| **Responsable** | {company_name} |
| **NIF/CIF** | {tax_id} |
| **Dirección** | {address} |
| **Email de contacto** | {email} |
| **Email DPD** | {dpo_email} |
| **Sector de actividad** | {sector} |

## Actividades de Tratamiento

{activities}

## Transferencias Internacionales de Datos

| ¿Realiza transferencias? | Países | Garantías |
|--------------------------|--------|-----------|
| {transfers_text} | {transfers_countries} | {transfers_guarantees} |

{security_section}

---

*Registro elaborado por: {company_name}*  
*Aprobado por: Dirección General*  
*Fecha de aprobación: Mayo 2025*  
*Próxima revisión: Mayo 2026*
"""

        # Configurar formato según complejidad
        if complexity == 'basic':
            title = f"Registro de Actividades de Tratamiento"
            subtitle = f"Documento elaborado para {company_data['company_name']} en cumplimiento del Artículo 30 del RGPD"
        elif complexity == 'advanced':
            title = f"REGISTRO DE ACTIVIDADES DE TRATAMIENTO DE DATOS PERSONALES"
            subtitle = f"{company_data['company_name']} | Art. 30 RGPD"
        else:  # standard
            title = f"Registro de Actividades de Tratamiento"
            subtitle = f"{company_data['company_name']} - Cumplimiento Art. 30 RGPD"

        # Generar actividades de tratamiento
        activities_content = []
        for i, purpose_data in enumerate(company_data['purposes'], 1):
            purpose = purpose_data.get('purpose', '')
            legal_basis = purpose_data.get('legal_basis', '')
            
            activity_template = f"""
### Actividad {i}: {purpose.title()}

| Aspecto | Descripción |
|---------|-------------|
| **Finalidad** | {purpose} |
| **Base jurídica** | {legal_basis} |
| **Categorías de interesados** | Clientes, Potenciales clientes, Proveedores, Empleados |
| **Categorías de datos** | {', '.join(company_data['data_types'])} |
| **Plazos de conservación** | Durante la relación contractual y el período legal obligatorio. Máximo 5 años tras finalizar la relación según criterios fiscales y mercantiles. |
"""
            
            # Añadir medidas específicas según complejidad
            if complexity == 'advanced':
                activity_template += """| **Medidas técnicas** | Control de acceso lógico, Cifrado de datos sensibles, Copias de seguridad cifradas, Actualización de software, Auditorías de seguridad |
| **Medidas organizativas** | Formación de personal, Políticas de seguridad documentadas, Acuerdos de confidencialidad, Contratos con encargados del tratamiento |"""
            else:
                activity_template += """| **Medidas de seguridad** | Control de acceso, Copias de seguridad, Cifrado de datos sensibles, Formación del personal, Políticas documentadas |"""
            
            activities_content.append(activity_template)
        
        # Unir todas las actividades
        activities = "\n".join(activities_content)
        
        # Preparar datos de transferencias
        if company_data.get('international_transfers'):
            transfers_text = "Sí"
            transfers_countries = "Estados Unidos, Unión Europea"
            transfers_guarantees = "Cláusulas contractuales tipo aprobadas por la Comisión Europea, Decisiones de adecuación"
        else:
            transfers_text = "No"
            transfers_countries = "No aplica"
            transfers_guarantees = "No aplica"
        
        # Preparar sección de seguridad para nivel avanzado
        if complexity == 'advanced':
            security_section = """
## Medidas de Seguridad Detalladas

### 1. Marco Normativo Aplicado

{company_name} ha implementado un completo Sistema de Gestión de Seguridad de la Información (SGSI) basado en:

- Reglamento General de Protección de Datos (RGPD)
- Ley Orgánica 3/2018 (LOPDGDD)
- Esquema Nacional de Seguridad (ENS) - RD 311/2022
- Estándares ISO/IEC 27001 y 27002

### 2. Análisis de Riesgos y Evaluación de Impacto

Se ha realizado un análisis de riesgos siguiendo la metodología MAGERIT, identificando:

- Activos de información críticos
- Amenazas potenciales y su probabilidad
- Impacto potencial de cada riesgo
- Cálculo del nivel de riesgo resultante

Para tratamientos de alto riesgo, se ha realizado una Evaluación de Impacto (EIPD) conforme al art. 35 del RGPD.

### 3. Medidas Técnicas Implementadas

#### 3.1. Control de Accesos
- Política de contraseñas robustas (mínimo 12 caracteres, complejidad)
- Autenticación multifactor (MFA) para accesos privilegiados
- Revisiones trimestrales de privilegios y cuentas
- Gestión automatizada de altas y bajas de usuarios
- Segregación de funciones técnicas

#### 3.2. Seguridad de la Información
- Cifrado AES-256 para datos en reposo
- Comunicaciones TLS 1.3 para datos en tránsito
- Pseudonimización de datos personales en entornos de prueba
- Clasificación de la información según nivel de sensibilidad
- DLP (Data Loss Prevention) para prevenir fugas de información

#### 3.3. Seguridad Operativa
- Bastionado de sistemas según CIS Benchmarks
- Gestión de parches de seguridad (SLA: Críticos 14 días)
- Escaneo trimestral de vulnerabilidades
- Sistema de correlación de eventos (SIEM)
- Copias de seguridad cifradas con pruebas de recuperación

#### 3.4. Seguridad Perimetral
- Arquitectura de red segmentada por niveles
- Firewalls de nueva generación (NGFW)
- Sistema de prevención de intrusiones (IPS)
- Protección DDoS
- Protección contra amenazas avanzadas (ATP)

### 4. Medidas Organizativas

#### 4.1. Gobierno de la Seguridad
- Comité de Seguridad trimestral
- Política de Seguridad de la Información
- Procedimientos documentados para todos los procesos
- Asignación formal de responsabilidades
- Revisión anual del SGSI

#### 4.2. Gestión de Personal
- Formación anual en protección de datos para todo el personal
- Formación específica para perfiles técnicos
- Acuerdos de confidencialidad (NDA)
- Procedimiento de gestión de salidas
- Concienciación periódica mediante simulaciones de phishing

#### 4.3. Continuidad de Negocio
- Plan de Continuidad de Negocio documentado
- Análisis de Impacto en el Negocio (BIA)
- Pruebas anuales de recuperación ante desastres
- Planes de respuesta a incidentes
- Redundancia de sistemas críticos

### 5. Evaluación y Mejora Continua

#### 5.1. Auditorías y Controles
- Auditoría externa anual de cumplimiento
- Auditorías internas semestrales
- Pentesting anual por tercero especializado
- Revisión trimestral de controles de seguridad
- Gestión de indicadores de seguridad (KPIs)

#### 5.2. Gestión de Incidentes
- Procedimiento documentado de gestión de incidentes
- Equipo de respuesta a incidentes de seguridad
- Canal de notificación interno 24/7
- Proceso de lecciones aprendidas
- Simulaciones anuales de respuesta a incidentes

Las medidas indicadas se revisan y actualizan periódicamente, quedando documentadas las revisiones y cambios en el Sistema de Gestión de Seguridad de la Información.
""".format(company_name=company_data['company_name'])
        else:
            security_section = """
## Medidas de Seguridad

En cumplimiento del artículo 32 del RGPD, {company_name} ha implementado las siguientes medidas técnicas y organizativas:

### Medidas Técnicas
- Control de acceso y autenticación
- Cifrado de datos sensibles
- Copias de seguridad periódicas
- Actualización de sistemas
- Registro de actividad

### Medidas Organizativas
- Política de protección de datos
- Formación del personal
- Gestión de incidentes de seguridad
- Acuerdos de confidencialidad
- Evaluación periódica de riesgos
""".format(company_name=company_data['company_name'])
        
        # Completar la plantilla con todos los datos
        document = base_template.format(
            title=title,
            subtitle=subtitle,
            company_name=company_data['company_name'],
            tax_id=company_data.get('tax_id', 'B12345678'),
            address=company_data.get('address', 'Calle Principal 123, 28001 Madrid'),
            email=company_data['email'],
            dpo_email=company_data.get('dpo_email', 'No aplica'),
            sector=company_data.get('sector_category', 'empresarial'),
            activities=activities,
            transfers_text=transfers_text,
            transfers_countries=transfers_countries,
            transfers_guarantees=transfers_guarantees,
            security_section=security_section
        )
        
        return document
    except Exception as e:
        print(f"Error generando registro de actividades: {e}")
        return processing_register_fallback(company_data)

def generate_generic_document(company_data):
    """Genera un documento genérico cuando no se especifica el tipo"""
    company_name = company_data.get('company_name', 'Empresa')
    
    return f"""
# Documento RGPD para {company_name}

Este documento ha sido generado automáticamente por el Asistente RGPD para PYMES.

El sistema puede generar los siguientes tipos de documentos:
- Políticas de privacidad
- Cláusulas de consentimiento
- Registro de actividades de tratamiento

Por favor, seleccione uno de estos tipos de documentos específicos para generar un documento completo adaptado a las necesidades de su empresa.

*Documento generado por Asistente RGPD para PYMES*
"""
