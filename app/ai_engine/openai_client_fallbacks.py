def privacy_policy_fallback(company_data):
    """Plantilla de respaldo para política de privacidad"""
    company_name = company_data.get('company_name', 'Empresa')
    email = company_data.get('email', f"info@{company_name.lower().replace(' ', '')}.es")
    
    return f"""
# Política de Privacidad de {company_name}

## 1. Identificación del Responsable del Tratamiento

**Responsable**: {company_name}  
**Dirección**: Calle Principal 123, 28001 Madrid  
**Contacto**: {email}  
**NIF/CIF**: B12345678  

## 2. Finalidades del tratamiento

En {company_name} tratamos los datos personales que nos facilita con las siguientes finalidades:

- Gestión de la relación comercial con clientes
- Envío de comunicaciones comerciales
- Respuesta a solicitudes de información
- Cumplimiento de obligaciones legales

## 3. Legitimación 

El tratamiento de sus datos se fundamenta en las siguientes bases legales:

- **Ejecución de un contrato**: Para la gestión de la relación comercial.
- **Consentimiento del interesado**: Para el envío de comunicaciones comerciales.
- **Interés legítimo**: Para la mejora de nuestros servicios.
- **Obligación legal**: Para el cumplimiento de obligaciones fiscales y legales.

## 4. Plazo de conservación

Sus datos personales se conservarán mientras se mantenga la relación comercial y no solicite su supresión y, en todo caso, durante los plazos previstos en las disposiciones legales aplicables.

## 5. Destinatarios

Sus datos podrán ser comunicados a:

- Administraciones Públicas en los casos previstos por la ley
- Entidades financieras para la gestión de cobros y pagos
- Proveedores de servicios necesarios para nuestra actividad

## 6. Derechos

Puede ejercer sus derechos de:

- Acceso
- Rectificación
- Supresión
- Oposición
- Limitación del tratamiento
- Portabilidad

Enviando un correo electrónico a {email} o dirigiéndose por escrito a nuestra dirección postal.

## 7. Medidas de Seguridad

Hemos implementado medidas técnicas y organizativas adecuadas para garantizar la seguridad de sus datos personales.

## 8. Actualizaciones de la política de privacidad

Podemos actualizar esta política de privacidad periódicamente. La última versión estará siempre disponible en nuestra página web.

*Última actualización: Mayo 2025*
"""

def consent_clause_fallback(company_data):
    """Plantilla de respaldo para cláusula de consentimiento"""
    company_name = company_data.get('company_name', 'Empresa')
    email = company_data.get('email', f"info@{company_name.lower().replace(' ', '')}.es")
    
    return f"""
# Cláusula de Consentimiento para Tratamiento de Datos

En cumplimiento del Reglamento General de Protección de Datos (RGPD), le informamos que los datos personales que nos proporciona serán tratados por **{company_name}** como responsable del tratamiento.

**Finalidad del tratamiento**: Sus datos serán utilizados para gestionar su solicitud y enviarle información sobre nuestros productos y servicios.

**Base jurídica**: El tratamiento se basa en su consentimiento explícito al marcar la casilla correspondiente.

**Conservación**: Sus datos se conservarán mientras mantenga su relación con {company_name} o hasta que solicite su eliminación.

**Destinatarios**: Sus datos no serán cedidos a terceros salvo obligación legal.

**Derechos**: Puede ejercer sus derechos de acceso, rectificación, supresión, oposición, limitación y portabilidad enviando un correo electrónico a {email}.

□ **Acepto recibir comunicaciones comerciales** de {company_name} sobre productos y servicios que puedan ser de mi interés.

Entiendo que puedo retirar mi consentimiento en cualquier momento, enviando un correo electrónico a {email}, sin que ello afecte a la licitud del tratamiento basado en el consentimiento previo a su retirada.

Puede consultar información adicional sobre el tratamiento de sus datos en nuestra [Política de Privacidad](#).

*Última actualización: Mayo 2025*
"""

def processing_register_fallback(company_data):
    """Plantilla de respaldo para registro de actividades"""
    company_name = company_data.get('company_name', 'Empresa')
    email = company_data.get('email', f"info@{company_name.lower().replace(' ', '')}.es")
    dpo_email = company_data.get('dpo_email', f"dpo@{company_name.lower().replace(' ', '')}.es")
    
    return f"""
# Registro de Actividades de Tratamiento - {company_name}

## Datos del Responsable

| Campo | Valor |
|-------|-------|
| **Responsable** | {company_name} |
| **NIF/CIF** | B12345678 |
| **Dirección** | Calle Principal 123, 28001 Madrid |
| **Email de contacto** | {email} |
| **Email DPD** | {dpo_email if company_data.get('has_dpo') else 'No aplica'} |

## Actividades de Tratamiento

### 1. Gestión de Clientes

| Aspecto | Descripción |
|---------|-------------|
| **Finalidad** | Gestión de la relación comercial con clientes |
| **Base jurídica** | Ejecución de un contrato, Interés legítimo |
| **Categorías de interesados** | Clientes, Potenciales clientes |
| **Categorías de datos** | Datos identificativos, Datos de contacto, Datos comerciales |
| **Plazos de conservación** | Durante la relación contractual y el período legal obligatorio |
| **Medidas de seguridad** | Control de acceso, Copias de seguridad, Cifrado de datos sensibles |

### 2. Marketing y Comunicaciones

| Aspecto | Descripción |
|---------|-------------|
| **Finalidad** | Envío de comunicaciones comerciales |
| **Base jurídica** | Consentimiento del interesado, Interés legítimo |
| **Categorías de interesados** | Clientes, Potenciales clientes, Suscriptores |
| **Categorías de datos** | Datos identificativos, Datos de contacto, Preferencias comerciales |
| **Plazos de conservación** | Mientras el interesado no retire su consentimiento |
| **Medidas de seguridad** | Control de acceso, Segmentación de datos, Cifrado en transmisión |

## Transferencias internacionales de datos

| ¿Realiza transferencias? | Países | Garantías |
|--------------------------|--------|-----------|
| {'Sí' if company_data.get('international_transfers') else 'No'} | {'Estados Unidos, Unión Europea' if company_data.get('international_transfers') else 'No aplica'} | {'Cláusulas contractuales tipo, Decisiones de adecuación' if company_data.get('international_transfers') else 'No aplica'} |

## Medidas técnicas y organizativas de seguridad

- Control de acceso físico a los servidores y CPDs
- Control de acceso lógico a los sistemas y aplicaciones
- Minimización de datos y seudonimización cuando sea posible
- Cifrado de datos sensibles
- Copias de seguridad periódicas
- Auditorías de seguridad y evaluación de riesgos
- Formación del personal en materia de protección de datos

*Fecha de creación: Mayo 2025*  
*Última actualización: Mayo 2025*
"""

def generic_document_fallback(prompt):
    """Plantilla de respaldo para documento genérico"""
    from .openai_client_utils import normalize_for_email
    import re
    
    # Extraer nombre de empresa con regex simple
    company_match = re.search(r"empresa (?:llamada |denominada |conocida como )?([^,\.]+)", prompt, re.IGNORECASE)
    if company_match:
        company_name = company_match.group(1).strip()
    else:
        company_match = re.search(r"para ([^,\.]+)", prompt)
        if company_match:
            company_name = company_match.group(1).strip()
        else:
            company_name = "Empresa"
    
    return f"""
# Documento RGPD para {company_name}

Este documento ha sido generado por el Asistente RGPD para PYMES.

El sistema puede generar los siguientes tipos de documentos personalizados para su empresa:
- Políticas de privacidad
- Cláusulas de consentimiento
- Registro de actividades de tratamiento

Por favor, seleccione uno de estos tipos de documentos específicos para generar un documento completo adaptado a las necesidades de su empresa.

*Documento generado por Asistente RGPD para PYMES*
"""

def get_fallback_document(client, prompt, company_data=None):
    """Proporciona un documento de respaldo cuando falla la generación"""
    disclaimer = "\n\n---\n*Este documento ha sido generado usando una plantilla de respaldo debido a un error en la generación.*"
    
    # Si no se proporcionó company_data, crear una versión mínima
    if company_data is None:
        company_data = {'company_name': 'la empresa', 'email': 'contacto@empresa.es'}
    
    if "política de privacidad" in prompt.lower():
        return privacy_policy_fallback(company_data) + disclaimer
    elif "cláusula de consentimiento" in prompt.lower():
        return consent_clause_fallback(company_data) + disclaimer
    elif "registro de actividades" in prompt.lower():
        return processing_register_fallback(company_data) + disclaimer
    else:
        return generic_document_fallback(prompt) + disclaimer
