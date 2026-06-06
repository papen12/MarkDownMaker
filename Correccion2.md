Proyecto Base de adecuación al

CAPÍTULO XI: REGLAMENTO PARA EMPRESAS DE TECNOLOGÍA FINANCIERA

ASFI

|  |  |
| --- | --- |
| ![](data:image/png;base64...) | Remotepay Solutions S.R.L. (Bolivia) |

POLÍTICA DESARROLLO SEGURO, PROCEDIMIENTO SDLC SEGURO

|  |  |  |
| --- | --- | --- |
| **Proyecto:**  Proyecto Base de adecuación al  CAPÍTULO XI: REGLAMENTO PARA EMPRESAS DE TECNOLOGÍA FINANCIERA | **Descripción:**  Implementación de un marco integral de gobierno, gestión de riesgos, ciberseguridad y continuidad operativa, basado en ISO/IEC 27002:2022, para apoyar el cumplimiento del Capítulo XI del Reglamento para Empresas de Tecnología Financiera. | |
| **Código: POL-SGSI-009** | **Fecha:**  **03 / 06 /2026** | **Versión**:  1.0 |
| **Responsable:** | Gerencia General  Remotepay Solutions S.R.L. (Bolivia) | |
| **Implementación:** | **SISCOTEC SRL.** | |

**Tabla de contenidos**

|  |
| --- |
| CONTROL DE DOCUMENTACIÓN |

**LISTA DE DISTRIBUCIÓN**

|  |  |
| --- | --- |
| **Aéreas** | **Funcionarios (Puestos)** |
| Operaciones | Personal operativo Remotepay Solutions S.R.L. |
| Administración | Personal administrativo |
| Seguridad | Responsable SGSI |
| Terceras Partes | Consultores y proveedores autorizados |
|  |  |

**CONTROL DE CAMBIOS DEL DOCUMENTO**

|  |  |  |  |
| --- | --- | --- | --- |
| **Ver.** | **Fecha** | **Descripción cambios** | **Páginas Afectadas** |
| 1.0 | Junio 2026 | Emisión inicial | Todas |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

**CLASIFICACIÓN DE LA INFORMACIÓN**

|  |  |
| --- | --- |
| **Confidencial -** Es el más alto nivel de clasificación de la información; el presente documento se encuentra estrictamente limitado para su acceso a un número restringido de personas, que se encuentran detalladas en la lista de Distribución. | **[ X]** |
| **Reservada** - Información cuya divulgación debe ser restringida únicamente al personal que la requiere conocer, previa autorización de la Gerencia General de la Compañía. | **[ ]** |
| **Pública -** Información de uso general que por su contenido o contexto no requiere de protección especial y su distribución pública ha sido permitida a través de canales autorizados por la empresa. | **[ ]** |

# Objetivo

Establecer los lineamientos, controles y responsabilidades para garantizar la separación lógica y operativa de los ambientes de desarrollo, prueba y producción utilizados por Remotepay Solutions S.R.L. (Bolivia) y MERU Internacional, asegurando que ningún cambio de código, configuración o despliegue acceda o afecte al entorno productivo sin haber superado los controles y validaciones establecidos en el ciclo de desarrollo seguro de software.

La presente política se enmarca en el cumplimiento del Capítulo XI del Reglamento para Empresas de Tecnología Financiera de la ASFI, aplicando los principios de la norma ISO/IEC 27001:2022 y las buenas prácticas de DevSecOps, con el propósito de proteger la integridad, disponibilidad y confidencialidad de los sistemas financieros digitales de MERU, así como de los datos de sus usuarios, partners y operaciones en Bolivia.

Asimismo, la política incorpora como marcos de referencia de seguridad aplicada los estándares publicados por el **Open Worldwide Application Security Project (OWASP)**, considerando:

* **OWASP Top 10:2025**, para la prevención de vulnerabilidades en aplicaciones web y servicios backend.
* **OWASP Mobile Application Security Verification Standard (MASVS) v1.4.2**, para la seguridad de la aplicación móvil Flutter desplegada en Android e iOS.
* **OWASP API Security Top 10:2023**, para la protección de las APIs REST utilizadas en las integraciones internas y con partners externos.

# Alcance

La presente política aplica a:

**Ambientes Tecnológicos**

* Ambiente de desarrollo local (dockerizado, ejecutado en máquinas de los desarrolladores).
* Ambiente de staging / pruebas (cuentas designadas con acceso controlado a producción).
* Ambiente de producción (infraestructura AWS con despliegue vía GitHub Actions y Fargate).

**Stack de Desarrollo**

* **Frontend / Aplicación móvil:** Flutter, con SDKs de partners integrados según corresponda a cada integración.
* **Backend:** Node.js, Express, Next.js, sobre base JavaScript/TypeScript.
* **Bases de datos:** PostgreSQL (gestionado mediante AWS RDS, con réplicas y respaldos automáticos) y Redis.
* **Mensajería y comunicación asíncrona:** AWS SQS, AWS SNS y Apache Kafka (utilizado para réplicas de bases de datos).
* **Contenedorización:** Docker (ambiente de desarrollo local) y AWS Fargate (ambiente de producción).
* **Registro de imágenes:** AWS ECR (Elastic Container Registry).
* **Control de versiones y CI/CD:** GitHub y GitHub Actions.

**Organización de Contenedores y APIs**

* La plataforma MERU está organizada mediante una arquitectura de contenedores Docker, donde cada servicio backend desarrollado en Node.js/Express se ejecuta de forma aislada dentro de su propio contenedor, tanto en el ambiente de desarrollo local como en el ambiente de producción desplegado en AWS Fargate.
* Cada contenedor expone sus funcionalidades a través de APIs REST, las cuales son consumidas por la aplicación móvil Flutter, por otros servicios internos y por los partners externos integrados a la plataforma.
* La comunicación entre contenedores y servicios se gestiona mediante mecanismos de mensajería asíncrona (AWS SQS y AWS SNS) y replicación de datos (Apache Kafka), garantizando el desacoplamiento entre servicios y la resiliencia operativa de la plataforma.
* Las imágenes de cada contenedor son construidas durante el pipeline de GitHub Actions y almacenadas en AWS ECR, desde donde son desplegadas en AWS Fargate para su ejecución en producción.

**Personal Involucrado**

* CTO y líder principal de desarrollo (únicos autorizados para disparar despliegues a producción).
* Equipo de desarrollo backend y frontend de MERU Internacional.
* Equipo de producción, operaciones y Chief of Staff involucrado en validaciones previas al lanzamiento.
* Personal de Compliance & Seguridad de Remotepay Solutions S.R.L. (Bolivia).

**Plataformas y Tecnologías**

* Repositorios de código fuente en GitHub.
* Pipelines de integración y despliegue continuo (GitHub Actions).
* Infraestructura cloud AWS (ECR, Fargate, RDS, SQS, SNS, Kafka).
* Herramientas de gestión de feature flags y rollout progresivo (Statsig).
* Herramientas de monitoreo y detección de errores (Sentry, New Relic).
* Aplicaciones móviles desplegadas en marketplaces (Android, iOS).

**Procesos Cubiertos**

* Ciclo de vida del desarrollo de software (SDLC).
* Gestión de cambios y control de versiones.
* Proceso de despliegue y release management.
* Pruebas funcionales y smoke tests previos a producción.
* Gestión de incidentes, mejora continua y resolución de errores en producción, incluyendo el flujo: detección por soporte especializado → documentación en Jira → análisis por equipo de producto y tech → desarrollo de solución → despliegue bajo procedimiento establecido.

# Definiciones

|  |  |
| --- | --- |
| **Término** | **Descripción** |
| Ambiente de Desarrollo | Entorno local dockerizado donde los desarrolladores construyen y prueban su código de manera aislada, sin dependencia de servidores externos ni del ambiente productivo. |
| Ambiente de Staging / Pruebas | Entorno controlado que simula condiciones de producción, utilizado para ejecutar pruebas funcionales y smoke tests con cuentas designadas antes de autorizar un despliegue. |
| Ambiente de Producción | Infraestructura cloud en AWS donde se ejecutan los servicios financieros digitales de MERU accesibles por usuarios reales. |
| SDLC Seguro | Ciclo de vida del desarrollo de software que incorpora controles de seguridad en cada etapa, desde el diseño hasta el despliegue y mantenimiento. |
| DevSecOps | Metodología que integra prácticas de seguridad de forma continua dentro del ciclo de desarrollo y operaciones de software. |
| CI/CD | Integración y despliegue continuos. Proceso automatizado que permite construir, probar y desplegar código de manera controlada y trazable. |
| GitHub Actions | Herramienta de automatización utilizada por MERU para ejecutar pipelines de CI/CD, incluyendo la ejecución de pruebas, construcción de imágenes y despliegue en AWS. |
| Fargate | Servicio administrado de AWS utilizado para el despliegue y ejecución de contenedores Docker en producción, sin gestión directa de servidores. |
| Docker | Tecnología de contenedorización utilizada para empaquetar y ejecutar aplicaciones de forma aislada y reproducible en el ambiente de desarrollo. |
| Feature Flag | Mecanismo de control que permite activar o desactivar funcionalidades de software para grupos específicos de usuarios sin necesidad de un nuevo despliegue. |
| Rollout Progresivo | Estrategia de lanzamiento gradual de nuevas funcionalidades a un porcentaje incremental de usuarios, permitiendo detectar y corregir errores antes de una liberación total. |
| Smoke Test | Prueba funcional básica ejecutada en entorno productivo controlado con cuentas designadas, cuyo objetivo es verificar que las funcionalidades críticas operan correctamente antes del lanzamiento. |
| Pull Request | Solicitud formal de integración de cambios de código en la rama principal del repositorio, sujeta a revisión y aprobación por parte del líder técnico autorizado. |
| ECR | Elastic Container Registry. Servicio de AWS utilizado para almacenar y gestionar imágenes Docker generadas durante el proceso de build. |
| RDS | Servicio administrado de bases de datos relacionales en AWS, utilizado por MERU para la gestión de datos en PostgreSQL con réplicas y respaldos automáticos. |

|  |  |
| --- | --- |
| Sentry | Herramienta de monitoreo de errores en tiempo real utilizada para detectar comportamientos anómalos tras cada despliegue. |
| New Relic | Plataforma de observabilidad utilizada para el monitoreo del rendimiento y disponibilidad de los servicios en producción. |
| Statsig | Herramienta de gestión de feature flags y rollout progresivo utilizada por MERU para controlar la liberación gradual de nuevas funcionalidades. |

<AJUSTAR CARGOS>

# Roles y responsabilidades

|  |  |
| --- | --- |
| **Rol** | **Responsabilidad** |
| CTO – MERU Internacional | Autorizar y ejecutar despliegues a producción. Supervisar el cumplimiento del proceso de separación de ambientes y aprobar excepciones justificadas. |
| Líder Principal de Desarrollo – MERU Internacional | Ejecutar despliegues a producción conjuntamente con el CTO. Revisar y aprobar pull requests antes de la integración a la rama principal. Supervisar la correcta ejecución de los pipelines de CI/CD. |
| Equipo de Desarrollo Backend y Frontend | Desarrollar y probar código exclusivamente en el ambiente local dockerizado. Garantizar que ningún cambio sea promovido a producción sin haber superado las etapas de revisión y prueba establecidas. |
| Equipo de Producto y Operaciones | Coordinar y validar la planificación de releases. Participar en las pruebas funcionales previas al lanzamiento con cuentas designadas. Definir el calendario de salida de nuevas funcionalidades. |
| Chief of Staff y Gerencia – MERU | Participar como usuarios de prueba en validaciones previas al lanzamiento de nuevas funcionalidades. Aprobar el business case de nuevos desarrollos. |
| Compliance & Seguridad – Remotepay Solutions S.R.L. (Bolivia) | Supervisar el cumplimiento de la presente política. Verificar que los controles de separación de ambientes sean aplicados conforme a los lineamientos establecidos. Coordinar auditorías y revisiones periódicas del proceso. |
| Responsable SGSI – Remotepay Solutions S.R.L. (Bolivia) | Mantener actualizada la presente política. Gestionar las no conformidades identificadas y coordinar los planes de remediación correspondientes. |
| Equipo de Soporte Especializado | Identificar y documentar incidencias en producción. Escalar tickets al equipo de producto y desarrollo con la información y hallazgos necesarios para su resolución. |

# Lineamientos de Seguridad

# Separación de Ambientes

MERU Internacional deberá mantener en todo momento la separación lógica y operativa de los siguientes ambientes:

|  |  |  |
| --- | --- | --- |
| **Ambiente** | **Descripción** | **Acceso Autorizado** |
| Desarrollo | Entorno local dockerizado en máquinas de los desarrolladores, con data simulada mediante repositorio de datos de prueba. Sin conexión a producción. | Equipo de desarrollo |
| Staging / Pruebas | Entorno controlado con cuentas designadas que realizan smoke tests contra partners reales antes de cada despliegue. | CTO, Líder Principal, Chief of Staff, Gerencia<AJUSTAR> |
| Producción | Infraestructura AWS (Fargate, RDS, ECR) accesible únicamente por usuarios reales y desplegable solo por personal autorizado. | CTO y Líder Principal de Desarrollo<AJUSTAR> |

Queda estrictamente prohibido:

* Ejecutar código de desarrollo directamente sobre el ambiente productivo.
* Utilizar datos reales de usuarios en ambientes de desarrollo o prueba.
* Promover cambios a producción sin haber superado las etapas de revisión, prueba y aprobación establecidas.
  1. **Desarrollo Seguro de Aplicaciones Web (OWASP Top 10)**

MERU Internacional deberá incorporar controles de seguridad en todas las fases del ciclo de vida del desarrollo de software (SDLC), considerando los riesgos y vulnerabilidades identificados en el marco de referencia **OWASP Top 10:2025** para aplicaciones web.

Dado que la plataforma MERU se encuentra compuesta por aplicaciones web, servicios backend desarrollados en Node.js/Express, componentes frontend, integraciones con partners externos y servicios desplegados sobre infraestructura AWS, los controles descritos en esta sección deberán ser considerados durante las etapas de diseño, desarrollo, pruebas, despliegue, operación y mantenimiento de los sistemas.

El presente marco constituye la referencia mínima de seguridad para la prevención, detección y mitigación de vulnerabilidades en aplicaciones web, complementándose con los controles específicos definidos en las secciones de **Seguridad de Aplicaciones Móviles (OWASP MASVS)** y **Seguridad de APIs (OWASP API Security Top 10)** de la presente política.

# Control de Acceso y Privilegios Mínimos (OWASP A01:2025 – Broken Access Control)

En concordancia con el principio de mínimo privilegio establecido en la POL-SGSI-006:

* Solo el CTO y el Líder Principal de Desarrollo están autorizados para disparar despliegues a producción mediante GitHub Actions, independientemente del rol o antigüedad del desarrollador.
* Todo pull request deberá ser revisado y aprobado por el líder técnico autorizado antes de su integración a la rama principal.
* Los accesos a AWS IAM, ECR y Fargate deberán estar restringidos por roles y políticas definidas, aplicando denegación por defecto para recursos no públicos.
* Se deberá registrar y monitorear todo intento de acceso no autorizado a los ambientes productivos.

# Gestión Segura del Pipeline CI/CD (OWASP A08:2025 – Integrity Failures)

El pipeline de integración y despliegue continúo implementado en GitHub Actions deberá garantizar:

* Que toda imagen Docker generada en el proceso de build sea verificada antes de su subida al ECR de AWS.
* Que las dependencias y librerías utilizadas en el proyecto provengan únicamente de fuentes oficiales y verificadas.
* Que el pipeline incluya etapas secuenciales obligatorias en el siguiente orden:
  1. Ejecución de test cases unitarios.
  2. Build de la imagen Docker.
  3. Subida de la imagen al ECR.
  4. Despliegue en Fargate, únicamente bajo autorización explícita del CTO o Líder Principal.
* Que ningún desarrollador no autorizado pueda modificar o saltarse las etapas del pipeline.

# Seguridad en el Desarrollo de Software (OWASP A06:2025 – Insecure Design)

MERU Internacional deberá incorporar controles de seguridad desde las etapas tempranas del ciclo de desarrollo, considerando los siguientes lineamientos:

* Todo nuevo desarrollo, feature o integración con un partner deberá incluir la identificación de casos borde y validaciones de seguridad antes de su implementación.
* Se deberá adoptar progresivamente los lineamientos del OWASP Top 10 2025 como referencia mínima para el desarrollo seguro, con especial atención en aplicaciones móviles Flutter y servicios backend Node.js/Express.
* El equipo de desarrollo deberá incorporar revisiones de seguridad en el proceso de aprobación de pull requests, no limitándose únicamente a la revisión funcional del código.
* Se deberá adoptar formalmente el modelo de seguridad **Zero Trust** como principio transversal a toda la arquitectura y ciclo de desarrollo de MERU, bajo el cual ningún componente, usuario, servicio interno o partner externo será considerado confiable por defecto, independientemente de su ubicación en la red o de haber sido autenticado previamente. Este principio implica:
* Verificación explícita y continua de identidad y contexto en cada solicitud, tanto en las APIs internas como en las integraciones con partners externos.
* Aplicación del principio de mínimo privilegio en todos los accesos a recursos, servicios AWS (ECR, Fargate, RDS, SQS, SNS, Kafka) y datos de usuarios.
* Asunción de compromiso potencial en todo momento, manteniendo monitoreo activo mediante Sentry y New Relic para la detección temprana de comportamientos anómalos.
* Segmentación de accesos por ambiente, garantizando que ningún componente del ambiente de desarrollo tenga acceso directo a recursos de producción.
* Respecto a la **metodología de trabajo**, MERU Internacional opera bajo un modelo de desarrollo ágil adaptado, con características de Scrum con sprints flexibles, en el cual los tiempos de desarrollo se ajustan según la naturaleza y prioridad de cada cambio. En este contexto, la incorporación de controles de seguridad deberá integrarse de forma proporcional y no disruptiva al ritmo de desarrollo, considerando que los cambios pueden originarse por: incidencias en producción, actualizaciones requeridas por partners externos, mejoras de features existentes o nuevos desarrollos con business case aprobado. En todos los casos, sin excepción, deberán aplicarse los controles de seguridad definidos en la presente política antes de autorizar cualquier despliegue a producción.
* Se recomienda la adopción formal de threat modeling para flujos críticos de la plataforma MERU, incluyendo como mínimo: transacciones financieras, autenticación de usuarios, integraciones con partners externos y el proceso de despliegue a producción mediante GitHub Actions.

# Gestión de Vulnerabilidades Técnicas (OWASP A03:2025 – Software Supply Chain Failures)

MERU Internacional deberá mantener un proceso formal y periódico de identificación, evaluación y remediación de vulnerabilidades técnicas en todos los componentes de su stack tecnológico, considerando tanto las dependencias activas como los componentes heredados (legacy).

**Frecuencia del análisis de vulnerabilidades:**

* Se deberá realizar un análisis de vulnerabilidades de alcance completo **dos veces al año** (semestral), como revisión planificada y documentada de todo el stack tecnológico.
* Adicionalmente, deberá ejecutarse un análisis de vulnerabilidades **ante cada cambio o actualización significativa en la plataforma**, incluyendo: incorporación de nuevas dependencias, actualización de frameworks, integración de nuevos partners o modificaciones en la infraestructura AWS.
* El análisis semestral deberá quedar registrado formalmente, indicando: fecha de ejecución, componentes analizados, vulnerabilidades identificadas, nivel de criticidad y plan de remediación con responsable y fecha comprometida.

**Inventario de dependencias:**

* Se deberá mantener un inventario actualizado de todas las dependencias, frameworks y librerías utilizadas en el stack tecnológico de MERU, incluyendo: Flutter y sus SDKs de partners integrados, Node.js, Express, Next.js, PostgreSQL y Redis.
* El inventario deberá distinguir entre componentes **activos** (en uso en la versión actual de la plataforma) y componentes **legacy** (versiones anteriores o componentes en proceso de deprecación que aún puedan estar presentes en el código base), aplicando controles diferenciados según su estado:
  + Los componentes activos deberán mantenerse actualizados y libres de vulnerabilidades conocidas con criticidad alta o crítica.
  + Los componentes legacy deberán estar formalmente identificados, con una fecha estimada de retiro o migración, y con controles compensatorios documentados mientras permanezcan en uso.

**Análisis continuo en el pipeline:**

* Las herramientas de análisis de seguridad configuradas en GitHub Actions deberán ejecutarse en cada subida de código, revisando warnings y alertas de seguridad antes de autorizar cualquier despliegue. Ningún despliegue a producción podrá ser autorizado por el CTO o el Líder Principal de Desarrollo si existen alertas de seguridad de criticidad alta o crítica sin resolver.
* Los resultados de cada ejecución del análisis en el pipeline deberán quedar registrados como evidencia trazable del proceso de control de calidad y seguridad previo al despliegue.

# Prevención de Inyección y Validación de Entradas (OWASP A05:2025 – Injection)

Dado que MERU utiliza PostgreSQL, Redis y se conecta con múltiples partners mediante APIs, se deberá garantizar:

* Que todas las consultas a bases de datos utilicen consultas parametrizadas o mecanismos ORM seguros, evitando la construcción dinámica de queries con datos no validados.
* Que todos los datos recibidos desde aplicaciones móviles (Flutter), portales web y endpoints de partners sean validados, filtrados y saneados antes de su procesamiento.
* Que los endpoints expuestos a partners cuenten con validaciones estrictas de formato, tipo y rango de valores, considerando especialmente los casos bordes identificados durante las integraciones.

# Gestión de Errores y Monitoreo Continuo (OWASP A09:2025 – Logging & Alerting Failures / A10:2025 – Mishandling of Exceptions)

* Sentry deberá estar activo en todo momento para la captura y notificación de errores en tiempo real post-despliegue, con alertas configuradas hacia el equipo técnico autorizado.
* New Relic deberá utilizarse para el monitoreo de rendimiento y disponibilidad de los servicios en producción, con umbrales de alerta definidos.
* Todo evento de seguridad relevante deberá ser registrado, incluyendo: intentos de despliegue no autorizados, errores críticos en producción, activaciones y desactivaciones de feature flags y rollbacks.
* El proceso de rollout progresivo mediante Statsig deberá incluir monitoreo activo del comportamiento del feature entre cada incremento porcentual, con criterios de rollback claramente definidos antes de cada lanzamiento.

# Seguridad de Aplicaciones Móviles (OWASP MASVS)

Dado que MERU Internacional opera una aplicación móvil desarrollada en Flutter, disponible en los marketplaces de Android e iOS, y que dicha aplicación procesa transacciones financieras, datos de identidad (KYC) y credenciales de usuarios, se establece como marco de referencia el **OWASP Mobile Application Security Verification Standard (MASVS) v1.4.2**, aplicando el nivel de verificación **MASVS-L2 (Defense-in-Depth)**, con controles selectivos de **MASVS-R** para la protección de propiedad intelectual y resiliencia ante ingeniería inversa.

El nivel L2 es obligatorio dado que MERU clasifica como aplicación financiera que maneja datos altamente sensibles, en concordancia con los criterios establecidos por el propio estándar MASVS para el sector financiero y los requisitos del Capítulo XI del Reglamento para Empresas de Tecnología Financiera de la ASFI.

# Arquitectura, Diseño y Modelado de Amenazas (MASVS-V1)

MERU Internacional deberá garantizar que la seguridad sea considerada desde las etapas de diseño de la aplicación móvil y sus servicios remotos asociados, en coherencia con lo establecido en el lineamiento 5.2.3 de la presente política:

* Todos los componentes de la aplicación móvil Flutter, los servicios backend Node.js/Express y los servicios AWS asociados (ECR, Fargate, RDS, SQS, SNS, Kafka) deberán estar identificados, documentados y justificada su necesidad dentro de la arquitectura (MSTG-ARCH-1).
* Los controles de seguridad nunca deberán aplicarse únicamente del lado del cliente (app Flutter). Toda validación crítica de negocio, autenticación y autorización deberá ser verificada en los endpoints remotos del backend (MSTG-ARCH-2).
* Se deberá mantener y actualizar una arquitectura de alto nivel documentada de la aplicación móvil y sus servicios remotos, en la que la seguridad haya sido explícitamente considerada. Este documento constituye un entregable requerido para la adecuación regulatoria ante la ASFI (MSTG-ARCH-3).
* La información considerada sensible en el contexto de MERU, incluyendo datos de identidad (KYC), credenciales de acceso, datos de tarjetas, saldos y datos de transacciones, deberá estar claramente identificada y clasificada dentro del modelo de datos de la plataforma (MSTG-ARCH-4).
* Se deberá producir formalmente un modelo de amenazas (threat model) para los flujos críticos de la plataforma MERU, incluyendo como mínimo: autenticación de usuarios, ejecución de transacciones financieras, integración con partners externos y proceso de despliegue a producción. Este modelo deberá identificar amenazas potenciales y las contramedidas implementadas o planificadas (MSTG-ARCH-6).
* La seguridad deberá estar integrada en todas las fases del ciclo de vida del desarrollo de software (SDLC), desde el diseño hasta el retiro, en alineación con el proceso DevSecOps descrito en la presente política (MSTG-ARCH-10).
* La aplicación MERU deberá cumplir con las leyes y regulaciones de privacidad aplicables en cada país de operación, incluyendo Bolivia, en concordancia con los requisitos de la ASFI y la normativa vigente de protección de datos personales (MSTG-ARCH-12).

# Almacenamiento de Datos y Privacidad (MASVS-V2)

Dado que la aplicación MERU procesa y potencialmente almacena en dispositivo información financiera y datos personales de sus usuarios, se deberán aplicar los siguientes controles:

* Las credenciales de usuario, tokens de sesión y cualquier clave criptográfica utilizada por la aplicación deberán almacenarse exclusivamente mediante los mecanismos de almacenamiento seguro provistos por el sistema operativo (Keychain en iOS, Keystore en Android), nunca en almacenamiento plano o SharedPreferences sin cifrar *(MSTG-STORAGE-1)*.
* Ningún dato sensible deberá almacenarse fuera del contenedor de la aplicación o de las facilidades de almacenamiento seguro del sistema *(MSTG-STORAGE-2)*.
* La aplicación no deberá escribir datos sensibles —incluyendo tokens, datos de tarjetas, saldos o información de identidad— en los logs de la aplicación. Se deberá revisar y validar la configuración de Sentry para garantizar que no capture ni transmita datos sensibles en los reportes de errores *(MSTG-STORAGE-3)*.
* Los datos sensibles de usuarios no deberán ser compartidos con SDKs de terceros (partners) más allá de lo estrictamente necesario para la operación del servicio, y dicho intercambio deberá estar documentado y justificado dentro de la arquitectura *(MSTG-STORAGE-4)*.
* La aplicación no deberá exponer datos sensibles como contraseñas, PINs o números de tarjeta a través de la interfaz de usuario, aplicando enmascaramiento de campos y deshabilitando la caché del teclado en campos que procesen este tipo de información *(MSTG-STORAGE-7)*.

# Criptografía (MASVS-V3)

La aplicación MERU deberá garantizar el uso correcto de criptografía en todos sus componentes:

* La aplicación no deberá depender de criptografía simétrica con claves embebidas en el código fuente como único método de cifrado *(MSTG-CRYPTO-1)*.
* Se deberán utilizar únicamente implementaciones de primitivas criptográficas probadas y reconocidas por la industria, evitando implementaciones propias o algoritmos deprecados *(MSTG-CRYPTO-2, MSTG-CRYPTO-4)*.
* Los valores aleatorios utilizados en procesos de seguridad —como generación de tokens, identificadores de sesión o claves temporales— deberán generarse mediante un generador de números aleatorios suficientemente seguro *(MSTG-CRYPTO-6)*.

# Autenticación y Gestión de Sesiones (MASVS-V4)

Considerando que la aplicación MERU provee acceso a servicios financieros remotos:

* La autenticación de usuarios deberá realizarse siempre en el endpoint remoto del backend, nunca validándose exclusivamente en el lado del cliente *(MSTG-AUTH-1)*.
* La gestión de sesiones deberá utilizar identificadores generados aleatoriamente, sin transmitir las credenciales del usuario en cada solicitud *(MSTG-AUTH-2)*.
* El backend deberá invalidar la sesión activa del usuario al momento del cierre de sesión, sin posibilidad de reutilización del token *(MSTG-AUTH-4)*.
* Se deberá implementar una política de contraseñas definida y aplicada en el endpoint remoto *(MSTG-AUTH-5)*.
* El backend deberá implementar mecanismos de protección contra intentos excesivos de envío de credenciales (rate limiting / bloqueo temporal) *(MSTG-AUTH-6)*.
* Las sesiones deberán ser invalidadas en el backend tras un período de inactividad definido, y los tokens de acceso deberán tener fecha de expiración *(MSTG-AUTH-7)*.
* Las transacciones financieras de alto valor o impacto deberán requerir autenticación escalonada (step-up authentication) como control adicional *(MSTG-AUTH-10)*.
* Los modelos de autorización deberán estar definidos y aplicados en el endpoint remoto, garantizando que cada usuario acceda únicamente a los recursos y operaciones que le corresponden según su rol *(MSTG-AUTH-12)*.

# Comunicación de Red (MASVS-V5)

Dado que la aplicación MERU se comunica con servicios backend en AWS y con múltiples endpoints de partners externos:

* Toda comunicación de datos entre la aplicación móvil y los servicios remotos deberá realizarse mediante TLS, sin excepción y de forma consistente en toda la aplicación *(MSTG-NETWORK-1)*.
* La configuración TLS deberá estar alineada con las mejores prácticas vigentes de la industria, utilizando versiones modernas del protocolo y suites de cifrado robustas *(MSTG-NETWORK-2)*.
* La aplicación deberá verificar el certificado X.509 del endpoint remoto al establecer cada conexión segura, aceptando únicamente certificados firmados por una CA confiable *(MSTG-NETWORK-3)*.

# Calidad de Código y Configuración de Build (MASVS-V7)

En concordancia con el pipeline CI/CD implementado en GitHub Actions descrito en el lineamiento 5.2.2:

* La aplicación deberá estar firmada con un certificado válido cuya clave privada esté adecuadamente protegida, tanto para las versiones Android como iOS publicadas en los marketplaces *(MSTG-CODE-1)*.
* Los builds publicados en producción deberán compilarse en modo release, con la depuración deshabilitada *(MSTG-CODE-2)*.
* Los símbolos de depuración deberán ser removidos de los binarios nativos antes de su publicación *(MSTG-CODE-3)*.
* El código de depuración, backdoors ocultos y configuraciones de desarrollo no deberán estar presentes en los builds de producción. La aplicación no deberá generar logs detallados de errores o mensajes de debug en el entorno productivo *(MSTG-CODE-4)*.
* Todos los componentes de terceros utilizados por la aplicación Flutter —incluyendo los SDKs de partners integrados— deberán estar identificados en el inventario de dependencias y verificados periódicamente contra bases de datos de vulnerabilidades conocidas, en alineación con lo establecido en el lineamiento 5.2.4 *(MSTG-CODE-5)*.
* Las características de seguridad provistas por el toolchain de compilación deberán estar habilitadas, incluyendo minificación de bytecode, protección de stack y soporte PIE *(MSTG-CODE-9)*.

# Seguridad de APIs (OWASP API Security Top 10)

Considerando que MERU Internacional opera mediante una arquitectura basada en APIs REST para la integración entre la aplicación móvil Flutter, los servicios backend Node.js/Express, los servicios internos desplegados en AWS y múltiples partners externos, se adopta como marco de referencia el **OWASP API Security Top 10:2023**, con el propósito de proteger la confidencialidad, integridad, disponibilidad y trazabilidad de los servicios expuestos e integrados por la plataforma.

Los controles descritos en esta sección deberán ser considerados durante el diseño, desarrollo, pruebas, despliegue y operación de todas las APIs internas y externas utilizadas por MERU.

# Autorización a Nivel de Objeto (API1:2023 – Broken Object Level Authorization)

MERU deberá garantizar que todas las APIs validen explícitamente los permisos del usuario autenticado sobre cada recurso solicitado.

* Ninguna API deberá confiar únicamente en identificadores enviados por el cliente para determinar el acceso a recursos.
* Todo acceso a cuentas, transacciones, tarjetas, beneficiarios y datos financieros deberá validar la pertenencia del recurso al usuario autenticado.
* Los controles de autorización deberán implementarse en el backend y nunca depender exclusivamente de validaciones realizadas por la aplicación móvil o frontend.

# Autenticación Segura (API2:2023 – Broken Authentication)

Dado que las APIs permiten el acceso a información financiera y operaciones sensibles:

* Todas las APIs deberán requerir autenticación mediante mecanismos seguros basados en tokens o credenciales aprobadas por la organización.
* Los tokens deberán poseer expiración definida y mecanismos de revocación.
* Las APIs deberán implementar controles contra ataques de fuerza bruta mediante rate limiting, bloqueo temporal y monitoreo de intentos fallidos.
* Las credenciales nunca deberán transmitirse ni almacenarse en texto plano.

# Autorización sobre Propiedades y Datos (API3:2023 – Broken Object Property Level Authorization)

MERU deberá controlar estrictamente los datos expuestos por cada endpoint.

* Las respuestas deberán incluir únicamente los atributos necesarios para cada operación.
* No deberán exponerse identificadores internos, configuraciones sensibles ni información administrativa.
* Las solicitudes recibidas deberán validar explícitamente los campos permitidos para evitar modificaciones no autorizadas.
* Se deberá aplicar el principio de mínimo privilegio sobre los datos retornados por las APIs.

# Protección contra Consumo Excesivo de Recursos (API4:2023 – Unrestricted Resource Consumption)

Para garantizar la disponibilidad de los servicios:

* Las APIs deberán implementar límites de consumo por usuario, aplicación o partner.
* Se deberán establecer límites de tamaño para solicitudes, respuestas, archivos y cargas masivas.
* Las consultas complejas deberán ser monitoreadas y controladas para evitar degradación del servicio.
* Los servicios deberán disponer de mecanismos de protección contra ataques de denegación de servicio orientados a APIs.

# Autorización por Funciones (API5:2023 – Broken Function Level Authorization)

MERU deberá asegurar que cada usuario únicamente acceda a las funciones autorizadas según su rol.

* Las funcionalidades administrativas deberán estar separadas de las funcionalidades de usuarios finales.
* Los endpoints administrativos deberán validar explícitamente privilegios elevados.
* No deberán existir funciones ocultas accesibles mediante manipulación de URLs o endpoints.

# Protección de Flujos Críticos de Negocio (API8:2023 – Security Misconfiguration)

MERU deberá mantener configuraciones seguras en todos los componentes asociados a APIs.

* Todas las APIs deberán utilizar TLS 1.2 o superior.
* Las configuraciones CORS deberán limitarse exclusivamente a dominios autorizados.
* Se deberán habilitar únicamente los métodos HTTP estrictamente necesarios para cada endpoint.
* Las APIs deberán estar documentadas mediante especificaciones OpenAPI actualizadas.
* No deberá exponerse información sensible en tokens, encabezados, mensajes de error o respuestas.

# Inventario y Gestión de APIs (API9:2023 – Improper Inventory Management)

MERU deberá mantener un inventario actualizado de APIs internas y externas.

* Todas las APIs deberán estar identificadas, documentadas y clasificadas.
* Los endpoints obsoletos deberán retirarse formalmente.
* No deberán existir APIs no documentadas o desconocidas para el equipo técnico.
* Se deberá mantener trazabilidad de versiones, cambios y responsables de cada servicio.

# Consumo Seguro de APIs de Terceros (API10:2023 – Unsafe Consumption of APIs)

Considerando que MERU se integra con múltiples partners externos:

* Toda información recibida desde APIs de terceros deberá considerarse no confiable hasta ser validada.
* Las respuestas recibidas deberán ser verificadas, filtradas y saneadas antes de su procesamiento.
* Las integraciones deberán implementar tiempos máximos de espera (timeouts), validación de certificados y manejo seguro de errores.
* Los cambios comunicados por partners deberán ser evaluados antes de su incorporación en producción.
* Las integraciones críticas deberán documentar sus casos borde, controles de validación y mecanismos de recuperación ante fallos.

# Gestión de Releases y Rollout Progresivo

Todo despliegue a producción deberá seguir una estrategia de lanzamiento gradual mediante Statsig, respetando el siguiente orden de apertura:

* **Fase 1 – Beta testers internos:** el feature se habilita inicialmente para el grupo interno designado, compuesto por el equipo técnico, líderes de área y equipo de gerencia (Chief of Staff). Este grupo realiza validaciones funcionales reales, incluyendo transacciones y uso efectivo de las funcionalidades desplegadas.
* **Fase 2 – Apertura parcial al equipo MERU:** una vez validada la fase anterior sin errores críticos, se amplía el acceso al equipo interno completo de MERU, quienes actúan como usuarios de prueba en condiciones reales de uso.
* **Fase 3 – Apertura progresiva a usuarios finales:** se inicia la apertura porcentual incremental hacia los usuarios finales, comenzando por un porcentaje reducido (referencial: 5%) y aumentando gradualmente conforme se confirma la estabilidad del feature en cada etapa.
* Cuando el despliegue involucre la habilitación de funcionalidades en nuevos países o regiones de operación de MERU, el rollout deberá realizarse de forma incremental por país o segmento geográfico, nunca de forma simultánea en todos los mercados. El orden y calendario de apertura regional deberá ser definido previamente por el equipo de producto y operaciones, coordinado con el CTO y el Líder Principal de Desarrollo antes de iniciar el despliegue.
* Los incrementos porcentuales de apertura, tanto a nivel de usuarios como a nivel regional, deberán estar condicionados a la ausencia de errores críticos reportados por Sentry y New Relic en la fase anterior. Ante la presencia de errores, el porcentaje de apertura deberá mantenerse congelado hasta la resolución del problema.Se deberá documentar para cada release: la fecha de lanzamiento, los porcentajes de apertura aplicados, los incidentes detectados y las acciones correctivas tomadas.
* Se deberá documentar para cada release: la fecha de lanzamiento, los países o regiones incluidos en cada fase, los porcentajes de apertura aplicados en cada incremento, los incidentes detectados durante el rollout y las acciones correctivas tomadas.
* Ante la detección de un error crítico durante el rollout, el CTO o el Líder Principal de Desarrollo deberá ejecutar el rollback de forma inmediata mediante Statsig, retornando el porcentaje de apertura a cero para todos los segmentos afectados hasta la resolución completa del problema y la autorización expresa para reiniciar el proceso de apertura.

# Gestión de Incidentes de Desarrollo

* **\*Toda incidencia detectada en producción deberá seguir el flujo establecido: soporte especializado → ticket documentado en Jira → equipo de producto y tech → desarrollo y resolución → despliegue bajo procedimiento.\***
* La priorización de incidentes deberá realizarse conforme al catálogo de prioridades vigente de MERU, considerando el impacto financiero, operativo y reputacional.<HACER ANEXO CATALOGO>
* Las incidencias relacionadas con vulnerabilidades de seguridad deberán ser tratadas con la máxima prioridad, independientemente del catálogo general.

# Controles ISO relacionados

|  |  |
| --- | --- |
| **Control (ISO/IEC 27001:2022)** | **Descripción del Control** |
| 5.3 | Segregación de funciones |
| 5.8 | Seguridad de la información en la gestión de proyectos |
| 5.37 | Procedimientos operativos documentados |
| 8.4 | Acceso al código fuente |
| 8.8 | Gestión de vulnerabilidades técnicas |
| 8.9 | Gestión de la configuración |
| 8.15 | Registro de eventos |
| 8.16 | Actividades de seguimiento y monitoreo |
| 8.25 | Ciclo de vida de desarrollo seguro |
| 8.27 | Arquitectura del sistema segura y principios de ingeniería |
| 8.28 | Codificación segura |
| 8.29 | Pruebas de seguridad en desarrollo y aceptación |
| 8.31 | Separación de entornos de desarrollo, prueba y producción |
| 8.32 | Gestión de cambios |
| 8.33 | Información de prueba |

# Documentación Técnica Relacionada<HACER ANEXO>

|  |  |
| --- | --- |
| **Documento** | **Descripción** |
| Diagrama de ambientes tecnológicos (Dev / Staging / Prod) | Representación visual de la separación lógica entre el ambiente de desarrollo local dockerizado, el ambiente de staging con cuentas designadas y el ambiente productivo en AWS, incluyendo los flujos de promoción entre ambientes. |
| Arquitectura DevSecOps de MERUDIAGRAMA | Diagrama del pipeline de integración y despliegue continuo (CI/CD) implementado en GitHub Actions, incluyendo las etapas de ejecución de tests, build de imagen Docker, subida a ECR y despliegue en Fargate. |
| Inventario de entornos y stack tecnológicoEXCEL | Listado detallado de los componentes tecnológicos que conforman cada ambiente: frameworks (Flutter, Node.js, Express, Next.js), bases de datos (PostgreSQL, Redis), servicios AWS (ECR, Fargate, RDS, SQS, SNS, Kafka) y herramientas de monitoreo (Sentry, New Relic). |
| Flujo de despliegue y gestión de releases | Documento que describe el proceso end-to-end de un despliegue a producción, desde la generación del pull request, la revisión y aprobación por el CTO o Líder Principal, la ejecución del pipeline en GitHub Actions, hasta el rollout progresivo mediante Statsig. |
| Procedimiento de pruebas funcionales y smoke testsDOCUMENTO USAR PLANTILLA | Descripción del proceso de validación previo a cada despliegue, incluyendo las cuentas designadas utilizadas para pruebas, los criterios de aceptación y los responsables de la validación (CTO, Líder Principal, Chief of Staff, Gerencia). |
| Procedimiento de rollout progresivo (Statsig) | Documento que describe la estrategia de lanzamiento gradual mediante Statsig, los porcentajes de apertura aplicados, los grupos de usuarios (beta testers internos y usuarios generales), los criterios de avance y los procedimientos de rollback ante fallas. |

|  |  |
| --- | --- |
| Catálogo de prioridades de incidentes | Listado de criterios y niveles de prioridad utilizados por MERU para la atención y resolución de incidencias detectadas en producción, incluyendo los tiempos de respuesta esperados según el impacto. |
| Evidencia de herramientas de seguridad en el pipeline (GitHub Actions) CAPTURAS | Capturas o reportes del análisis de seguridad ejecutado automáticamente en cada subida de código mediante GitHub Actions, incluyendo los resultados de code quality, security checks y warnings identificados. |
| Evidencia de monitoreo en producción (Sentry / New Relic) | Capturas o reportes que demuestren el uso activo de Sentry para la detección de errores en tiempo real y New Relic para el monitoreo de rendimiento y disponibilidad de los servicios en producción. |
| Evidencia de control de acceso a despliegues (GitHub Actions - Roles) | Capturas que demuestren la restricción de permisos en el repositorio GitHub, evidenciando que únicamente el CTO y el Líder Principal de Desarrollo están autorizados para ejecutar workflows de despliegue a producción. |
| Registro de deploys y releases ejecutados | Historial trazable de los despliegues realizados en producción, incluyendo fecha, responsable, versión desplegada, resultado del pipeline y porcentajes de apertura del rollout progresivo. |

# Registros Asociados <CREAR GOOGLE SHEETS FORMULARIO PARA REGISTROS>

|  |  |
| --- | --- |
| **Registro / EvidenciaDescripción** | **Registro / EvidenciaDescripción** |
| Registro de despliegues a producción | Historial de cada despliegue ejecutado en producción, incluyendo fecha, responsable autorizado (CTO o Líder Principal), versión desplegada, resultado del pipeline de GitHub Actions y estado final del rollout. |
| Registro de aprobaciones de pull requests | Evidencia de las revisiones y aprobaciones de código realizadas por el líder técnico autorizado previo a la integración de cambios en la rama principal del repositorio, incluyendo comentarios, observaciones y fecha de aprobación. |
| Registro de ejecución del pipeline CI/CD | Logs generados automáticamente por GitHub Actions en cada ejecución del pipeline, incluyendo resultados de la ejecución de test cases unitarios, proceso de build de imagen Docker, subida al ECR de AWS y estado del despliegue en Fargate. |
| Registro de gestión de incidentes con partners | Documentación de los cambios de configuración o integración requeridos por partners externos, incluyendo la notificación recibida, el análisis técnico realizado, el desarrollo ejecutado y la fecha de despliegue de la solución. |
| Registro de revisiones periódicas del proceso de separación de ambientes | Evidencia de las revisiones realizadas por el Responsable SGSI de Remotepay Solutions S.R.L. (Bolivia) sobre el cumplimiento de los controles de separación de ambientes, incluyendo hallazgos, observaciones y acciones correctivas. |

|  |  |
| --- | --- |
| Registro de resultados de pruebas funcionales y smoke tests | Evidencia de las pruebas realizadas con cuentas designadas previas a cada despliegue a producción, incluyendo los casos de prueba ejecutados, resultados obtenidos, usuarios participantes y fecha de validación. |
| Registro de rollout progresivo (Statsig) | Historial de los porcentajes de apertura aplicados durante cada lanzamiento, incluyendo los incrementos realizados, los eventos detectados durante el proceso, los rollbacks ejecutados y las decisiones tomadas para avanzar o revertir. |
| Registro de incidentes de desarrollo y producción | Documentación de las incidencias detectadas en producción, incluyendo descripción del problema, canal de detección (Sentry, New Relic, soporte), nivel de prioridad asignado conforme al catálogo de prioridades, acciones correctivas tomadas y fecha de resolución. |
| Registro de alertas y errores detectados por Sentry | Reporte de errores capturados en tiempo real post-despliegue, incluyendo tipo de error, frecuencia, ambiente afectado, estado de resolución y versión de código involucrada. |
| Registro de monitoreo de rendimiento (New Relic) | Reportes periódicos del comportamiento de los servicios en producción, incluyendo métricas de disponibilidad, latencia, errores detectados y comportamientos anómalos identificados. |
| Registro de análisis de seguridad del pipeline (GitHub Actions Security Check) | Evidencia de los resultados del análisis de seguridad automatizado ejecutado en cada subida de código, incluyendo warnings identificados, severidad, estado de resolución y responsable. |
| Registro de control de versiones de backend y frontend | Historial de versiones desplegadas tanto en los servicios backend como en las aplicaciones móviles publicadas en los marketplaces (Android e iOS), incluyendo número de versión, fecha de publicación y país o segmento de apertura. |
| Registro de accesos autorizados a despliegues en producción | Evidencia de que únicamente el CTO y el Líder Principal de Desarrollo han ejecutado despliegues a producción, incluyendo logs de actividad en GitHub Actions y AWS con usuario, fecha, hora y acción realizada. |

# 10. **Anexos**

**Anexo A – Diagrama de Separación de Ambientes**

**Anexo B – Arquitectura DevSecOps**

**Anexo C – Flujo SDLC Seguro**

**Anexo D – Matriz de Accesos por Ambiente**

**Anexo E – Checklist de Liberación a Producción**

**Anexo F – Matriz de Controles OWASP Top 10**

|  |
| --- |
| **Documento** |
| Diagrama de ambientes tecnológicos (Dev / Staging / Prod) |
| Arquitectura DevSecOps de MERUDIAGRAMA |
| Inventario de entornos y stack tecnológicoEXCEL <ANEXO> |
| Flujo de despliegue y gestión de releases |
| Procedimiento de pruebas funcionales y smoke testsDOCUMENTO USAR PLANTILLA |

# ![](data:image/png;base64...)Anexo A – Diagrama de Separación de Ambientes

# ![](data:image/png;base64...)Anexo B – Arquitectura DevSecOps

# ![](data:image/png;base64...)Anexo C – Flujo SDLC Seguro

# Anexo C – Matriz de Accesos por Ambiente

# MATRIZ C.1 – Roles vs Ambientes

**Leyenda**

|  |  |
| --- | --- |
| **Símbolo** | **Significado** |
| ✔ | Acceso autorizado |
| ◐ | Acceso restringido / controlado |
| ✖ | Sin acceso |

|  |  |  |  |
| --- | --- | --- | --- |
| **Rol** | **Ambiente Desarrollo** | **Ambiente Staging / Pruebas** | **Ambiente Producción** |
| CTO – MERU Internacional | ✔ Lectura / Supervisión | ✔ Ejecución de smoke tests | ✔ Autorizado para disparar deploy |
| Líder Principal de Desarrollo | ✔ Desarrollo y revisión | ✔ Ejecución de smoke tests | ✔ Autorizado para disparar deploy |
| Equipo de Desarrollo Backend | ✔ Desarrollo local (Docker) | ✖ Sin acceso directo | ✖ Sin acceso |
| Equipo de Desarrollo Frontend | ✔ Desarrollo local (Docker) | ✖ Sin acceso directo | ✖ Sin acceso |
| Chief of Staff / Gerencia | ✖ Sin acceso | ✔ Pruebas con cuentas designadas | ✖ Sin acceso directo |
| Equipo de Soporte Especializado | ✖ Sin acceso | ✖ Sin acceso | ◐ Consulta / reporte de incidencias |
| Compliance & Seguridad – Remotepay Bolivia | ✖ Sin acceso | ✖ Sin acceso | ◐ Supervisión y auditoría |
| Usuarios Finales MERU | ✖ Sin acceso | ✖ Sin acceso | ◐ Solo vía App Android / iOS / Portal Web |

# MATRIZ C.2 – Roles vs Herramientas y Plataformas

**Leyenda de tipo de acceso**

|  |  |
| --- | --- |
| **Símbolo** | **Descripción** |
| **A** | **Administración** |
| **E** | **Ejecución / Operación** |
| **L** | **Lectura / Consulta** |
| **M** | **Monitoreo** |
| **✖** | **Sin acceso** |

|  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Rol** | **GitHub (Repositorio)** | **GitHub Actions (Pipeline)** | **AWS ECR** | **AWS Fargate** | **AWS RDS** | **Sentry** | **New Relic** | **Statsig** | **Jira** |
| CTO – MERU Internacional | A | E (deploy prod) | E | E | L | M | M | A / E | L |
| Líder Principal de Desarrollo | A | E (deploy prod) | E | E | L | M | M | E | E |
| Equipo de Desarrollo Backend | E (push / PR) | ✖ (no puede disparar deploy a prod) | ✖ | ✖ | ✖ | L | ✖ | ✖ | E |
| Equipo de Desarrollo Frontend | E (push / PR) | ✖ (no puede disparar deploy a prod) | ✖ | ✖ | ✖ | ✖ | ✖ | ✖ | E |
| Chief of Staff / Gerencia | ✖ | ✖ | ✖ | ✖ | ✖ | ✖ | ✖ | L (beta tester) | L |
| Equipo de Soporte Especializado | ✖ | ✖ | ✖ | ✖ | ✖ | M | ✖ | ✖ | E |
| Compliance & Seguridad – Remotepay Bolivia | L (auditoría) | L (auditoría) | ✖ | ✖ | ✖ | M | M | L | L |
| Usuarios Finales MERU | ✖ | ✖ | ✖ | ✖ | ✖ | ✖ | ✖ | ✖ | ✖ |

# Anexo D – Checklist de Liberación a Producción

# Anexo E – Matriz de Controles OWASP Top 10