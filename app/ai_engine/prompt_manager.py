class PromptManager:
    """Gestiona la creación de prompts para diferentes tipos de documentos"""
    
    @staticmethod
    def create_privacy_policy_prompt(company_data):
        """Crea un prompt para generar una política de privacidad"""
        company_name = company_data.get('name', 'la empresa')
        sector = company_data.get('sector', 'empresarial')
        activity = company_data.get('activity', 'actividad comercial')
        data_types = company_data.get('data_categories', []) or company_data.get('data_types', ['datos identificativos'])
        
        # Convertir los propósitos/finalidades a un formato más legible
        purposes = []
        if company_data.get('purposes'):
            for p in company_data.get('purposes'):
                if isinstance(p, dict):
                    purposes.append(p.get('description', ''))
                else:
                    purposes.append(p)
        
        if not purposes:
            purposes = ['gestión de clientes', 'cumplimiento de obligaciones legales']
        
        return f"""Crea una Política de Privacidad completa para {company_name}, una empresa del sector {sector} dedicada a {activity}.

Esta política debe cumplir con el Reglamento General de Protección de Datos (RGPD) de la Unión Europea.

Datos específicos a incluir:
- Nombre de la empresa: {company_name}
- Tipos de datos que recoge: {', '.join(data_types)}
- Finalidades del tratamiento: {', '.join(purposes)}
- {"La empresa tiene DPO designado" if company_data.get('has_dpo') else "La empresa no tiene DPO designado"}
- {"La empresa realiza transferencias internacionales" if company_data.get('international_transfers') else "La empresa no realiza transferencias internacionales"}

IMPORTANTE: La política debe tener una estructura clara y coherente con las siguientes secciones NUMERADAS en este orden exacto:
1. Identificación del Responsable del Tratamiento
2. Finalidades del tratamiento
3. Legitimación y Bases Jurídicas
4. Categorías de Datos Tratados
5. Criterios de Conservación
6. Destinatarios de los Datos
7. Derechos de los Interesados
8. Medidas de Seguridad
9. Actualizaciones de la política de privacidad

NO incluyas ninguna otra sección. NO incluyas ningún otro contenido que no sea relevante para una política de privacidad, como términos y condiciones, propiedad del sitio web o avisos de cookies.

Cada sección debe ser detallada, específica y adaptada a la información proporcionada sobre la empresa.
"""
    
    @staticmethod
    def create_consent_clause_prompt(company_data, purpose):
        """Crea un prompt para generar una cláusula de consentimiento"""
        company_name = company_data.get('name', 'la empresa')
        
        purpose_descriptions = {
            'contact_form': 'formulario de contacto en el sitio web',
            'newsletter': 'suscripción al boletín de noticias',
            'marketing': 'envío de comunicaciones comerciales personalizadas',
            'cookies': 'uso de cookies no esenciales en el sitio web',
            'third_party': 'cesión de datos a terceros'
        }
        
        purpose_description = purpose_descriptions.get(purpose, purpose)
        
        return f"""Crea una cláusula de consentimiento RGPD profesional y completa para {company_name}, 
específicamente para obtener el consentimiento de los usuarios para el {purpose_description}.

La cláusula debe:
1. Ser clara y en lenguaje sencillo
2. Explicar específicamente qué datos se recogerán
3. Detallar para qué se usarán exactamente esos datos
4. Informar sobre el derecho a retirar el consentimiento
5. Si aplica, mencionar posibles transferencias de datos
6. Incluir la forma de contacto para ejercer derechos
7. Incluir casillas de verificación explícitas
8. Evitar lenguaje técnico complejo
9. Vincular a la política de privacidad completa

IMPORTANTE: La cláusula debe ser legalmente sólida según el RGPD, pero también comprensible para el usuario medio. 
NO incluyas ningún otro contenido que no sea relevante para una cláusula de consentimiento.

Estructura sugerida:
- Título descriptivo
- Identificación del responsable
- Finalidad del tratamiento
- Base jurídica (consentimiento)
- Derechos del usuario
- Casilla de marcado para el consentimiento explícito
- Información sobre la revocación del consentimiento
"""
        
    @staticmethod
    def create_data_processing_register_prompt(company_data):
        """Crea un prompt para generar un registro de actividades de tratamiento"""
        company_name = company_data.get('name', 'la empresa')
        sector = company_data.get('sector', 'empresarial')
        data_types = company_data.get('data_categories', []) or company_data.get('data_types', ['datos identificativos'])
        
        # Convertir los propósitos/finalidades a un formato más legible
        purposes = []
        if company_data.get('purposes'):
            for p in company_data.get('purposes'):
                if isinstance(p, dict):
                    purposes.append(p.get('description', ''))
                else:
                    purposes.append(p)
                    
        if not purposes:
            purposes = ['gestión de clientes', 'cumplimiento de obligaciones legales']
        
        return f"""Crea un Registro de Actividades de Tratamiento completo según el Artículo 30 del RGPD para {company_name}, 
empresa del sector {sector}.

Incluye las siguientes actividades de tratamiento basadas en las finalidades de la empresa: {', '.join(purposes)}.

IMPORTANTE: El documento debe tener una estructura clara y ordenada con las siguientes secciones:
1. Datos del Responsable del Tratamiento
2. Actividades de Tratamiento (una subsección para cada finalidad)
3. Transferencias internacionales de datos
4. Medidas técnicas y organizativas de seguridad

Para cada actividad de tratamiento, detalla:
- Finalidad específica
- Base jurídica
- Categorías de interesados
- Categorías de datos personales tratados: {', '.join(data_types)}
- Categorías de destinatarios
- Plazos de conservación
- Medidas de seguridad aplicadas

El documento debe estar estructurado preferiblemente en formato tabular para cada actividad de tratamiento, ser exhaustivo y cumplir todos los requisitos legales del RGPD.

NO incluyas ningún otro contenido que no sea relevante para un registro de actividades de tratamiento.
"""
