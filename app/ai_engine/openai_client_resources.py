def get_legal_sections():
    """Devuelve las secciones legales base para diferentes documentos"""
    return {
        "privacy_policy": {
            "responsable": {
                "standard": [
                    "{company}, con CIF B12345678, dirección en Calle Principal 123, 28001 Madrid, correo electrónico {email} y teléfono 912345678, es el Responsable del Tratamiento de sus datos personales.\n\n{dpo_text}"
                ],
                "basic": [
                    "{company} es responsable de tus datos personales.\n\nPuedes contactarnos en:\n- Dirección: Calle Principal 123, 28001 Madrid\n- Email: {email}\n- Teléfono: 912345678\n\n{dpo_text}"
                ],
                "advanced": [
                    "En cumplimiento del Reglamento (UE) 2016/679 del Parlamento Europeo y del Consejo, de 27 de abril de 2016, relativo a la protección de las personas físicas en lo que respecta al tratamiento de datos personales y a la libre circulación de estos datos (en adelante, 'RGPD'), así como la Ley Orgánica 3/2018, de 5 de diciembre, de Protección de Datos Personales y garantía de los derechos digitales (en adelante, 'LOPDGDD'), le informamos de que {company}, con CIF B12345678 y domicilio social en Calle Principal 123, 28001 Madrid (en adelante, 'el Responsable'), es el Responsable del Tratamiento de sus datos de carácter personal. Puede contactar con nosotros a través del correo electrónico {email} o en el teléfono 912345678.\n\n{dpo_text}"
                ]
            },
            "finalidades": {
                "standard": [
                    "En {company} tratamos sus datos personales para las siguientes finalidades:\n\n{purposes_list}\n\nEn ningún caso se tomarán decisiones automatizadas en base a su perfil."
                ],
                "basic": [
                    "En {company} utilizamos tus datos para:\n\n{purposes_list}\n\nNo utilizamos tus datos para tomar decisiones automáticas que te afecten."
                ],
                "advanced": [
                    "En {company}, tratamos los datos personales que nos facilita para las finalidades que se indican a continuación, con base en las correspondientes condiciones de licitud establecidas en el artículo 6 del RGPD:\n\n{purposes_with_legal_basis}\n\nLe informamos expresamente de que no elaboramos perfiles comerciales en base a la información facilitada, ni se tomarán decisiones automatizadas que puedan afectarle, salvo que resulte necesario para la ejecución del contrato, sea una obligación legal, o nos haya otorgado su consentimiento explícito."
                ]
            },
            "legitimacion": {
                "standard": [
                    "Las bases legales para el tratamiento de sus datos personales son las siguientes:\n\n- **Ejecución de un contrato**: Cuando el tratamiento sea necesario para la gestión y mantenimiento de los servicios contratados.\n\n- **Consentimiento del interesado**: Cuando nos haya dado su consentimiento expreso para el tratamiento de sus datos personales para una o varias finalidades específicas.\n\n- **Interés legítimo**: En determinadas circunstancias, como para la prevención del fraude o para garantizar la seguridad de nuestros servicios.\n\n- **Cumplimiento de obligaciones legales**: Cuando sea necesario para cumplir con las leyes aplicables."
                ],
                "basic": [
                    "Tratamos tus datos por estas razones legales:\n\n- Para cumplir con el contrato de nuestros servicios\n- Cuando nos das tu permiso explícito\n- Por nuestro interés legítimo como empresa\n- Para cumplir con nuestras obligaciones legales"
                ],
                "advanced": [
                    "En cumplimiento del artículo 6 del RGPD, el tratamiento de sus datos personales se fundamenta en las siguientes bases jurídicas:\n\n1. **Ejecución de un contrato (Art. 6.1.b RGPD)**: El tratamiento es necesario para la ejecución de un contrato en el que el interesado es parte o para la aplicación a petición de este de medidas precontractuales. Esta base jurídica ampara los tratamientos relacionados con la gestión, desarrollo, cumplimiento y control de la relación contractual establecida con usted.\n\n2. **Consentimiento del interesado (Art. 6.1.a RGPD)**: El tratamiento se basa en el consentimiento expreso que nos otorga para el tratamiento de sus datos personales con una o varias finalidades específicas. Le informamos que puede retirar su consentimiento en cualquier momento, si bien ello no afectará a la licitud del tratamiento basado en el consentimiento previo a su retirada.\n\n3. **Interés legítimo perseguido por el responsable o por un tercero (Art. 6.1.f RGPD)**: En determinadas circunstancias, el tratamiento es necesario para la satisfacción de intereses legítimos perseguidos por el responsable del tratamiento o por un tercero, siempre que sobre dichos intereses no prevalezcan los intereses o los derechos y libertades fundamentales del interesado.\n\n4. **Cumplimiento de una obligación legal (Art. 6.1.c RGPD)**: El tratamiento es necesario para el cumplimiento de una obligación legal aplicable al responsable del tratamiento, como pueden ser obligaciones fiscales, mercantiles o de normativa sectorial aplicable a nuestra actividad.\n\nEn el caso de categorías especiales de datos personales, el tratamiento se fundamentará, además, en alguna de las condiciones establecidas en el artículo 9.2 del RGPD."
                ]
            },
            "datos": {
                "standard": [
                    "Para las finalidades indicadas, podemos tratar las siguientes categorías de datos personales:\n\n{data_types_list}\n\n{special_categories_text}"
                ],
                "basic": [
                    "Recogemos estos datos sobre ti:\n\n{data_types_list}\n\n{special_categories_text}"
                ],
                "advanced": [
                    "Para el adecuado desarrollo de las finalidades anteriormente mencionadas, {company} podrá recabar y tratar las siguientes categorías de datos personales:\n\n{data_types_list}\n\nLos datos solicitados tienen carácter obligatorio, salvo que en el campo requerido se indique lo contrario. Negarse a facilitar los datos solicitados como obligatorios podría suponer la imposibilidad de prestarle el servicio solicitado o formalizar la relación contractual.\n\n{special_categories_text}\n\nAsimismo, le informamos que no elaboramos perfiles comerciales con la información que nos proporciona, y que no se tomarán decisiones automatizadas con los datos facilitados, salvo que resulte necesario para la ejecución del contrato."
                ]
            },
            "conservacion": {
                "standard": [
                    "Sus datos personales se conservarán mientras se mantenga la relación con {company}, mientras no solicite su supresión o durante los años necesarios para cumplir con las obligaciones legales.\n\nEn concreto, conservaremos sus datos personales:\n\n- Mientras dure la relación contractual.\n- Una vez finalizada la relación contractual, durante los plazos de prescripción legal (generalmente 5 años para documentación mercantil y 4 años para documentación fiscal).\n- Mientras pueda derivarse algún tipo de responsabilidad legal para nuestra empresa."
                ],
                "basic": [
                    "Guardaremos tus datos:\n\n- Mientras seas cliente o usuario nuestro\n- Hasta que nos pidas borrarlos\n- El tiempo que exija la ley (normalmente entre 4 y 5 años después de terminar nuestra relación)\n- Mientras podamos tener alguna responsabilidad legal"
                ],
                "advanced": [
                    "En cumplimiento del principio de limitación del plazo de conservación establecido en el artículo 5.1.e) del RGPD, sus datos personales serán conservados durante el tiempo estrictamente necesario para la finalidad del tratamiento, así como para determinar las posibles responsabilidades que se pudieran derivar de dicha finalidad y del tratamiento de los datos.\n\nEn concreto, aplicaremos los siguientes criterios de conservación de la información:\n\n1. **Datos relacionados con la relación contractual**: Los datos personales proporcionados en el contexto de la relación contractual serán conservados mientras se mantenga dicha relación y, posteriormente, durante los plazos de prescripción de las posibles responsabilidades legales, que con carácter general son de 5 años para la documentación mercantil (artículo 30 del Código de Comercio) y de 4 años para la documentación con trascendencia tributaria (artículo 66 de la Ley General Tributaria).\n\n2. **Datos tratados con base en su consentimiento**: Los datos personales cuyo tratamiento esté basado únicamente en su consentimiento serán conservados mientras no retire dicho consentimiento y, posteriormente, durante los plazos legales que pudieran derivarse de posibles responsabilidades jurídicas.\n\n3. **Datos tratados con base en el interés legítimo**: Se conservarán mientras subsista el interés legítimo y no prevalezcan los derechos y libertades del interesado.\n\n4. **Datos relacionados con obligaciones legales**: Los datos que deban conservarse para el cumplimiento de una obligación legal se mantendrán durante el plazo que establezca la normativa correspondiente.\n\nCuando sus datos ya no sean necesarios para los fines para los que fueron recogidos, se procederá a su supresión o anonimización, de acuerdo con los procedimientos de borrado seguro implementados por {company}."
                ]
            },
            "destinatarios": {
                "standard": [
                    "Los datos personales que nos facilita podrán ser comunicados a los siguientes destinatarios:\n\n- Administraciones Públicas, en los casos previstos por la ley.\n- Empresas del grupo empresarial, si aplica, para fines administrativos internos.\n- Proveedores que necesiten acceder a sus datos para la prestación de servicios que {company} haya contratado y con los cuales tiene suscritos los contratos de confidencialidad y de tratamiento de datos personales necesarios y exigidos por la normativa para proteger su privacidad.\n\nNo se prevén otras cesiones de datos, salvo obligación legal."
                ],
                "basic": [
                    "Podemos compartir tus datos con:\n\n- Las administraciones públicas cuando la ley lo exija\n- Empresas de nuestro grupo (si existe) para gestión interna\n- Proveedores de servicios que necesitan acceder a los datos (siempre con contratos de confidencialidad)\n\nNo compartimos tus datos con nadie más a menos que la ley nos obligue."
                ],
                "advanced": [
                    "En cumplimiento de la normativa vigente, {company} le informa de que sus datos podrán ser comunicados a las siguientes categorías de destinatarios:\n\n1. **Administraciones Públicas**: Para el cumplimiento de obligaciones legales, fiscales o administrativas. En particular, podrían realizarse comunicaciones a la Agencia Estatal de Administración Tributaria, Fuerzas y Cuerpos de Seguridad, Jueces y Tribunales, y otras autoridades u organismos gubernamentales, cuando así lo exija la normativa aplicable.\n\n2. **Empresas del grupo empresarial**: En caso de pertenecer a un grupo empresarial, sus datos podrán ser comunicados a otras entidades del grupo para fines administrativos internos, incluyendo el tratamiento de datos personales de clientes o empleados, siempre en cumplimiento de lo establecido en el artículo 28 del RGPD.\n\n3. **Encargados del tratamiento**: Sus datos podrán ser tratados por prestadores de servicios que actúan como encargados del tratamiento conforme al artículo 28 del RGPD, entre los que se incluyen, a título enunciativo y no limitativo:\n   - Proveedores de servicios tecnológicos y de sistemas de información\n   - Proveedores de servicios de almacenamiento en la nube\n   - Asesorías y consultorías\n   - Servicios de atención al cliente\n   - Entidades financieras para la gestión de cobros y pagos\n\nTodos los encargados del tratamiento anteriormente mencionados se encuentran legalmente obligados mediante contrato a aplicar medidas técnicas y organizativas apropiadas conforme a lo establecido en el artículo 32 del RGPD, garantizando la protección de sus derechos como interesado.\n\n4. **Cesiones basadas en su consentimiento**: Adicionalmente, y únicamente en los casos en que usted haya prestado su consentimiento expreso, sus datos podrán ser comunicados a las entidades indicadas en la correspondiente cláusula de consentimiento.\n\n{company} {transfer_text}"
                ]
            },
            "transferencias": {
                "standard": [
                    "{company} {transfer_text}\n\nEn caso de transferencias internacionales, se aplicarán las garantías adecuadas de conformidad con el RGPD, como la adopción de cláusulas tipo de protección de datos adoptadas por la Comisión Europea."
                ],
                "basic": [
                    "{company} {transfer_text}\n\nSi en algún momento necesitáramos enviar tus datos fuera de la Unión Europea, siempre lo haremos con las garantías legales necesarias para proteger tus datos."
                ],
                "advanced": [
                    "{company} {transfer_text}\n\nEn caso de que se realicen o puedan realizarse transferencias internacionales de datos, es decir, transferencias a un destinatario situado en un país fuera del Espacio Económico Europeo (EEE), las mismas se realizarán únicamente cuando concurra alguna de las siguientes circunstancias:\n\n1. La transferencia se realice a un país, territorio u organización respecto de los cuales exista una decisión de adecuación de la Comisión Europea, conforme al artículo 45 del RGPD. Puede consultar la lista de países con decisión de adecuación en el sitio web de la Comisión Europea.\n\n2. La transferencia esté cubierta por garantías adecuadas conforme al artículo 46 del RGPD, como:\n   - Cláusulas tipo de protección de datos adoptadas por la Comisión Europea\n   - Normas corporativas vinculantes (BCR)\n   - Códigos de conducta o mecanismos de certificación junto con compromisos vinculantes y exigibles\n\n3. La transferencia se ampare en alguna de las excepciones previstas en el artículo 49 del RGPD, como su consentimiento explícito, la necesidad para la ejecución o conclusión de un contrato celebrado en su interés, o la necesidad por razones importantes de interés público.\n\nEn cualquier caso, le informamos de que adoptaremos las garantías adecuadas para la protección de sus datos personales y para el ejercicio de sus derechos en el contexto de estas transferencias internacionales."
                ]
            },
            "derechos": {
                "standard": [
                    "Usted tiene derecho a:\n\n- **Acceso**: Conocer qué datos personales tratamos sobre usted.\n- **Rectificación**: Solicitar la corrección de datos inexactos o incompletos.\n- **Supresión**: Solicitar la eliminación de sus datos cuando ya no sean necesarios para los fines para los que fueron recogidos.\n- **Oposición**: Oponerse al tratamiento de sus datos en determinadas circunstancias.\n- **Limitación del tratamiento**: Solicitar la limitación del tratamiento de sus datos en determinadas circunstancias.\n- **Portabilidad**: Recibir sus datos en un formato estructurado y de uso común, y transmitirlos a otro responsable.\n- **Retirar su consentimiento** en cualquier momento, cuando el tratamiento se base en su consentimiento.\n\nPuede ejercer estos derechos enviando un correo electrónico a {email} o por escrito a nuestra dirección postal, aportando copia de su DNI u otro documento identificativo equivalente.\n\nTambién tiene derecho a presentar una reclamación ante la Agencia Española de Protección de Datos (www.aepd.es)."
                ],
                "basic": [
                    "Tienes derecho a:\n\n- **Acceder** a tus datos\n- **Corregir** los datos inexactos\n- **Borrar** tus datos\n- **Oponerte** a que usemos tus datos\n- **Limitar** cómo usamos tus datos\n- **Portabilidad**: recibir tus datos en formato digital\n- **Retirar** tu consentimiento en cualquier momento\n\nPara ejercer estos derechos, escríbenos a {email} o envía una carta a nuestra dirección. Incluye una copia de tu DNI.\n\nTambién puedes reclamar ante la Agencia Española de Protección de Datos (www.aepd.es)."
                ],
                "advanced": [
                    "De conformidad con lo establecido en los artículos 15 a 22 del RGPD y en los artículos 13 a 18 de la LOPDGDD, le informamos que puede ejercer los siguientes derechos:\n\n1. **Derecho de acceso (artículo 15 RGPD)**: Derecho a obtener confirmación sobre si estamos tratando datos personales que le conciernen y, en tal caso, a acceder a dichos datos y a la información relacionada con su tratamiento.\n\n2. **Derecho de rectificación (artículo 16 RGPD)**: Derecho a obtener la rectificación de los datos personales inexactos que le conciernan o a que se completen aquellos que sean incompletos.\n\n3. **Derecho de supresión (artículo 17 RGPD)**: Derecho a obtener la supresión de los datos personales que le conciernan cuando concurra alguna de las circunstancias previstas, como que los datos ya no sean necesarios para los fines para los que fueron recogidos.\n\n4. **Derecho de oposición (artículo 21 RGPD)**: Derecho a oponerse en cualquier momento al tratamiento de sus datos personales, incluida la elaboración de perfiles, por motivos relacionados con su situación particular, cuando el tratamiento esté basado en el interés legítimo o en el cumplimiento de una misión de interés público, o cuando el tratamiento tenga por objeto la mercadotecnia directa.\n\n5. **Derecho a la limitación del tratamiento (artículo 18 RGPD)**: Derecho a obtener la limitación del tratamiento de sus datos cuando se cumpla alguna de las condiciones establecidas, como la impugnación de la exactitud de los datos o cuando el tratamiento sea ilícito.\n\n6. **Derecho a la portabilidad de los datos (artículo 20 RGPD)**: Derecho a recibir los datos personales que le incumban, que haya facilitado a un responsable del tratamiento, en un formato estructurado, de uso común y lectura mecánica, y a transmitirlos a otro responsable del tratamiento sin que lo impida el responsable al que se los hubiera facilitado, cuando el tratamiento esté basado en el consentimiento o en un contrato, y se efectúe por medios automatizados.\n\n7. **Derecho a no ser objeto de decisiones individuales automatizadas (artículo 22 RGPD)**: Derecho a no ser objeto de una decisión basada únicamente en el tratamiento automatizado, incluida la elaboración de perfiles, que produzca efectos jurídicos en usted o le afecte significativamente de modo similar.\n\n8. **Derecho a retirar el consentimiento**: En los casos en que el tratamiento se base en su consentimiento, tiene derecho a retirarlo en cualquier momento, sin que ello afecte a la licitud del tratamiento basado en el consentimiento previo a su retirada.\n\nPara ejercer estos derechos, puede dirigirse por escrito a {company}, adjuntando copia de su documento de identidad, a la dirección postal Calle Principal 123, 28001 Madrid o mediante correo electrónico a {email}, indicando en el asunto \"Ejercicio de derechos de protección de datos\".\n\nAsimismo, le informamos de su derecho a presentar una reclamación ante la autoridad de control competente (Agencia Española de Protección de Datos, www.aepd.es), si considera que se ha producido algún tipo de vulneración en relación con el tratamiento de sus datos personales."
                ]
            },
            "seguridad": {
                "standard": [
                    "{company} ha implantado las medidas técnicas y organizativas necesarias para garantizar la seguridad de los datos personales que tratamos y para evitar su pérdida, alteración, tratamiento o acceso no autorizado, habida cuenta del estado de la tecnología, la naturaleza de los datos almacenados y los riesgos a que están expuestos.\n\nEntre estas medidas se incluyen:\n\n- Cifrado de comunicaciones y de datos sensibles\n- Control de accesos a los sistemas y datos\n- Copias de seguridad periódicas\n- Actualización de sistemas y software\n- Formación del personal en materia de protección de datos\n- Evaluación periódica de riesgos y de la eficacia de las medidas de seguridad\n\nNo obstante, debe ser consciente de que las medidas de seguridad en Internet no son inexpugnables y pueden existir filtraciones por actos fraudulentos de terceros."
                ],
                "basic": [
                    "Para proteger tus datos personales, {company} ha establecido medidas de seguridad como:\n\n- Contraseñas seguras\n- Acceso limitado a tus datos\n- Sistemas actualizados\n- Copias de seguridad\n- Formación a nuestro personal\n\nHacemos todo lo posible para mantener tus datos seguros, pero ningún sistema de seguridad es completamente perfecto."
                ],
                "advanced": [
                    "{company} ha implementado un Sistema de Gestión de Seguridad de la Información (SGSI) basado en el principio de seguridad integral y en los estándares internacionales ISO/IEC 27001, que garantiza la confidencialidad, integridad y disponibilidad de los datos personales tratados, mediante la aplicación de medidas técnicas y organizativas adecuadas al riesgo.\n\nDe conformidad con lo establecido en los artículos 5.1.f) y 32 del RGPD, {company} aplica un enfoque basado en riesgos que incluye, entre otras, las siguientes medidas:\n\n**1. Medidas técnicas:**\n- Cifrado de datos en tránsito y en reposo mediante algoritmos robustos\n- Implementación de sistemas de control de acceso basados en privilegios mínimos y necesidad de conocer\n- Autenticación multifactor para accesos a sistemas que contienen datos personales\n- Segmentación de redes y sistemas para aislar los entornos que tratan datos personales\n- Sistemas de detección y prevención de intrusiones (IDS/IPS)\n- Soluciones de protección contra malware y amenazas avanzadas\n- Gestión de vulnerabilidades y aplicación periódica de parches de seguridad\n- Registro y monitorización de actividades (logging)\n- Procedimientos de respaldo y recuperación de datos\n- Pruebas periódicas de penetración y evaluaciones de seguridad\n\n**2. Medidas organizativas:**\n- Política de seguridad de la información y protección de datos\n- Asignación de responsabilidades en materia de seguridad\n- Procedimientos documentados para la gestión de incidentes de seguridad\n- Cláusulas contractuales con encargados del tratamiento\n- Formación y concienciación continua del personal\n- Gestión de soportes y documentación física\n- Procedimientos de escritorio y pantalla limpia\n- Auditorías periódicas internas y externas\n\nAdicionalmente, {company} ha establecido un procedimiento de notificación de brechas de seguridad a la Autoridad de Control y, cuando sea necesario, a los interesados, conforme a lo establecido en los artículos 33 y 34 del RGPD.\n\n{company} revisa y actualiza periódicamente estas medidas de seguridad en función de los resultados de las evaluaciones de riesgos realizadas, los avances tecnológicos y los cambios organizativos que pudieran producirse."
                ]
            },
            "cookies": {
                "standard": [
                    "Nuestro sitio web utiliza cookies y tecnologías similares para mejorar la experiencia del usuario, analizar el tráfico y personalizar el contenido.\n\n**¿Qué son las cookies?**\n\nLas cookies son pequeños archivos de texto que se almacenan en su dispositivo cuando visita un sitio web. Estas cookies pueden ser propias (gestionadas por {company}) o de terceros (gestionadas por otras empresas).\n\n**Tipos de cookies que utilizamos:**\n\n- **Cookies técnicas**: Son necesarias para el funcionamiento correcto del sitio web.\n- **Cookies analíticas**: Nos permiten analizar el uso que hace del sitio web para mejorar nuestros servicios.\n- **Cookies de preferencias**: Recuerdan sus preferencias y configuraciones.\n- **Cookies de publicidad**: Utilizadas para mostrarle anuncios relevantes basados en sus intereses.\n\n**¿Cómo gestionar las cookies?**\n\nPuede configurar su navegador para que rechace todas o algunas cookies, o para que le avise cuando un sitio web intenta colocar una cookie. Sin embargo, si bloquea o elimina cookies, es posible que algunas partes de nuestro sitio web no funcionen correctamente.\n\nPara más información sobre las cookies que utilizamos y cómo gestionarlas, consulte nuestra [Política de Cookies](#)."
                ],
                "basic": [
                    "Nuestro sitio web usa cookies (pequeños archivos guardados en su dispositivo) para funcionar correctamente y mejorar su experiencia.\n\nTipos principales:\n\n- Cookies necesarias: para que la web funcione\n- Cookies analíticas: para entender cómo usa nuestra web\n- Cookies de publicidad: para mostrarle anuncios relevantes\n\nPuede configurar su navegador para rechazar todas o algunas cookies si lo desea."
                ],
                "advanced": [
                    "De conformidad con lo establecido en el artículo 22.2 de la Ley 34/2002, de 11 de julio, de Servicios de la Sociedad de la Información y Comercio Electrónico (LSSI), y en las directrices establecidas por el Grupo de Trabajo del Artículo 29 (actual Comité Europeo de Protección de Datos) y la Agencia Española de Protección de Datos, {company} le informa sobre la utilización de dispositivos de almacenamiento y recuperación de datos (cookies y tecnologías similares) en su sitio web.\n\n**1. Definición y función de las cookies**\n\nUna cookie es un fichero que se descarga en el dispositivo del usuario al acceder a determinadas páginas web o aplicaciones. Las cookies permiten a un sitio web, entre otras cosas, almacenar y recuperar información sobre los hábitos de navegación de un usuario o de su equipo y, dependiendo de la información que contengan y de la forma en que utilice su equipo, pueden utilizarse para reconocer al usuario.\n\n**2. Tipos de cookies utilizadas en este sitio web**\n\nEn función de su permanencia en el sistema:\n\n- **Cookies de sesión**: Son temporales y desaparecen cuando el usuario cierra el navegador.\n- **Cookies persistentes**: Permanecen en el dispositivo durante un tiempo determinado.\n\nEn función de su finalidad:\n\n- **Cookies técnicas**: Permiten la navegación y utilización de las diferentes opciones o servicios que ofrece el sitio web.\n- **Cookies de personalización**: Permiten acceder al servicio con características predefinidas en función de criterios del usuario.\n- **Cookies analíticas**: Permiten el seguimiento y análisis del comportamiento de los usuarios.\n- **Cookies publicitarias**: Permiten la gestión de los espacios publicitarios en el sitio web.\n- **Cookies de publicidad comportamental**: Almacenan información del comportamiento de los usuarios para mostrar publicidad personalizada.\n\nEn función de su origen:\n\n- **Cookies propias**: Enviadas al dispositivo del usuario desde un equipo o dominio gestionado por {company}.\n- **Cookies de terceros**: Enviadas al dispositivo del usuario desde un equipo o dominio no gestionado por {company}, sino por otra entidad colaboradora.\n\n**3. Cookies utilizadas y finalidades**\n\n| Nombre | Tipo | Propósito | Duración | Origen |\n|--------|------|-----------|----------|--------|\n| [Detalle de cookies específicas del sitio] |\n\n**4. Base jurídica del tratamiento**\n\nLa instalación de cookies técnicas, estrictamente necesarias para la prestación de un servicio expresamente solicitado por el usuario, no requiere su consentimiento. Para el resto de cookies, la base jurídica del tratamiento es su consentimiento, manifestado mediante la acción afirmativa de aceptar su uso a través del banner de cookies o la configuración de su navegador.\n\n**5. Ejercicio de derechos y reclamaciones**\n\nPuede modificar la configuración de cookies en cualquier momento a través de nuestra herramienta de gestión de consentimiento accesible desde cualquier página del sitio web. Asimismo, puede configurar su navegador para rechazar todas o algunas cookies, o para recibir un aviso cuando se envíe una cookie.\n\nLe informamos que el rechazo de determinadas cookies puede afectar al correcto funcionamiento del sitio web o a la prestación de determinados servicios.\n\n**6. Transferencias internacionales**\n\nAlgunas de las cookies de terceros utilizadas pueden implicar transferencias internacionales de datos. En estos casos, {company} se asegura de que dichas transferencias cuentan con las garantías adecuadas de conformidad con lo establecido en los artículos 44 a 50 del RGPD.\n\n**7. Actualización de la Política de Cookies**\n\n{company} se reserva el derecho de modificar esta política de cookies en función de requisitos legislativos o para adaptarla a nuevas directrices o recomendaciones. Se recomienda a los usuarios que visiten periódicamente esta página para estar informados de los cambios efectuados.\n\nPara obtener información más detallada sobre el uso de cookies y sus finalidades específicas, puede consultar nuestra [Política de Cookies completa](#)."
                ]
            },
            "modificaciones": {
                "standard": [
                    "Esta Política de Privacidad puede ser actualizada en cualquier momento para adaptarla a novedades legislativas o cambios en nuestras actividades. Si se producen cambios significativos, se lo notificaremos a través de nuestra página web o, si procede, mediante correo electrónico.\n\nLe recomendamos que revise periódicamente esta política para estar informado de cómo protegemos su información. La continuación en el uso de nuestros servicios después de la publicación de cambios en esta política implicará la aceptación de los mismos."
                ],
                "basic": [
                    "Podemos actualizar esta política cuando sea necesario. Si hacemos cambios importantes, se lo notificaremos por email o en nuestra web.\n\nRevise esta política de vez en cuando para estar informado de los cambios."
                ],
                "advanced": [
                    "{company}, en su compromiso con el cumplimiento normativo y la mejora continua, se reserva el derecho de actualizar y modificar la presente Política de Privacidad cuando concurra alguna de las siguientes circunstancias:\n\n- Cambios en la legislación aplicable en materia de protección de datos\n- Modificaciones jurisprudenciales o doctrinales relevantes\n- Directrices, recomendaciones o circulares de las autoridades de control\n- Modificaciones en los productos o servicios ofrecidos por {company}\n- Cambios en los procedimientos internos de tratamiento de datos personales\n- Resultados de auditorías periódicas de protección de datos\n- Adaptaciones necesarias tras evaluaciones de impacto relativas a la protección de datos\n\nEn caso de modificaciones sustanciales que afecten significativamente al tratamiento de datos personales, {company} adoptará las medidas necesarias para informar a los interesados con suficiente antelación, a través de alguno de los siguientes medios:\n\n- Notificación visible en el sitio web o aplicaciones\n- Comunicación directa mediante correo electrónico, cuando sea posible\n- Avisos en los establecimientos físicos, cuando proceda\n\nLa versión actualizada de la Política de Privacidad será siempre accesible en este sitio web, indicándose claramente la fecha de la última actualización en el pie del documento.\n\nLe recomendamos encarecidamente que consulte esta Política de Privacidad periódicamente. El uso continuado de nuestros servicios tras la publicación de cambios en esta política implicará que usted ha sido informado de dichos cambios, sin perjuicio de los derechos que le asisten conforme al RGPD.\n\nLas modificaciones de la Política de Privacidad no tendrán efectos retroactivos, salvo que así lo exija la normativa aplicable o resulte más beneficioso para los interesados."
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
    }

def get_legal_clauses():
    """Devuelve las cláusulas legales para diferentes tipos de documentos"""
    return {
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

def get_legal_phrases():
    """Devuelve frases legales específicas para diferentes tipos de documentos"""
    return {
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
    }

def get_variant_intros():
    """Devuelve variantes de introducciones para diferentes documentos"""
    return {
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
    }

def get_gdpr_references():
    """Devuelve referencias al RGPD para diferentes secciones"""
    return {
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
    }
