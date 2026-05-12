import os
import time
import random
import re
import json
from string import Template
from ctransformers import AutoModelForCausalLM
from huggingface_hub import hf_hub_download

# Importaciones de los otros archivos
from .openai_client_utils import (
    split_into_sections, 
    extract_ai_response, 
    clean_ai_output,
    normalize_for_email
)
from .openai_client_generation import (
    generate_privacy_policy,
    generate_consent_clause,
    generate_processing_register,
    generate_generic_document
)
from .openai_client_fallbacks import (
    privacy_policy_fallback,
    consent_clause_fallback,
    processing_register_fallback,
    generic_document_fallback,
    get_fallback_document
)
from .openai_client_resources import (
    get_legal_sections,
    get_legal_clauses,
    get_legal_phrases,
    get_variant_intros,
    get_gdpr_references
)

class AIClient:
    def __init__(self):
        # Rutas para los modelos y recursos
        base_dir = os.path.abspath(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
        self.models_dir = os.path.join(base_dir, 'models')
        self.legal_resources_dir = os.path.join(base_dir, 'legal_resources')
        os.makedirs(self.models_dir, exist_ok=True)
        os.makedirs(self.legal_resources_dir, exist_ok=True)
        
        # Configuración del modelo - usamos un modelo más ligero para la personalización
        self.model_name = "TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF"
        self.model_file = "tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf"
        
        # Inicializar modelo y recursos legales
        self.model = None
        self._initialize_legal_resources()
        
        print(f"AIClient inicializado. Se usará el modelo local: {self.model_name}")
    
    def _initialize_legal_resources(self):
        """Inicializa los recursos legales si no existen"""
        # Estructuras base para documentos legales
        resources = {
            'legal_sections': get_legal_sections(),
            'legal_clauses': get_legal_clauses(),
            'legal_phrases': get_legal_phrases(),
            'variant_intros': get_variant_intros(),
            'gdpr_references': get_gdpr_references(),
        }
        
        # Guardar recursos
        for resource_name, content in resources.items():
            file_path = os.path.join(self.legal_resources_dir, f'{resource_name}.json')
            if not os.path.exists(file_path):
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(content, f, ensure_ascii=False, indent=2)
    
    def _load_model(self):
        """Carga el modelo si no está ya cargado"""
        if self.model is None:
            print(f"Cargando modelo {self.model_name}...")
            
            # Descargar modelo si no existe localmente
            model_path = os.path.join(self.models_dir, self.model_file)
            if not os.path.exists(model_path):
                print(f"Descargando modelo a {model_path}...")
                model_path = hf_hub_download(
                    repo_id=self.model_name,
                    filename=self.model_file,
                    local_dir=self.models_dir
                )
            
            # Cargar el modelo con parámetros optimizados
            try:
                self.model = AutoModelForCausalLM.from_pretrained(
                    model_path,
                    model_type="llama",
                    local_files_only=True,
                    context_length=2048,
                    threads=4,          
                    gpu_layers=0        # Usar CPU para compatibilidad máxima
                )
                print("Modelo cargado correctamente.")
            except Exception as e:
                print(f"Error al cargar modelo: {e}")
                self.model = None  # Asegurar que el modelo sea None en caso de error
    
    def _load_legal_resource(self, resource_name):
        """Carga un recurso legal desde el archivo JSON"""
        file_path = os.path.join(self.legal_resources_dir, f'{resource_name}.json')
        if os.path.exists(file_path):
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error al cargar recurso {resource_name}: {e}")
        return {}
    
    def generate_document(self, prompt, company_data, document_type=None, max_tokens=1000):
        """
        Genera un documento usando el modelo híbrido: plantillas + IA
        """
        try:
            # Cargar el modelo si no está cargado (pero no bloquear si falla)
            self._load_model()
            
            # Añadir un identificador aleatorio para tracking
            random_id = str(random.randint(10000, 99999))
            
            # Extraer información clave del prompt y datos de la empresa para análisis legal
            company_info = self._extract_company_data(prompt, company_data)
            
            # Usar el document_type pasado si existe, si no detectarlo del prompt
            if document_type:
                doc_type = document_type
                # Detectar solo la complejidad
                _, complexity = self._analyze_legal_requirements(prompt)
            else:
                # Detectar tipo y complejidad desde el prompt
                doc_type, complexity = self._analyze_legal_requirements(prompt)
            
            print(f"Generando {doc_type} (complejidad: {complexity}) con ID: {random_id}...")
            start_time = time.time()
            
            # NIVEL 1: Generar estructura base con plantillas legales
            if doc_type == 'privacy_policy':
                result = generate_privacy_policy(self, company_info, complexity)
            elif doc_type == 'consent_clause':
                result = generate_consent_clause(self, company_info, complexity)
            elif doc_type == 'processing_register':
                result = generate_processing_register(self, company_info, complexity)
            else:
                result = generate_generic_document(company_info)
            
            # Verificar que el documento base es válido
            if not self._verify_document_completeness(result, doc_type):
                print("Documento base incompleto. Usando plantilla de respaldo.")
                result = get_fallback_document(self, prompt, company_data)
            
            # NIVEL 2: Personalizar con el modelo de IA si está disponible
            if self.model is not None:
                result = self._enhance_document_with_ai(result, company_info, doc_type, complexity)
            
            # NIVEL 3: Añadir variaciones programáticas
            result = self._add_document_variations(result, company_info, doc_type, complexity)
            
            # Verificación final de completitud
            if not self._verify_document_completeness(result, doc_type):
                print("Documento final incompleto. Usando plantilla de respaldo.")
                result = get_fallback_document(self, prompt, company_data)
            
            # Añadir indicación de generación
            generation_note = f"*Este documento ha sido generado mediante inteligencia artificial especializada en normativa RGPD. (Ref: {random_id}/GDPR-{complexity.upper()})*"
            
            # Formato específico para añadir la nota según el documento
            if "# " in result:
                # Dividir por secciones principales (encabezados H1)
                sections = re.split(r'(# [^\n]+)', result)
                if len(sections) > 2:  # Tenemos al menos un encabezado y contenido
                    # Añadir la nota después del título principal
                    result = sections[0] + sections[1] + "\n\n" + generation_note + "\n\n" + ''.join(sections[2:])
                else:
                    result += f"\n\n---\n{generation_note}"
            else:
                result += f"\n\n---\n{generation_note}"
            
            end_time = time.time()
            print(f"Documento generado en {end_time - start_time:.2f} segundos.")
            
            return result
            
        except Exception as e:
            print(f"Error al generar documento: {e}")
            return get_fallback_document(self, prompt, company_data)

    def _verify_document_completeness(self, document, doc_type):
        """Verifica que el documento cumple todos los requisitos legales mínimos y tiene estructura coherente"""
        if not document:
            print("Documento vacío")
            return False
            
        # Verificar longitud mínima según tipo de documento
        min_length = {
            "privacy_policy": 500,
            "consent_clause": 150,  # Las cláusulas de consentimiento son naturalmente más cortas
            "processing_register": 400
        }.get(doc_type, 300)  # Valor por defecto para tipos desconocidos
        
        if len(document) < min_length:
            print(f"Documento demasiado corto ({len(document)} caracteres) para {doc_type}")
            return False
            
        # Verificar secciones obligatorias según tipo de documento
        required_sections = {
            "privacy_policy": ["Responsable", "Finalidades", "Legitimación", "Derechos"],
            "consent_clause": ["Finalidad", "datos"],  # Quitamos "consentimiento" de la lista
            "processing_register": ["Responsable", "Actividades", "Tratamiento"]
        }
        
        # Términos alternativos para consentimiento en cláusulas
        consent_terms = ["consentimiento", "consiento", "acepto", "autorizo", "permito"]
        
        # Obtener los términos requeridos para este tipo de documento
        required_terms = required_sections.get(doc_type, [])
        
        # Verificar que el documento contiene los términos requeridos
        for term in required_terms:
            if term.lower() not in document.lower():
                print(f"Falta término obligatorio '{term}' en el documento")
                return False
        
        # Verificación especial para cláusulas de consentimiento
        if doc_type == "consent_clause":
            consent_found = any(term in document.lower() for term in consent_terms)
            if not consent_found:
                print("Falta un término de consentimiento en la cláusula")
                return False
        
        # NUEVAS VERIFICACIONES DE ESTRUCTURA solo para privacy_policy y processing_register
        if doc_type in ["privacy_policy", "processing_register"]:
            # Verificar numeración coherente de secciones
            section_pattern = r'(?:^|\n)#+\s+(\d+\.\s+[^\n]+)'
            sections = re.findall(section_pattern, document)
            
            if sections:
                try:
                    section_numbers = [int(s.split('.')[0]) for s in sections]
                    # Verificar duplicados en la numeración
                    if len(section_numbers) != len(set(section_numbers)):
                        print("Secciones duplicadas detectadas")
                        return False
                        
                    # Verificar saltos en la numeración
                    expected_sequence = list(range(min(section_numbers), max(section_numbers)+1))
                    if sorted(section_numbers) != expected_sequence:
                        print("Numeración de secciones inconsistente")
                        return False
                except:
                    # Si hay un error al procesar los números, probablemente hay un problema con el formato
                    pass
        
        # Verificar palabras clave extrañas que suelen indicar contenido mezclado
        non_standard_patterns = [
            r'SECCIÓN [A-Z]+:', 
            r'SECCIÓN ORIGINAL:', 
            r'Términos y condiciones',
            r'Propiedad del sitio web',
            r'Aviso de privacidad',
            r'LIVANGA'
        ]
        
        for pattern in non_standard_patterns:
            if re.search(pattern, document):
                print(f"Contenido no estándar detectado: {pattern}")
                return False
        
        # Verificar que no hay código HTML o scripts
        if re.search(r'<script|<style|<html|<body', document):
            print("Código HTML o scripts detectados")
            return False
            
        return True

    def _enhance_document_with_ai(self, content, company_data, doc_type, complexity):
        """Mejora el documento usando el modelo de IA de forma controlada"""
        try:
            # Dividir el documento en secciones para procesar por partes
            sections = split_into_sections(content)
            if not sections or len(sections) <= 1:
                return content  # No hay suficientes secciones para procesar
            
            # Seleccionar algunas secciones para mejorar (excepto la primera que suele ser el título)
            available_sections = list(range(1, len(sections)))
            # Determinar cuántas secciones mejorar según complejidad
            if complexity == 'basic':
                num_sections = min(2, len(available_sections))
            elif complexity == 'advanced':
                num_sections = min(4, len(available_sections))
            else:  # standard
                num_sections = min(3, len(available_sections))
                
            # Solo intentar seleccionar si hay suficientes secciones
            if num_sections > 0 and available_sections:
                sections_to_enhance = random.sample(available_sections, num_sections)
                
                # Procesar cada sección seleccionada
                for idx in sections_to_enhance:
                    section = sections[idx]
                    # Extraer título si existe
                    title_match = re.match(r'^(#+\s+[^\n]+)', section)
                    title = title_match.group(1) if title_match else ""
                    
                    # NUEVO: Verificar que no estamos mejorando una sección "extraña"
                    if re.search(r'SECCIÓN|Términos y condiciones|Propiedad|Aviso de privacidad', section):
                        continue  # Saltamos esta sección
                    
                    # Crear prompt específico según tipo de sección
                    if "Finalidades" in section:
                        prompt = f"""Como experto legal en RGPD, mejora la siguiente sección sobre finalidades 
                                    del tratamiento para una empresa de {company_data['sector_category']} 
                                    dedicada a {company_data['activity']}. 
                                    Mantén el formato de la sección original y TODAS las finalidades originales.
                                    IMPORTANTE: Mantén el título exactamente igual, NO añadas numeración nueva, 
                                    NO cambies el formato de numeración existente ni añadas otras secciones.
                                    Personaliza solo las explicaciones. Nivel de complejidad: {complexity}.
                                    
                                    SECCIÓN ORIGINAL:
                                    {section}"""
                    elif "Seguridad" in section:
                        prompt = f"""Como experto legal en RGPD, mejora esta sección sobre medidas de seguridad,
                                    adaptándola específicamente para una empresa de {company_data['sector_category']}.
                                    IMPORTANTE: Mantén el título exactamente igual, NO añadas numeración nueva,
                                    NO cambies el formato de numeración existente ni añadas otras secciones.
                                    Nivel de complejidad: {complexity}.
                                    
                                    SECCIÓN ORIGINAL:
                                    {section}"""
                    else:
                        prompt = f"""Como experto legal en RGPD, reescribe la siguiente sección de documento legal,
                                    manteniendo todo su significado jurídico pero con un estilo diferente.
                                    IMPORTANTE: Mantén el título exactamente igual, NO añadas numeración nueva,
                                    NO cambies el formato de numeración existente, NO añadas subsecciones nuevas.
                                    Nivel de complejidad: {complexity}. Personaliza para {company_data['company_name']}.
                                    
                                    SECCIÓN ORIGINAL:
                                    {section}"""
                    
                    # Procesar con el modelo
                    try:
                        response = self.model(prompt, max_new_tokens=800, temperature=0.7)
                        enhanced = extract_ai_response(response, prompt)
                        
                        # Verificar que la respuesta es válida y conserva el título
                        if enhanced and len(enhanced) > 50:
                            # NUEVO: Verificar que no se introduce contenido extraño
                            if not re.search(r'SECCIÓN [A-Z]+:|SECCIÓN ORIGINAL:|Términos y condiciones|Propiedad del sitio web', enhanced):
                                # Preservar el título original si no está en la respuesta mejorada
                                if title and title not in enhanced:
                                    enhanced = f"{title}\n\n{enhanced}"
                                sections[idx] = enhanced
                    except Exception as e:
                        print(f"Error al procesar sección {idx}: {e}")
                
                # NUEVO: Validar el documento completo reconstruido antes de devolverlo
                reconstructed = "\n\n".join(sections)
                if self._verify_section_consistency(reconstructed):
                    return reconstructed
                else:
                    print("La mejora por IA generó un documento inconsistente, devolviendo documento original")
                    return content
            
            return content
        except Exception as e:
            print(f"Error en mejora con IA: {e}")
            return content
            
    def _verify_section_consistency(self, document):
        """Verifica que el documento mantiene una estructura de secciones coherente"""
        # Extraer todas las líneas que contienen encabezados
        header_lines = re.findall(r'^#+\s+.+$', document, re.MULTILINE)
        
        # Verificar que no hay encabezados duplicados
        if len(header_lines) != len(set(header_lines)):
            return False
        
        # Verificar patrones no deseados
        unwanted_patterns = [
            r'SECCIÓN [A-Z]+:',
            r'SECCIÓN ORIGINAL:',
            r'<html', r'<script', r'<style',
            r'Términos y condiciones generales',
            r'Propiedad del sitio web',
            r'Aviso de privacidad\s+Este sitio web',
            r'Despite your impressive credentials',
            r'Even though your impressive credentials',
            r'IMPORTANT: Keep the title exactly',
            r'Gestion de Clients',
            r'Catégorie',
            r'Méthodes techniques',
            r'Datos identificativos básicos.*Datos de contacto',
            r'Cuales son los medidas',
            r'centro de emergencia',
            r'tarifa mensual de servicios',
            r'La Complementary Convención',
            r'Obligations Recibidas',
            r'Desafío de Evaluación'
        ]
        
        for pattern in unwanted_patterns:
            if re.search(pattern, document):
                print(f"Contenido no estándar detectado: {pattern}")
                return False
        
        # Verificar contenido en idiomas mezclados
        language_patterns = [
            r'Données', r'identitaires', r'basiques', r'Méthodes',
            r'pendant la relation contractuelle', r'contrôle de'
        ]
        
        language_matches = 0
        for pattern in language_patterns:
            if re.search(pattern, document):
                language_matches += 1
        
        # Si hay múltiples coincidencias, probablemente hay una mezcla de idiomas
        if language_matches >= 2:
            print(f"Detectada mezcla de idiomas con {language_matches} coincidencias")
            return False
        
        # Verificar longitud excesiva de secciones (posible contenido irrelevante)
        sections = document.split('\n\n')
        for section in sections:
            if len(section) > 3000:  # Si alguna sección es extremadamente larga
                print("Sección demasiado larga detectada")
                return False
        
        return True
    
    def _add_document_variations(self, content, company_data, doc_type, complexity):
        """Añade variaciones programáticas al documento"""
        try:
            # Reemplazar etiquetas de empresa específicas
            content = content.replace('{company}', company_data['company_name'])
            content = content.replace('{email}', company_data['email'])
            content = content.replace('{sector}', company_data['sector_category'])
            content = content.replace('{activity}', company_data['activity'])
            
            # Añadir variaciones de estilo según complejidad
            if complexity == 'basic':
                # Simplificar algunas frases legales complejas
                legal_simplifications = {
                    "de conformidad con lo establecido en": "según",
                    "a los efectos de": "para",
                    "le informamos que": "debe saber que",
                    "en virtud de": "según",
                    "en el supuesto de que": "si",
                }
                for complex_term, simple_term in legal_simplifications.items():
                    if random.random() < 0.6:  # 60% de probabilidad
                        content = content.replace(complex_term, simple_term)
            
            elif complexity == 'advanced':
                # Añadir referencias legales adicionales
                legal_references = [
                    "\n\nEsto está en consonancia con la interpretación del artículo 5.1 del RGPD realizada por el Comité Europeo de Protección de Datos.",
                    "\n\nLo anterior se alinea con lo establecido en las Directrices 2/2019 del CEPD.",
                    "\n\nTal y como establece la jurisprudencia del TJUE en su sentencia de 16 de julio de 2020, asunto C-311/18.",
                ]
                # Seleccionar algunas secciones para añadir referencias
                sections = split_into_sections(content)
                if len(sections) > 3:
                    idx = random.randint(2, len(sections)-1)
                    if len(sections[idx]) > 100:  # Solo añadir a secciones largas
                        sections[idx] += random.choice(legal_references)
                        content = "\n\n".join(sections)
            
            # Variaciones comunes para todos los niveles
            company_specific_examples = [
                f"Por ejemplo, en el caso de {company_data['company_name']}, esto implica que...",
                f"En el contexto específico de {company_data['activity']}, esto significa...",
                f"Como empresa del sector {company_data['sector_category']}, esto conlleva..."
            ]
            
            # Añadir ejemplos específicos en 1-2 lugares del documento
            for _ in range(random.randint(1, 2)):
                # Buscar un párrafo adecuado para insertar el ejemplo
                paragraphs = re.split(r'\n\n+', content)
                if len(paragraphs) > 3:
                    idx = random.randint(2, len(paragraphs)-1)
                    if len(paragraphs[idx]) > 100 and '##' not in paragraphs[idx]:
                        paragraphs[idx] += " " + random.choice(company_specific_examples)
                        content = "\n\n".join(paragraphs)
            
            return content
        except Exception as e:
            print(f"Error en variaciones de documento: {e}")
            return content
    
    def _analyze_legal_requirements(self, prompt):
        """
        Analiza el prompt para determinar tipo de documento y complejidad
        """
        # Determinar tipo de documento
        if "política de privacidad" in prompt.lower():
            doc_type = "privacy_policy"
        elif "cláusula de consentimiento" in prompt.lower():
            doc_type = "consent_clause"
        elif "registro de actividades" in prompt.lower():
            doc_type = "processing_register"
        else:
            doc_type = "generic"
        
        # Determinar nivel de complejidad solicitado
        complexity = "standard"  # Nivel por defecto
        
        # Analizar indicadores de complejidad
        complexity_indicators = {
            'basic': ['simple', 'básico', 'sencillo', 'corto', 'resumido'],
            'standard': ['estándar', 'normal', 'habitual', 'común'],
            'advanced': ['avanzado', 'detallado', 'completo', 'exhaustivo', 'extenso', 'profesional']
        }
        
        # Buscar indicadores en el prompt
        for level, indicators in complexity_indicators.items():
            if any(indicator in prompt.lower() for indicator in indicators):
                complexity = level
                break
        
        # Si menciona cumplimiento estricto o pleno, usar nivel avanzado
        strict_compliance = ['estricto', 'completo', 'total', 'pleno', 'máximo cumplimiento', 'cien por cien']
        if any(term in prompt.lower() for term in strict_compliance):
            complexity = 'advanced'
        
        return doc_type, complexity
    
    def _extract_company_data(self, prompt, company_data):
        """Extrae datos de la empresa desde el prompt con análisis legal"""
        data = {}
        
        # Datos básicos de la empresa (preferentemente desde company_data)
        data['company_name'] = company_data.get('name', '')
        data['legal_name'] = company_data.get('legal_name', data['company_name'])
        data['tax_id'] = company_data.get('tax_id', 'B12345678')
        
        # Normalizar nombre para usos legales
        if not data['legal_name']:
            data['legal_name'] = re.sub(r'\s+(S\.L\.|S\.A\.|S\.L\.U\.)\s*$', '', data['company_name'], flags=re.IGNORECASE)
        
        # Generar variantes del nombre para documentos legales
        data['legal_variants'] = [
            data['company_name'],
            f"{data['legal_name']} (en adelante, \"la Entidad\")",
            f"{data['legal_name']} (en adelante, \"el Responsable del Tratamiento\")",
            f"{data['legal_name']}"
        ]
        
        # Dirección completa formateada
        if company_data.get('address') and company_data.get('postal_code') and company_data.get('city'):
            data['address'] = f"{company_data['address']}, {company_data['postal_code']} {company_data['city']}"
            if company_data.get('province'):
                data['address'] += f", {company_data['province']}"
        else:
            data['address'] = "Calle Principal 123, 28001 Madrid"
        
        # Datos de contacto verificados
        data['email'] = company_data.get('email', '')
        if not data['email'] or '@' not in data['email']:
            data['email'] = f"info@{normalize_for_email(data['company_name'])}.es"
        
        data['phone'] = company_data.get('phone', '912345678')
        data['website'] = company_data.get('website', '')
        
        # Extraer sector empresarial con categorización legal
        data['sector'] = company_data.get('sector', 'empresarial')
        data['sector_category'] = data['sector']
        
        # Actividad empresarial
        data['activity'] = company_data.get('activity', 'actividades comerciales')
        
        # Flags para características especiales con interpretación legal
        data['has_dpo'] = company_data.get('has_dpo', False)
        if data['has_dpo'] and company_data.get('dpo_info'):
            data['dpo_name'] = company_data['dpo_info'].get('name', '')
            data['dpo_email'] = company_data['dpo_info'].get('email', '')
            if not data['dpo_email'] or '@' not in data['dpo_email']:
                data['dpo_email'] = f"dpo@{normalize_for_email(data['company_name'])}.es"
            data['dpo_phone'] = company_data['dpo_info'].get('phone', data['phone'])
            data['dpo_external'] = company_data['dpo_info'].get('external', False)
            data['dpo_company'] = company_data['dpo_info'].get('company', '')
        else:
            data['dpo_email'] = f"dpo@{normalize_for_email(data['company_name'])}.es"
        
        # Transferencias internacionales
        data['international_transfers'] = company_data.get('international_transfers', False)
        if data['international_transfers']:
            data['transfer_countries'] = company_data.get('transfer_countries', [])
            data['transfer_safeguards'] = company_data.get('transfer_safeguards', '')
        
        # Datos tratados con categorización RGPD
        if company_data.get('data_categories'):
            data_types = []
            for category in company_data['data_categories']:
                if isinstance(category, dict) and 'value' in category:
                    data_types.append(category['value'])
                elif isinstance(category, str):
                    # Convertir el valor enumerado a texto descriptivo
                    # Nota: Aquí asumimos que hay una función de conversión o una estructura de datos
                    # que mapea los valores de enum a textos descriptivos
                    data_types.append(category)
        else:
            data_types = ['datos identificativos básicos (nombre, apellidos, DNI/NIE/Pasaporte)', 
                          'datos de contacto (email, teléfono, dirección postal)']
        
        data['data_types'] = data_types
        
        # Categorizar si maneja datos especiales según RGPD
        data['has_special_categories'] = any('categoría especial' in dt for dt in data_types)
        
        # Finalidades del tratamiento con base legal RGPD
        if company_data.get('purposes'):
            purposes = []
            for p in company_data['purposes']:
                if isinstance(p, dict):
                    purpose = {
                        'purpose': p.get('description', ''),
                        'legal_basis': p.get('legal_basis', '')
                    }
                    
                    # Buscar el valor textual de la base legal
                    if isinstance(purpose['legal_basis'], str):
                        # Aquí se debería convertir el valor de enum a texto descriptivo
                        # similar al caso de las categorías de datos
                        pass
                    
                    # Añadir información sobre destinatarios
                    recipients = p.get('recipients', [])
                    if recipients:
                        recipients_text = []
                        for r in recipients:
                            if r == 'administraciones':
                                recipients_text.append('Administraciones Públicas')
                            elif r == 'entidades_financieras':
                                recipients_text.append('Entidades Financieras')
                            elif r == 'proveedores':
                                recipients_text.append('Proveedores de Servicios')
                            elif r == 'empresas_grupo':
                                recipients_text.append('Empresas del Grupo')
                            else:
                                recipients_text.append(r)
                        purpose['recipients'] = recipients_text
                    
                    # Añadir período de conservación
                    purpose['retention_period'] = p.get('retention_period', '')
                    
                    purposes.append(purpose)
        else:
            purposes = [
                {
                    'purpose': 'gestión de clientes y prestación del servicio contratado',
                    'legal_basis': 'ejecución de un contrato (Art. 6.1.b RGPD)'
                },
                {
                    'purpose': 'cumplimiento de obligaciones legales',
                    'legal_basis': 'cumplimiento de obligación legal (Art. 6.1.c RGPD)'
                }
            ]
        
        data['purposes'] = purposes
        
        # Medidas de seguridad
        if company_data.get('security_measures'):
            security_measures = {
                'technical': [],
                'organizational': []
            }
            
            for measure in company_data['security_measures']:
                if isinstance(measure, dict):
                    category = measure.get('category', 'técnica')
                    name = measure.get('name', '')
                    description = measure.get('description', '')
                    
                    if not name:
                        continue
                        
                    measure_text = name
                    if description:
                        measure_text += f": {description}"
                    
                    if category == 'técnica':
                        security_measures['technical'].append(measure_text)
                    else:
                        security_measures['organizational'].append(measure_text)
        
            data['security_measures'] = security_measures
        
        return data
