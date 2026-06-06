Proyecto Base de adecuación al

CAPÍTULO XI: REGLAMENTO PARA EMPRESAS DE TECNOLOGÍA FINANCIERA

ASFI

![](data:image/png;base64...)

| ![](data:image/png;base64...) | Remotepay Solutions S.R.L. (Bolivia) |
| --- | --- |

POLÍTICA DE GESTIÓN DE IDENTIDADES, ACCESOS Y PRIVILEGIOS

| **Proyecto:**  Proyecto Base de adecuación al  CAPÍTULO XI: REGLAMENTO PARA EMPRESAS DE TECNOLOGÍA FINANCIERA | **Descripción:**  Implementación de un marco integral de gobierno, gestión de riesgos, ciberseguridad y continuidad operativa, basado en ISO/IEC 27002:2022, para apoyar el cumplimiento del Capítulo XI del Reglamento para Empresas de Tecnología Financiera. | |
| --- | --- | --- |
| **Código: POL-SGSI-006** | **Fecha:**  **16 / 05 /2026** | **Versión**:  1.0 |
| **Responsable:** | Gerencia General  Remotepay Solutions S.R.L. (Bolivia) | |
| **Implementación:** | **SISCOTEC SRL.** | |

**Tabla de contenidos**

| CONTROL DE DOCUMENTACIÓN |
| --- |

**LISTA DE DISTRIBUCIÓN**

| **Aéreas** | **Funcionarios (Puestos)** |
| --- | --- |
| Operaciones | Personal operativo Remotepay Solutions S.R.L. |
| Administración | Personal administrativo |
| Seguridad | Responsable SGSI |
| Terceras Partes | Consultores y proveedores autorizados |
|  |  |

**CONTROL DE CAMBIOS DEL DOCUMENTO**

| **Ver.** | **Fecha** | **Descripción cambios** | **Páginas Afectadas** |
| --- | --- | --- | --- |
| 1.0 | Mayo 2026 | Emisión inicial | Todas |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

**CLASIFICACIÓN DE LA INFORMACIÓN**

| **Confidencial -** Es el más alto nivel de clasificación de la información; el presente documento se encuentra estrictamente limitado para su acceso a un número restringido de personas, que se encuentran detalladas en la lista de Distribución. | **[ ]** |
| --- | --- |
| **Reservada** - Información cuya divulgación debe ser restringida únicamente al personal que la requiere conocer, previa autorización de la Gerencia General de la Compañía. | **[ X ]** |
| **Pública -** Información de uso general que por su contenido o contexto no requiere de protección especial y su distribución pública ha sido permitida a través de canales autorizados por la empresa. | **[ ]** |

**1. Objetivo**

Establecer el modelo de gestión de identidades, roles, privilegios y responsabilidades para el acceso a los sistemas corporativos, plataformas tecnológicas y servicios digitales utilizados por Remotepay Solutions S.R.L. (Bolivia), garantizando que toda identidad digital se encuentre asociada a funciones organizacionales claramente definidas, bajo principios de responsabilidad, trazabilidad y gobierno de accesos.

# 2. ALCANCE

Aplica a:

### Personal de RemotePay Bolivia

* Gerencia General.
* Operadores.
* Administradores.
* Compliance & Seguridad.
* Tesorería.
* Soporte Técnico.
* Contratistas.
* Consultores.
* Terceros autorizados.

### Plataformas y Sistemas

* Google Workspace.
* BackOffice MERU.
* AWS IAM.
* Fireblocks.
* Herramientas de monitoreo.
* Herramientas de soporte.
* Aplicaciones MERU.
* APIs corporativas.

### Usuarios Externos

* Usuarios registrados de MERU.
* Clientes que utilizan la aplicación Android.
* Clientes que utilizan la aplicación iOS.
* Clientes que utilizan el Portal Web.

**3. Definiciones**

| **Términos** | **Descripción** |
| --- | --- |
| IAM | Gestión de Identidades y Accesos. |
| RBAC | Control de Acceso Basado en Roles. |
| PAM | Gestión de Cuentas Privilegiadas. |
| MFA | Autenticación Multifactor. |
| Privilegio | Nivel de acceso otorgado a un usuario. |
| Cuenta Privilegiada | Cuenta con permisos administrativos o elevados. |
| Usuario Corporativo | Personal de RemotePay Bolivia autorizado. |
| Usuario MERU | Cliente que accede a los servicios financieros digitales de MERU. |
| Segregación de Funciones | Separación de responsabilidades para reducir riesgos operativos o fraude. |

**4. Roles y responsabilidades**

| **Rol** | **Responsabilidad** |
| --- | --- |
| Meru | Aprobar accesos críticos, privilegios especiales y excepciones de seguridad. |
| Operadores | Utilizar únicamente los accesos necesarios para la operación autorizada. |
| Administradores - Meru | Gestionar identidades, privilegios y configuraciones administrativas autorizadas. |
| Compliance - Meru  Seguridad -> adm Meru | Supervisar el cumplimiento de controles de acceso, revisiones y auditorías. |
| Tesorería - Meru | Gestionar operaciones financieras autorizadas y accesos relacionados con Fireblocks. |
| Soporte Técnico - (Meru -> Remote Pay ?) | Administrar soporte técnico autorizado y gestión operativa de plataformas asignadas. |

**5. Lineamientos de seguridad**

## 5.1 Gestión de Identidades

Toda identidad digital deberá:

* Estar asociada a una persona identificable.
* Tener un propietario definido.
* Mantener un rol asignado.
* Encontrarse registrada en los inventarios correspondientes.

## 5.2 Clasificación de Roles

Los usuarios serán clasificados según las funciones que desempeñan dentro de la organización. Esta clasificación determinará el nivel de acceso y privilegios que podrán tener sobre los sistemas, aplicaciones y recursos tecnológicos de RemotePay Bolivia y MERU.

| **Rol Organizacional** | **Nivel de Privilegio** |
| --- | --- |
| Gerencia General. | Medio |
| Operaciones y Soporte a Cliente | Medio |
| Tesorería. | Alto |
| Administradores de TI y Seguridad | Alto |
| Compliance y Riesgo | Medio |

[Alto, Medio, Bajo]

**5.3 Modelo de Acceso por Rol**

Los accesos serán asignados conforme al rol organizacional de cada usuario, aplicando el principio de mínimo privilegio. Los permisos sobre Google Workspace, BackOffice MERU, Fireblocks, AWS IAM y demás plataformas corporativas deberán encontrarse previamente autorizados y documentados en la Matriz de Roles y Privilegios vigente.

| **Rol** | **Google Workspace** | **BackOffice MERU** | **Fireblocks** | **AWS IAM** | **Herramientas Soporte** |
| --- | --- | --- | --- | --- | --- |
| Gerencia General. | Sí | Consulta | Consulta | No | Si |
| Operaciones y Soporte a Cliente | Sí | Operación | Consulta | No | Si |
| Tesorería. | Sí | Operación | Si | No | Sí |
| Administradores de TI y Seguridad | Sí | No | No | Si | No |
| Compliance y Riesgo | Sí | Consulta | Consulta | No | Consulta |

## [Si,No] - Respecto el acceso

**[Perfiles] - Consulta,Operación,Administración, Operación financiera,Soporte, Monitoreo**

## 5.4 Gestión de Cuentas Privilegiadas

Las cuentas privilegiadas deberán:

* Mantener responsable asignado.
* Contar con justificación documentada.
* Permanecer registradas en el Inventario de Cuentas Privilegiadas.
* Ser revisadas periódicamente.

## 5.5 Segregación de Funciones

La organización deberá mantener separación entre:

Meru de considerar <<Segregación de Funciones>>

* Operaciones y Tesorería.
* Tesorería y Compliance.
* Administración y Auditoría.
* Soporte y Aprobación de operaciones financieras.

Ningún usuario deberá controlar integralmente un proceso crítico.

## 5.6 Usuarios de la Plataforma MERU

Los usuarios finales de MERU accederán exclusivamente mediante:

* Aplicación Android.
* Aplicación iOS.
* Portal Web.

Se restringe el acceso físico y lógico de los clientes al backoffice de la Plataforma Meru:

* AWS IAM.
* Fireblocks.
* BackOffice MERU.
* Consolas administrativas.

## 5.7 Responsabilidad sobre Identidades

Todo usuario será responsable por:

* El uso adecuado de sus credenciales.
* La protección de los mecanismos de autenticación asignados.
* El cumplimiento de las políticas corporativas relacionadas con acceso y uso aceptable.

**5.8 Lineamientos para el ciclo de vida de las identidades corporativas**

**5.8.1 Solicitud y Alta**

Toda creación de cuentas lógicas en el dominio corporativo de RemotePay Bolivia o infraestructura de AWS/MERU requiere una solicitud formal originada por el Administrador Responsable, validada técnicamente Compliance & Seguridad y autorizada de forma expresa por la Gerencia General. Queda prohibido el auto-aprovisionamiento de accesos.

**5.8.2. Modificaciones de Perfil**

Cuando un colaborador cambie de funciones, área o requiera una modificación en sus niveles de privilegios, se debe aplicar una re-evaluación total de accesos basada en el principio de mínimo privilegio, revocando los roles anteriores antes de asignar los nuevos.

**5.8.3. Revocación Mandatoria (Bajas)**

Ante la desvinculación o cese de la relación laboral o contractual con un usuario, el Administrador Responsable de Recursos Humanos deberá notificar de manera inmediata al responsable de Compliance & Seguridad para que coordine con los responsables de la plataforma MERU el bloqueo y revocación definitiva de la totalidad de sus credenciales lógicas, accesos federados y accesos físicos en u plazo máximo e improrrogable de **24 horas**.

#### 5.9. Lineamiento Para La Revisión Periódica De Accesos Y Cuentas Privilegiadas

**5.9.1. Frecuencia de Control Auditable:** Se establece la obligación de ejecutar auditorías de conciliación de identidades de manera mensual para todas las cuentas con privilegios administrativos o financieros elevados (Google Admin, AWS IAM, Fireblocks, BackOffice MERU) y de forma trimestral para las cuentas de usuarios corporativos estándar.

**5.9.2. Tratamiento de Cuentas Huérfanas**

Si durante las revisiones periódicas se detectan accesos activos pertenecientes a personal desvinculado, cuentas sin justificación operativa vigente o privilegios excesivos no alineados a la matriz de roles, el Responsable del SGSI ordenará su remediación técnica inmediata a través de un Plan de Remediación.

**6. Controles ISO relacionados**

| **Control (ISO 27001 2022)** | **Descripción del Control** |
| --- | --- |
| 5.3 | Segregación de funciones |
| 5.15 | Control de acceso |
| 5.16 | Gestión de identidades |
| 5.17 | Información de autenticación |
| 5.18 | Derechos de acceso |
| 8.2 | Derechos de acceso privilegiado |
| 8.3 | Restricción de acceso a información |
| 8.5 | Autenticación segura |
| 8.15 | Registro de eventos |
| 8.16 | Monitoreo de actividades |
| 5.3 | Segregación de funciones |
| 5.15 | Control de acceso |
|  |  |

**7. Registros asociados**

| **Registro / Evidencia** | **Descripción** |
| --- | --- |
| Matriz de Roles y Privilegios | Registro de roles organizacionales, niveles de privilegio y sistemas autorizados para el personal de RemotePay Bolivia. |
| Inventario de Cuentas Privilegiadas | Inventario de cuentas administrativas o de alto privilegio utilizadas en plataformas corporativas y financieras. |
| Registro de Altas, Modificaciones y Bajas | Registro del ciclo de vida de usuarios y accesos autorizados. |
| Registro de Revisión Periódica de Accesos | Evidencia de las revisiones periódicas realizadas sobre privilegios y accesos asignados. |
| Inventario de Usuarios MERU Bolivia | Registro consolidado de usuarios finales que acceden a los servicios financieros digitales de MERU. |
| Arquitectura IAM | Diagrama oficial del modelo de gestión de identidades y accesos entre RemotePay Bolivia y MERU Internacional. |
|  |  |

**8. Evidencias y controles implementados**

**<<PRIVILEGIADOS ??>> - A consideración**

| **Evidencia** | **Descripción** |
| --- | --- |
| Capturas MFA habilitado | Evidencia de MFA en Google Workspace, BackOffice, AWS o Fireblocks |
| Capturas Google Admin | Configuración de usuarios, grupos y políticas |
| Capturas AWS IAM | Roles, grupos, políticas y MFA aplicado |
| Capturas Fireblocks | Usuarios autorizados, roles y aprobaciones |
| Logs de autenticación | Trazabilidad de ingresos y fallos de acceso |
| Logs de cambios de privilegios | Evidencia de modificación de roles o permisos |
| Evidencia de baja de usuario | Captura o registro de revocación de acceso |
| Evidencia revisión periódica | Acta, checklist o reporte firmado de revisión de accesos |
| Evidencia segregación de funciones | Roles diferenciados entre Operaciones, Compliance, Tesorería y Administración |
| Evidencia de acceso clientes MERU | Capturas o logs que demuestren que clientes solo acceden vía app/web autorizada |

**9. ANEXOS**

### ANEXO A

Arquitectura IAM (RemotePay Bolivia + MERU Internacional)

### ANEXO B

Evidencias técnicas del control de accesos :

* Capturas Google Workspace
* Capturas BackOffice MERU
* Capturas Google Workspace Admin
* Capturas AWS IAM
* Capturas Fireblocks
* Evidencia MFA habilitado
* Evidencia de Logs y Monitoreo
* Evidencia MFA APP Meru

### ANEXO C

Registro de Altas, Modificaciones y Bajas de Usuarios

### ANEXO D

Registro de Revisión Periódica de Accesos

# ANEXO A – Arquitectura IAM (RemotePay Bolivia + MERU Internacional)

**Gestión de Identidades Cloud**

**Roles • Policies • Groups**

![](data:image/png;base64...)

**ANEXO A.1 – Descripción de Elementos del Diagrama IAM**

| **Elemento** | **Descripción** |
| --- | --- |
| Usuarios Corporativos | Personal autorizado de RemotePay Bolivia. |
| Google Workspace | Directorio corporativo e identidad digital principal. |
| MFA Corporativo | Segundo factor obligatorio para accesos corporativos. |
| RBAC | Asignación de accesos según rol y función. |
| PAM | Gestión de cuentas privilegiadas y administrativas. |
| Logs y Auditoría | Registro y trazabilidad de accesos y actividades. |
| Aplicación Android | Canal de acceso de clientes MERU. |
| Aplicación iOS | Canal de acceso de clientes MERU. |
| Portal Web | Canal web de acceso a servicios MERU. |
| APIs MERU | Servicios consumidos por aplicaciones y portal web. |
| BackOffice MERU | Plataforma administrativa y operativa. |
| AWS IAM | Gestión de identidades, roles y permisos cloud. |
| Fireblocks | Plataforma de tesorería y custodia de activos digitales. |
| MFA Operativo | Protección reforzada para accesos críticos. |
| Principio de Cuatro Ojos | Doble aprobación para operaciones sensibles. |
| Ecosistema Cloud | Infraestructura tecnológica utilizada por MERU. |
| Monitoreo y Auditoría | Supervisión continua de eventos y accesos. |
| Bloqueo de Acceso Directo | Impide que clientes accedan a AWS, Fireblocks o BackOffice. |
| Documentación Relacionada | Políticas, procedimientos y registros del SGSI. |

### Controles representados

| **Control** | **Aplicación** |
| --- | --- |
| MFA | Google Workspace, BackOffice, AWS y Fireblocks. |
| RBAC | Asignación de permisos por rol. |
| PAM | Gestión de cuentas privilegiadas. |
| Segregación de Funciones | Separación entre Operaciones, Compliance y Tesorería. |
| Cuatro Ojos | Aprobación dual de operaciones críticas. |
| Logs | Registro de accesos y actividades. |
| Auditoría | Revisión y monitoreo periódico. |

#

#

# ANEXO B – Evidencias Técnicas de Control de Accesos

| **ID** | **Evidencia** | **Descripción** |
| --- | --- | --- |
| B.1.1 | Capturas Google Workspace | Usuarios, grupos, roles administrativos y configuración de acceso. |
| B.1.2 | Capturas BackOffice MERU | Roles operativos y privilegios asignados a usuarios autorizados. |
| B.1.3 | Capturas Google Workspace Admin | Evidencia de cuentas administrativas y privilegios asignados. |
| B.1.4 | Capturas AWS IAM | Evidencia de roles, grupos y cuentas privilegiadas cloud. |
| B.1.5 | Capturas Fireblocks | Usuarios autorizados, roles de tesorería y aprobadores. |
| B.1.6 | Evidencia MFA habilitado | MFA aplicado sobre cuentas privilegiadas. |
| B.1.7 | Evidencia de Logs y Monitoreo | Capturas o reportes que demuestren trazabilidad y auditoría de accesos. |
| B.1.8 | Evidencia MFA APP Meru | Capturas o reportes que demuestren el uso de Múltiples Factores de Autenticación en las aplicaciones moviles de la plataforma MERU |

**<<B.1.1 - Fotografía>>**

**<<B.1.2 - Fotografía>>**

**<<B.1.3 - Fotografía>>**

**<<B.1.4 - Fotografía>>**

**<<B.1.5 - Fotografía>>**

**<<B.1.6 - Fotografía>>**

**<<B.1.7 - Fotografía>>**

**<<B.1.8 - Fotografía>>**

**![](data:image/jpeg;base64...)![](data:image/jpeg;base64...)![](data:image/jpeg;base64...)![](data:image/jpeg;base64...)![](data:image/jpeg;base64...)**

<<D.1.1 - Fotografía>>

### ANEXO C

Registro de Altas, Modificaciones y Bajas de Usuarios

# C.1 FORMULARIO DE ALTA DE USUARIO

### Información del Usuario

| **Campo** | **Información** |
| --- | --- |
| Fecha Solicitud |  |
| Nombre Completo |  |
| Cargo |  |
| Área |  |
| Correo Corporativo |  |
| Tipo de Usuario |  |
| Fecha de Ingreso |  |

### Accesos Solicitados

| **Plataforma** | **Requiere** |
| --- | --- |
| Google Workspace | ☐ |
| BackOffice MERU | ☐ |
| Fireblocks | ☐ |
| AWS IAM | ☐ |
| Herramienta Monitoreo / SIEM | ☐ |
| Herramienta Soporte | ☐ |
| VPN Corporativa | ☐ |

### Asignación

| **Campo** | **Información** |
| --- | --- |
| Rol Asignado |  |
| Nivel de Privilegio | ☐ Bajo ☐ Medio ☐ Alto |
| MFA Requerido | ☐ Sí ☐ No |
| Justificación |  |

### Aprobaciones

| **Responsable** | **Nombre / Firma** |
| --- | --- |
| Gerencia General |  |
| Administrador Responsable - MERU |  |
| Compliance & Seguridad (si aplica) |  |

# C.2 FORMULARIO DE MODIFICACIÓN DE ACCESOS

### Información del Usuario

| **Campo** | **Información** |
| --- | --- |
| Fecha Solicitud |  |
| Nombre Completo |  |
| Cargo Actual |  |
| Área |  |
| Correo Corporativo |  |

### Modificación Solicitada

| **Tipo de Cambio** | **Aplica** |
| --- | --- |
| Cambio de Cargo | ☐ |
| Cambio de Área | ☐ |
| Cambio de Rol | ☐ |
| Cambio de Privilegios | ☐ |
| Cambio de Plataforma | ☐ |

### Detalle

| **Campo** | **Información** |
| --- | --- |
| Acceso Actual |  |
| Acceso Solicitado |  |
| Motivo del Cambio |  |

### Aprobaciones

| **Responsable** | **Nombre / Firma** |
| --- | --- |
| Gerencia General |  |
| Administrador Responsable |  |
| Compliance & Seguridad (si aplica) |  |

# C.3 FORMULARIO DE BAJA DE USUARIO

### Información del Usuario

| **Campo** | **Información** |
| --- | --- |
| Fecha Notificación |  |
| Nombre Completo |  |
| Cargo |  |
| Área |  |
| Correo Corporativo |  |
| Fecha de Baja Laboral |  |

### Accesos a Revocar (Seguridad )

| **Plataforma** | **Revocado** |
| --- | --- |
| Google Workspace | ☐ |
| BackOffice MERU | ☐ |
| Fireblocks | ☐ |
| AWS IAM | ☐ |
| Herramienta Monitoreo / SIEM | ☐ |
| Herramienta Soporte | ☐ |
| VPN Corporativa | ☐ |

### Verificación de Cierre (Seguros)

| **Actividad** | **Completado** |
| --- | --- |
| Cuenta deshabilitada | ☐ |
| MFA revocado | ☐ |
| Privilegios eliminados | ☐ |
| Inventarios actualizados | ☐ |
| Evidencias archivadas | ☐ |

### Control de Cumplimiento

| **Campo** | **Información** |
| --- | --- |
| Fecha de revocación efectiva |  |
| Tiempo transcurrido |  |
| Cumple plazo máximo de 24 horas | ☐ Sí ☐ No |

### Aprobaciones

| **Responsable** | **Nombre / Firma** |
| --- | --- |
| Gerencia General |  |
| Administrador Responsable |  |
| Compliance & Seguridad (si aplica) |  |

# ANEXO E

# REGISTRO DE REVISIÓN PERIÓDICA DE ACCESOS

## Objetivo

Documentar la revisión periódica de accesos asignados a usuarios corporativos, cuentas privilegiadas y plataformas críticas utilizadas por RemotePay Bolivia y MERU, verificando que los permisos continúan siendo válidos, necesarios y acordes a las funciones asignadas.

# E.1 Información General de la Revisión

| **Campo** | **Información** |
| --- | --- |
| Código de Revisión |  |
| Fecha de Revisión |  |
| Período Evaluado |  |
| Tipo de Revisión | ☐ Mensual ☐ Trimestral ☐ Extraordinaria |
| Responsable de la Revisión |  |
| Área Revisada |  |
| Observaciones Generales |  |

# E.2 Matriz de Revisión de Accesos

| **Usuario** | **Cargo / Rol** | **Sistema** | **Nivel de Privilegio** | **Acceso Justificado** | **Resultado** |
| --- | --- | --- | --- | --- | --- |
|  |  | Google Workspace |  | ☐ Sí ☐ No | ☐ Conforme ☐ Observado ☐ Revocar |
|  |  | BackOffice MERU |  | ☐ Sí ☐ No | ☐ Conforme ☐ Observado ☐ Revocar |
|  |  | Fireblocks |  | ☐ Sí ☐ No | ☐ Conforme ☐ Observado ☐ Revocar |
|  |  | AWS IAM |  | ☐ Sí ☐ No | ☐ Conforme ☐ Observado ☐ Revocar |
|  |  | Herramienta Monitoreo / SIEM |  | ☐ Sí ☐ No | ☐ Conforme ☐ Observado ☐ Revocar |
|  |  | Herramienta Soporte |  | ☐ Sí ☐ No | ☐ Conforme ☐ Observado ☐ Revocar |

# Hallazgos Identificados

| **N°** | **Hallazgo** | **Riesgo** | **Acción Requerida** | **Responsable** | **Fecha Compromiso** |
| --- | --- | --- | --- | --- | --- |
| 1 |  |  |  |  |  |
| 2 |  |  |  |  |  |
| 3 |  |  |  |  |  |

# E.3 Accesos Observados o Huérfanos

*(Usuarios sin función vigente, accesos no utilizados, privilegios excesivos o cuentas no justificadas)*

| **Usuario / Cuenta** | **Sistema** | **Hallazgo** | **Acción Correctiva** |
| --- | --- | --- | --- |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

# E.4 Plan de Remediación

| **Acción** | **Responsable** | **Fecha Límite** | **Estado** |
| --- | --- | --- | --- |
| Revocar acceso |  |  | ☐ Pendiente ☐ Ejecutado |
| Reducir privilegios |  |  | ☐ Pendiente ☐ Ejecutado |
| Actualizar rol |  |  | ☐ Pendiente ☐ Ejecutado |
| Eliminar cuenta huérfana |  |  | ☐ Pendiente ☐ Ejecutado |
| Actualizar inventarios |  |  | ☐ Pendiente ☐ Ejecutado |

## E.5 Validación de Compliance & Seguridad

| **Campo** | **Información** |
| --- | --- |
| Nombre |  |
| Cargo | Compliance & Seguridad |
| Resultado de la Revisión | ☐ Conforme ☐ Requiere Acciones Correctivas |
| Observaciones |  |
| Fecha |  |
| Firma |  |

# E. 6 Frecuencia de Revisión

| **Tipo de Acceso** | **Frecuencia** |
| --- | --- |
| Google Workspace | Trimestral |
| BackOffice MERU | Trimestral |
| Usuarios MERU | Trimestral |
| AWS IAM | Mensual |
| Fireblocks | Mensual |
| Cuentas Privilegiadas | Mensual |
| Revisiones Extraordinarias | Ante cambios organizacionales o incidentes |