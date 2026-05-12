"""
Este archivo contiene los recursos legales que serán utilizados por el sistema híbrido.
Estos recursos se cargarán automáticamente la primera vez que ejecutes la aplicación.
"""

import os
import json

# Directorio base del proyecto
base_dir = os.path.abspath(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
resources_dir = os.path.join(base_dir, 'legal_resources')
os.makedirs(resources_dir, exist_ok=True)

# Definición de los recursos legales
legal_resources = {
    # Referencias al RGPD para diferentes secciones
    "gdpr_references": {
        "privacy_policy": {
            "responsable": [
                "Conforme al artículo 4.7 del RGPD, el 'responsable del tratamiento' es la persona física o jurídica, autoridad pública, servicio u otro organismo que, solo o junto con otros, determine los fines y medios del tratamiento."
            ],
            "legitimacion": [
                "Según el artículo 6.1 del RGPD, el tratamiento solo será lícito si se cumple al menos una de las siguientes condiciones: a) consentimiento, b) ejecución de un contrato, c) obligación legal, d) intereses vitales, e) interés público, o f) interés legítimo.",
                "La base jurídica para el tratamiento de datos especiales, conforme al artículo 9.2 del RGPD, requiere condiciones adicionales como el consentimiento explícito o el cumplimiento de obligaciones en el ámbito laboral, entre otras."
            ],
            "derechos": [
                "Los derechos ARCO-POL (acceso, rectificación, cancelación, oposición, portabilidad, olvido y limitación) están recogidos en los artículos 15 a 22 del RGPD, garantizando el control efectivo sobre los datos personales."
            ],
            "conservacion": [
                "El artículo 5.1.e) del RGPD establece que los datos personales deben ser mantenidos de forma que se permita la identificación de los interesados durante no más tiempo del necesario para los fines del tratamiento."
            ],
            "seguridad": [
                "Conforme al artículo 32 del RGPD, el responsable y el encargado del tratamiento deben aplicar medidas técnicas y organizativas apropiadas para garantizar un nivel de seguridad adecuado al riesgo."
            ],
            "transferencias": [
                "Las transferencias internacionales de datos se rigen por lo dispuesto en los artículos 44 a 50 del RGPD, que establecen las garantías adecuadas y los mecanismos de certificación necesarios."
            ]
        },
        "processing_register": {
            "general": [
                "El Registro de Actividades de Tratamiento es obligatorio para organizaciones con más de 250 empleados, o para aquellas que realicen tratamientos que puedan entrañar riesgos para los derechos y libertades de los interesados, no sean ocasionales, o incluyan categorías especiales de datos, según establece el artículo 30 del RGPD."
            ],
            "content": [
                "Según el artículo 30.1 del RGPD, el registro de actividades debe contener: identidad del responsable, fines del tratamiento, categorías de interesados y datos, destinatarios, transferencias internacionales, plazos de supresión y medidas de seguridad."
            ]
        }
    },
    
    # Variantes de introducciones para diferentes documentos
    "variant_intros": {
        "privacy_policy": {
            "basic": [
                "En este documento le explicamos cómo {company} recoge y utiliza sus datos personales. Nuestra política de privacidad es clara y transparente para que usted sepa en todo momento qué hacemos con su información.",
                "Esta política de privacidad explica de manera sencilla cómo {company} trata sus datos personales, con qué finalidades lo hacemos y cuáles son sus derechos."
            ],
            "standard": [
                "En cumplimiento de la normativa vigente en materia de protección de datos personales, {company} le informa sobre cómo recogemos, tratamos y protegemos los datos de carácter personal que nos facilita. Le rogamos lea atentamente esta política de privacidad para entender nuestras prácticas con respecto a sus datos personales.",
                "La presente Política de Privacidad tiene por objeto informarle sobre el tratamiento que realizamos de sus datos personales y los derechos que le asisten en virtud del Reglamento General de Protección de Datos (RGPD) y la Ley Orgánica de Protección de Datos y Garantía de los Derechos Digitales (LOPDGDD)."
            ],
            "advanced": [
                "El presente documento constituye la Política de Privacidad y Protección de Datos Personales (en adelante, la 'Política de Privacidad') de {company}, entidad del sector {sector}, que regula la recogida y tratamiento de los datos de carácter personal que usted nos facilita en el marco de su relación con nuestra entidad, de conformidad con lo dispuesto en el Reglamento (UE) 2016/679 del Parlamento Europeo y del Consejo, de 27 de abril de 2016, relativo a la protección de las personas físicas en lo que respecta al tratamiento de datos personales y a la libre circulación de estos datos (RGPD) y en la Ley Orgánica 3/2018, de 5 de diciembre, de Protección de Datos Personales y garantía de los derechos digitales (LOPDGDD).",
                "{company}, como entidad especializada en {activity}, es consciente de la importancia de la privacidad y la protección de datos personales, por lo que ha implementado un sistema de gestión de protección de datos que garantiza el cumplimiento de la legislación vigente en esta materia y asegura el respeto de los derechos fundamentales de los interesados. La presente Política de Privacidad se ha elaborado con arreglo al principio de transparencia y para garantizar la licitud, lealtad y limitación de la finalidad del tratamiento de datos personales."
            ]
        },
        "consent_clause": {
            "basic": [
                "Le pedimos permiso para utilizar sus datos. Por favor, lea esta información y marque la casilla si está de acuerdo.",
                "Necesitamos su consentimiento para tratar sus datos. Lea esta información antes de aceptar."
            ],
            "standard": [
                "De conformidad con lo establecido en la normativa vigente de protección de datos, le solicitamos su consentimiento expreso para el tratamiento de sus datos personales con las finalidades que se detallan a continuación.",
                "Para poder ofrecerle nuestros servicios, necesitamos contar con su consentimiento para el tratamiento de sus datos personales. A continuación, le informamos sobre las condiciones de dicho tratamiento."
            ],
            "advanced": [
                "En virtud de lo dispuesto en el artículo 6.1.a) del Reglamento (UE) 2016/679 del Parlamento Europeo y del Consejo, de 27 de abril de 2016, relativo a la protección de las personas físicas en lo que respecta al tratamiento de datos personales (RGPD), le solicitamos su consentimiento expreso, libre, específico, informado e inequívoco para el tratamiento de sus datos personales con las finalidades que se especifican a continuación.",
                "De acuerdo con el principio de licitud establecido en el artículo 5.1.a) del Reglamento General de Protección de Datos (RGPD), y siendo el consentimiento una de las bases jurídicas contempladas en el artículo 6.1.a) del citado Reglamento, le solicitamos su manifestación afirmativa por la cual usted acepta, mediante una clara acción afirmativa, el tratamiento de sus datos personales para las finalidades específicas descritas en el presente documento."
            ]
        },
        "processing_register": {
            "basic": [
                "Este documento recoge todas las actividades en las que {company} utiliza datos personales.",
                "Registro de las actividades donde {company} trata datos personales, según exige la ley."
            ],
            "standard": [
                "El presente registro de actividades de tratamiento se ha elaborado conforme a lo dispuesto en el artículo 30 del Reglamento General de Protección de Datos y recoge de manera sistemática todas las actividades de tratamiento de datos realizadas por {company} en su calidad de Responsable del Tratamiento.",
                "{company} ha elaborado el presente Registro de Actividades de Tratamiento en cumplimiento del artículo 30 del RGPD, donde se documentan todos los tratamientos de datos personales realizados bajo su responsabilidad."
            ],
            "advanced": [
                "El presente Registro de Actividades de Tratamiento ha sido elaborado por {company} en cumplimiento de la obligación establecida en el artículo 30 del Reglamento (UE) 2016/679 del Parlamento Europeo y del Consejo, de 27 de abril de 2016, relativo a la protección de las personas físicas en lo que respecta al tratamiento de datos personales y a la libre circulación de estos datos (RGPD), y constituye un instrumento fundamental en la aplicación del principio de responsabilidad proactiva y en la demostración del cumplimiento de la normativa de protección de datos.",
                "De conformidad con lo dispuesto en el artículo 30 del Reglamento General de Protección de Datos (RGPD) y en el artículo 31 de la Ley Orgánica 3/2018, de 5 de diciembre, de Protección de Datos Personales y garantía de los derechos digitales (LOPDGDD), {company}, en su calidad de Responsable del Tratamiento, ha procedido a elaborar el presente Registro de Actividades de Tratamiento en el que se documenta, de manera exhaustiva y actualizada, toda la información relativa a las operaciones de tratamiento de datos personales efectuadas bajo su responsabilidad."
            ]
        }
    },
    
    # Frases legales específicas para diferentes tipos de documentos
    "legal_phrases": {
        "privacy_policy": {
            "closing": [
                "La presente política de privacidad puede ser actualizada en cualquier momento, siendo la versión publicada en este sitio web la que se encuentra en vigor.",
                "Nos reservamos el derecho de modificar esta política de privacidad en cualquier momento. Cualquier cambio será debidamente publicado en esta página web y, cuando sea necesario, le será comunicado por correo electrónico.",
                "La presente Política de Privacidad ha sido actualizada por última vez en la fecha indicada al final de este documento. {company} se reserva el derecho de modificar su Política de Privacidad en el supuesto de que exista un cambio en la legislación vigente, doctrinal, jurisprudencial o por criterios propios empresariales. Si se introdujera algún cambio en esta Política, el nuevo texto será publicado en este mismo sitio web, por lo que se recomienda a los interesados que la revisen periódicamente."
            ]
        },
        "consent": {
            "intro": {
                "basic": [
                    "Necesitamos su permiso para tratar sus datos personales. Por favor, lea esta información antes de aceptar."
                ],
                "standard": [
                    "De acuerdo con la normativa de protección de datos, le solicitamos su consentimiento expreso para tratar sus datos personales."
                ],
                "advanced": [
                    "En virtud de lo dispuesto en el artículo 6.1.a) del Reglamento General de Protección de Datos (RGPD), le solicitamos su consentimiento explícito para el tratamiento de sus datos personales."
                ]
            },
            "footer": {
                "basic": [
                    "Puede retirar su consentimiento en cualquier momento."
                ],
                "standard": [
                    "Recuerde que puede retirar su consentimiento en cualquier momento, sin que ello afecte a la licitud del tratamiento basado en el consentimiento previo a su retirada."
                ],
                "advanced": [
                    "De conformidad con lo establecido en el artículo 7.3 del RGPD, le informamos que tiene derecho a retirar el presente consentimiento en cualquier momento, sin que ello afecte a la licitud del tratamiento basada en el consentimiento previo a su retirada. Para ello, puede dirigirse a {company} a través de los medios de contacto indicados anteriormente."
                ]
            }
        }
    },
    
    # Secciones legales para diferentes tipos de documentos
    "legal_sections": {
        "privacy_policy": {
            # Secciones ya definidas anteriormente en el código...
            "seguridad": {
                "standard": [
                    "{company} ha implantado las medidas técnicas y organizativas necesarias para garantizar la seguridad de los datos personales que tratamos y para evitar su pérdida, alteración, tratamiento o acceso no autorizado, habida cuenta del estado de la tecnología, la naturaleza de los datos almacenados y los riesgos a que están expuestos.\n\nEntre estas medidas se incluyen:\n\n- Cifrado de comunicaciones y de datos sensibles\n- Control de accesos a los sistemas y datos\n- Copias de seguridad periódicas\n- Actualización de sistemas y software\n- Formación del personal en materia de protección de datos\n- Evaluación periódica de riesgos y de la eficacia de las medidas de seguridad\n\nNo obstante, debe ser consciente de que las medidas de seguridad en Internet no son inexpugnables y pueden existir filtraciones por actos fraudulentos de terceros."
                ],
                "advanced": [
                    "{company} ha implementado un Sistema de Gestión de Seguridad de la Información (SGSI) basado en el principio de seguridad integral y en los estándares internacionales ISO/IEC 27001, que garantiza la confidencialidad, integridad y disponibilidad de los datos personales tratados, mediante la aplicación de medidas técnicas y organizativas adecuadas al riesgo.\n\nDe conformidad con lo establecido en los artículos 5.1.f) y 32 del RGPD, {company} aplica un enfoque basado en riesgos que incluye, entre otras, las siguientes medidas:\n\n**1. Medidas técnicas:**\n- Cifrado de datos en tránsito y en reposo mediante algoritmos robustos\n- Implementación de sistemas de control de acceso basados en privilegios mínimos y necesidad de conocer\n- Autenticación multifactor para accesos a sistemas que contienen datos personales\n- Segmentación de redes y sistemas para aislar los entornos que tratan datos personales\n- Sistemas de detección y prevención de intrusiones (IDS/IPS)\n- Soluciones de protección contra malware y amenazas avanzadas\n- Gestión de vulnerabilidades y aplicación periódica de parches de seguridad\n- Registro y monitorización de actividades (logging)\n- Procedimientos de respaldo y recuperación de datos\n- Pruebas periódicas de penetración y evaluaciones de seguridad\n\n**2. Medidas organizativas:**\n- Política de seguridad de la información y protección de datos\n- Asignación de responsabilidades en materia de seguridad\n- Procedimientos documentados para la gestión de incidentes de seguridad\n- Cláusulas contractuales con encargados del tratamiento\n- Formación y concienciación continua del personal\n- Gestión de soportes y documentación física\n- Procedimientos de escritorio y pantalla limpia\n- Auditorías periódicas internas y externas\n\nAdicionalmente, {company} ha establecido un procedimiento de notificación de brechas de seguridad a la Autoridad de Control y, cuando sea necesario, a los interesados, conforme a lo establecido en los artículos 33 y 34 del RGPD.\n\n{company} revisa y actualiza periódicamente estas medidas de seguridad en función de los resultados de las evaluaciones de riesgos realizadas, los avances tecnológicos y los cambios organizativos que pudieran producirse."
                ],
                "basic": [
                    "Para proteger sus datos personales, {company} ha establecido medidas de seguridad como:\n\n- Contraseñas seguras\n- Acceso limitado a sus datos\n- Sistemas actualizados\n- Copias de seguridad\n- Formación a nuestro personal\n\nHacemos todo lo posible para mantener sus datos seguros, pero ningún sistema de seguridad es completamente perfecto."
                ]
            },
            "cookies": {
                "standard": [
                    "Nuestro sitio web utiliza cookies y tecnologías similares para mejorar la experiencia del usuario, analizar el tráfico y personalizar el contenido.\n\n**¿Qué son las cookies?**\n\nLas cookies son pequeños archivos de texto que se almacenan en su dispositivo cuando visita un sitio web. Estas cookies pueden ser propias (gestionadas por {company}) o de terceros (gestionadas por otras empresas).\n\n**Tipos de cookies que utilizamos:**\n\n- **Cookies técnicas**: Son necesarias para el funcionamiento correcto del sitio web.\n- **Cookies analíticas**: Nos permiten analizar el uso que hace del sitio web para mejorar nuestros servicios.\n- **Cookies de preferencias**: Recuerdan sus preferencias y configuraciones.\n- **Cookies de publicidad**: Utilizadas para mostrarle anuncios relevantes basados en sus intereses.\n\n**¿Cómo gestionar las cookies?**\n\nPuede configurar su navegador para que rechace todas o algunas cookies, o para que le avise cuando un sitio web intenta colocar una cookie. Sin embargo, si bloquea o elimina cookies, es posible que algunas partes de nuestro sitio web no funcionen correctamente.\n\nPara más información sobre las cookies que utilizamos y cómo gestionarlas, consulte nuestra [Política de Cookies](#)."
                ],
                "advanced": [
                    "De conformidad con lo establecido en el artículo 22.2 de la Ley 34/2002, de 11 de julio, de Servicios de la Sociedad de la Información y Comercio Electrónico (LSSI), y en las directrices establecidas por el Grupo de Trabajo del Artículo 29 (actual Comité Europeo de Protección de Datos) y la Agencia Española de Protección de Datos, {company} le informa sobre la utilización de dispositivos de almacenamiento y recuperación de datos (cookies y tecnologías similares) en su sitio web.\n\n**1. Definición y función de las cookies**\n\nUna cookie es un fichero que se descarga en el dispositivo del usuario al acceder a determinadas páginas web o aplicaciones. Las cookies permiten a un sitio web, entre otras cosas, almacenar y recuperar información sobre los hábitos de navegación de un usuario o de su equipo y, dependiendo de la información que contengan y de la forma en que utilice su equipo, pueden utilizarse para reconocer al usuario.\n\n**2. Tipos de cookies utilizadas en este sitio web**\n\nEn función de su permanencia en el sistema:\n\n- **Cookies de sesión**: Son temporales y desaparecen cuando el usuario cierra el navegador.\n- **Cookies persistentes**: Permanecen en el dispositivo durante un tiempo determinado.\n\nEn función de su finalidad:\n\n- **Cookies técnicas**: Permiten la navegación y utilización de las diferentes opciones o servicios que ofrece el sitio web.\n- **Cookies de personalización**: Permiten acceder al servicio con características predefinidas en función de criterios del usuario.\n- **Cookies analíticas**: Permiten el seguimiento y análisis del comportamiento de los usuarios.\n- **Cookies publicitarias**: Permiten la gestión de los espacios publicitarios en el sitio web.\n- **Cookies de publicidad comportamental**: Almacenan información del comportamiento de los usuarios para mostrar publicidad personalizada.\n\nEn función de su origen:\n\n- **Cookies propias**: Enviadas al dispositivo del usuario desde un equipo o dominio gestionado por {company}.\n- **Cookies de terceros**: Enviadas al dispositivo del usuario desde un equipo o dominio no gestionado por {company}, sino por otra entidad colaboradora.\n\n**3. Cookies utilizadas y finalidades**\n\n| Nombre | Tipo | Propósito | Duración | Origen |\n|--------|------|-----------|----------|--------|\n| [Detalle de cookies específicas del sitio] |\n\n**4. Base jurídica del tratamiento**\n\nLa instalación de cookies técnicas, estrictamente necesarias para la prestación de un servicio expresamente solicitado por el usuario, no requiere su consentimiento. Para el resto de cookies, la base jurídica del tratamiento es su consentimiento, manifestado mediante la acción afirmativa de aceptar su uso a través del banner de cookies o la configuración de su navegador.\n\n**5. Ejercicio de derechos y reclamaciones**\n\nPuede modificar la configuración de cookies en cualquier momento a través de nuestra herramienta de gestión de consentimiento accesible desde cualquier página del sitio web. Asimismo, puede configurar su navegador para rechazar todas o algunas cookies, o para recibir un aviso cuando se envíe una cookie.\n\nLe informamos que el rechazo de determinadas cookies puede afectar al correcto funcionamiento del sitio web o a la prestación de determinados servicios.\n\n**6. Transferencias internacionales**\n\nAlgunas de las cookies de terceros utilizadas pueden implicar transferencias internacionales de datos. En estos casos, {company} se asegura de que dichas transferencias cuentan con las garantías adecuadas de conformidad con lo establecido en los artículos 44 a 50 del RGPD.\n\n**7. Actualización de la Política de Cookies**\n\n{company} se reserva el derecho de modificar esta política de cookies en función de requisitos legislativos o para adaptarla a nuevas directrices o recomendaciones. Se recomienda a los usuarios que visiten periódicamente esta página para estar informados de los cambios efectuados.\n\nPara obtener información más detallada sobre el uso de cookies y sus finalidades específicas, puede consultar nuestra [Política de Cookies completa](#)."
                ],
                "basic": [
                    "Nuestro sitio web usa cookies (pequeños archivos guardados en su dispositivo) para funcionar correctamente y mejorar su experiencia.\n\nTipos principales:\n\n- Cookies necesarias: para que la web funcione\n- Cookies analíticas: para entender cómo usa nuestra web\n- Cookies de publicidad: para mostrarle anuncios relevantes\n\nPuede configurar su navegador para rechazar todas o algunas cookies si lo desea."
                ]
            },
            "modificaciones": {
                "standard": [
                    "Esta Política de Privacidad puede ser actualizada en cualquier momento para adaptarla a novedades legislativas o cambios en nuestras actividades. Si se producen cambios significativos, se lo notificaremos a través de nuestra página web o, si procede, mediante correo electrónico.\n\nLe recomendamos que revise periódicamente esta política para estar informado de cómo protegemos su información. La continuación en el uso de nuestros servicios después de la publicación de cambios en esta política implicará la aceptación de los mismos."
                ],
                "advanced": [
                    "{company}, en su compromiso con el cumplimiento normativo y la mejora continua, se reserva el derecho de actualizar y modificar la presente Política de Privacidad cuando concurra alguna de las siguientes circunstancias:\n\n- Cambios en la legislación aplicable en materia de protección de datos\n- Modificaciones jurisprudenciales o doctrinales relevantes\n- Directrices, recomendaciones o circulares de las autoridades de control\n- Modificaciones en los productos o servicios ofrecidos por {company}\n- Cambios en los procedimientos internos de tratamiento de datos personales\n- Resultados de auditorías periódicas de protección de datos\n- Adaptaciones necesarias tras evaluaciones de impacto relativas a la protección de datos\n\nEn caso de modificaciones sustanciales que afecten significativamente al tratamiento de datos personales, {company} adoptará las medidas necesarias para informar a los interesados con suficiente antelación, a través de alguno de los siguientes medios:\n\n- Notificación visible en el sitio web o aplicaciones\n- Comunicación directa mediante correo electrónico, cuando sea posible\n- Avisos en los establecimientos físicos, cuando proceda\n\nLa versión actualizada de la Política de Privacidad será siempre accesible en este sitio web, indicándose claramente la fecha de la última actualización en el pie del documento.\n\nLe recomendamos encarecidamente que consulte esta Política de Privacidad periódicamente. El uso continuado de nuestros servicios tras la publicación de cambios en esta política implicará que usted ha sido informado de dichos cambios, sin perjuicio de los derechos que le asisten conforme al RGPD.\n\nLas modificaciones de la Política de Privacidad no tendrán efectos retroactivos, salvo que así lo exija la normativa aplicable o resulte más beneficioso para los interesados."
                ],
                "basic": [
                    "Podemos actualizar esta política cuando sea necesario. Si hacemos cambios importantes, se lo notificaremos por email o en nuestra web.\n\nRevise esta política de vez en cuando para estar informado de los cambios."
                ]
            }
        },
        "register": {
            "security": {
                "advanced": [
                    "## Medidas de Seguridad Conforme al Esquema Nacional de Seguridad y RGPD\n\n### 1. Marco Normativo Aplicado\n\n{company} ha implementado un completo Sistema de Gestión de Seguridad de la Información (SGSI) basado en:\n\n- Reglamento General de Protección de Datos (RGPD)\n- Ley Orgánica 3/2018 (LOPDGDD)\n- Esquema Nacional de Seguridad (ENS) - RD 311/2022\n- Estándares ISO/IEC 27001 y 27002\n\n### 2. Análisis de Riesgos y Evaluación de Impacto\n\nSe ha realizado un análisis de riesgos siguiendo la metodología MAGERIT, identificando:\n\n- Activos de información críticos\n- Amenazas potenciales y su probabilidad\n- Impacto potencial de cada riesgo\n- Cálculo del nivel de riesgo resultante\n\nPara tratamientos de alto riesgo, se ha realizado una Evaluación de Impacto (EIPD) conforme al art. 35 del RGPD.\n\n### 3. Medidas Técnicas Implementadas\n\n#### 3.1. Control de Accesos\n- Política de contraseñas robustas (mínimo 12 caracteres, complejidad)\n- Autenticación multifactor (MFA) para accesos privilegiados\n- Revisiones trimestrales de privilegios y cuentas\n- Gestión automatizada de altas y bajas de usuarios\n- Segregación de funciones técnicas\n\n#### 3.2. Seguridad de la Información\n- Cifrado AES-256 para datos en reposo\n- Comunicaciones TLS 1.3 para datos en tránsito\n- Pseudonimización de datos personales en entornos de prueba\n- Clasificación de la información según nivel de sensibilidad\n- DLP (Data Loss Prevention) para prevenir fugas de información\n\n#### 3.3. Seguridad Operativa\n- Bastionado de sistemas según CIS Benchmarks\n- Gestión de parches de seguridad (SLA: Críticos 14 días)\n- Escaneo trimestral de vulnerabilidades\n- Sistema de correlación de eventos (SIEM)\n- Copias de seguridad cifradas con pruebas de recuperación\n\n#### 3.4. Seguridad Perimetral\n- Arquitectura de red segmentada por niveles\n- Firewalls de nueva generación (NGFW)\n- Sistema de prevención de intrusiones (IPS)\n- Protección DDoS\n- Protección contra amenazas avanzadas (ATP)\n\n### 4. Medidas Organizativas\n\n#### 4.1. Gobierno de la Seguridad\n- Comité de Seguridad trimestral\n- Política de Seguridad de la Información\n- Procedimientos documentados para todos los procesos\n- Asignación formal de responsabilidades\n- Revisión anual del SGSI\n\n#### 4.2. Gestión de Personal\n- Formación anual en protección de datos para todo el personal\n- Formación específica para perfiles técnicos\n- Acuerdos de confidencialidad (NDA)\n- Procedimiento de gestión de salidas\n- Concienciación periódica mediante simulaciones de phishing\n\n#### 4.3. Continuidad de Negocio\n- Plan de Continuidad de Negocio documentado\n- Análisis de Impacto en el Negocio (BIA)\n- Pruebas anuales de recuperación ante desastres\n- Planes de respuesta a incidentes\n- Redundancia de sistemas críticos\n\n### 5. Evaluación y Mejora Continua\n\n#### 5.1. Auditorías y Controles\n- Auditoría externa anual de cumplimiento\n- Auditorías internas semestrales\n- Pentesting anual por tercero especializado\n- Revisión trimestral de controles de seguridad\n- Gestión de indicadores de seguridad (KPIs)\n\n#### 5.2. Gestión de Incidentes\n- Procedimiento documentado de gestión de incidentes\n- Equipo de respuesta a incidentes de seguridad\n- Canal de notificación interno 24/7\n- Proceso de lecciones aprendidas\n- Simulaciones anuales de respuesta a incidentes\n\nLas medidas indicadas se revisan y actualizan periódicamente, quedando documentadas las revisiones y cambios en el Sistema de Gestión de Seguridad de la Información."
                ],
                "standard": [
                    "## Medidas de Seguridad\n\nEn cumplimiento del artículo 32 del RGPD, {company} ha implementado las siguientes medidas técnicas y organizativas para garantizar un nivel de seguridad adecuado:\n\n### Medidas Técnicas\n\n- **Control de acceso**: Sistemas de autenticación y autorización que garantizan que solo el personal autorizado accede a los datos personales.\n- **Cifrado**: Utilización de protocolos de cifrado para la transmisión de datos y para el almacenamiento de información sensible.\n- **Copias de seguridad**: Realización periódica de copias de seguridad con verificación de la integridad de los datos.\n- **Protección frente a malware**: Sistemas actualizados de detección y prevención de software malicioso.\n- **Actualización de sistemas**: Procedimientos de actualización periódica de sistemas operativos y aplicaciones.\n- **Registro de actividad**: Registros de acceso y operaciones realizadas sobre datos personales.\n\n### Medidas Organizativas\n\n- **Política de seguridad**: Documento que recoge los principios y normas de seguridad de la empresa.\n- **Formación del personal**: Capacitación periódica en materia de protección de datos y seguridad.\n- **Gestión de incidentes**: Procedimiento de notificación y gestión de brechas de seguridad.\n- **Contratos con encargados**: Acuerdos con proveedores que incluyen garantías de seguridad y confidencialidad.\n- **Evaluación de riesgos**: Análisis periódico de los riesgos asociados al tratamiento de datos.\n\n### Revisión y actualización\n\nLas medidas de seguridad son revisadas y actualizadas periódicamente para adaptarse a los nuevos riesgos y a los avances tecnológicos, garantizando así la protección continua de los datos personales tratados."
                ]
            }
        }
    },
    
    # Cláusulas legales para diferentes tipos de documentos
    "legal_clauses": {
        "privacy_policy": {
            "responsable": [
                "En caso de que se produzca una fusión, adquisición o reestructuración corporativa, sus datos podrían ser transferidos como parte de esa transacción. Le notificaremos si su información pasa a estar sujeta a una política de privacidad diferente."
            ],
            "datos": [
                "Le informamos que la negativa a suministrar los datos solicitados, cuando estos sean necesarios para la prestación del servicio, impedirá que {company} pueda prestarle el servicio solicitado. Asimismo, el suministro de información falsa o inexacta podría ocasionar perjuicios para el interesado o terceros."
            ],
            "derechos": [
                "El ejercicio de estos derechos es personal, por lo que únicamente el propio interesado, acreditando su identidad, podrá ejercerlos. No obstante, también podrán ser ejercidos por una persona autorizada como representante legal del interesado, acreditándose debidamente dicha representación."
            ],
            "seguridad": [
                "En caso de producirse una brecha de seguridad que pueda suponer un riesgo para sus derechos y libertades, {company} notificará tal circunstancia a la autoridad de control competente y, si fuera necesario, le informará de ello como interesado, todo ello de conformidad con los artículos 33 y 34 del RGPD."
            ],
            "transferencias": [
                "Para el caso de transferencias internacionales basadas en el consentimiento explícito del interesado, se informa expresamente que, al prestar dicho consentimiento, el interesado asume el riesgo potencialmente existente para la protección de sus datos derivado de la ausencia de una decisión de adecuación respecto del tercer país y de garantías adecuadas."
            ],
            "conservacion": [
                "Durante el período de bloqueo, sus datos permanecerán a disposición exclusiva de jueces y tribunales, el Ministerio Fiscal o las Administraciones competentes, para la exigencia de posibles responsabilidades derivadas del tratamiento. Transcurrido dicho período, se procederá a la destrucción o anonimización irreversible de los datos."
            ]
        },
        "consent": {
            "basic": [
                "□ **Acepto** que {company} trate mis datos personales para {purpose}.\n\nEntiendo que puedo retirar este permiso cuando quiera escribiendo a {email}.\n\nMás información en la [Política de Privacidad](#)."
            ],
            "standard": [
                "**CLÁUSULA DE CONSENTIMIENTO PARA {purpose_title}**\n\nDe conformidad con lo establecido en el Reglamento General de Protección de Datos, le informamos que los datos que nos facilita serán tratados por {company} como Responsable del Tratamiento, con la finalidad de {purpose}.\n\nLa base legal para el tratamiento de sus datos es su consentimiento expreso. Sus datos se conservarán mientras mantenga la relación con nosotros o retire su consentimiento.\n\nLe informamos que sus datos no serán cedidos a terceros salvo obligación legal.\n\nPuede ejercer sus derechos de acceso, rectificación, supresión, oposición, limitación y portabilidad contactando con {email}.\n\n{introduction}\n\n□ **CONSIENTO** el tratamiento de mis datos personales para la finalidad de {purpose}.\n\n{footer}\n\nPara más información consulte nuestra [Política de Privacidad](#)."
            ],
            "advanced": [
                "**CLÁUSULA DE CONSENTIMIENTO INFORMADO**\n**{purpose_title}**\n\n**Responsable del Tratamiento**: {company}, con domicilio en Calle Principal 123, 28001 Madrid, y dirección de correo electrónico {email}.\n\n**Finalidad del Tratamiento**: Los datos personales que nos facilita ({data_types}) serán tratados con la finalidad específica de {purpose}. No se elaborarán perfiles ni se tomarán decisiones automatizadas en base a la información facilitada.\n\n**Base Jurídica**: El tratamiento se basa en el consentimiento explícito que usted nos otorga mediante la marcación de la casilla correspondiente, de conformidad con el artículo 6.1.a) del Reglamento General de Protección de Datos.\n\n**Plazo de Conservación**: Sus datos serán conservados durante el tiempo necesario para cumplir con la finalidad para la que fueron recabados y {conservation_period}, o hasta que usted solicite su supresión o retire su consentimiento.\n\n**Destinatarios**: Sus datos personales no serán comunicados a terceros, salvo obligación legal o cuando sea estrictamente necesario para la prestación del servicio solicitado, en cuyo caso se realizará con las garantías adecuadas.\n\n**Transferencias Internacionales**: No está prevista la realización de transferencias internacionales de sus datos personales.\n\n**Derechos**: Puede ejercer sus derechos de acceso, rectificación, supresión, oposición, limitación del tratamiento, portabilidad de los datos y a no ser objeto de decisiones individuales automatizadas, mediante escrito dirigido a {email}, adjuntando copia de su documento de identidad.\n\n**Reclamaciones**: Puede presentar una reclamación ante la Agencia Española de Protección de Datos (www.aepd.es) si considera que el tratamiento no se ajusta a la normativa vigente.\n\n{introduction}\n\n□ **OTORGO MI CONSENTIMIENTO EXPRESO E INEQUÍVOCO** para el tratamiento de mis datos personales con la finalidad específica de {purpose}, en los términos anteriormente descritos.\n\n{footer}\n\nNombre y apellidos: ________________________\nFecha: __/__/{current_year}\nFirma: ________________________\n\nPuede consultar información adicional y detallada sobre Protección de Datos en nuestra [Política de Privacidad](#)."
            ]
        }
    }
}

# Guardar los recursos
for resource_name, content in legal_resources.items():
    file_path = os.path.join(resources_dir, f'{resource_name}.json')
    if not os.path.exists(file_path):
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(content, f, ensure_ascii=False, indent=2)
            print(f"Recurso {resource_name}.json creado correctamente.")
