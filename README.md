<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0D1117,50:0077B6,100:00D4A8&height=220&section=header&text=NOVALINK%20COMERCIAL&fontSize=42&fontColor=FFFFFF&animation=fadeIn&fontAlignY=38&desc=Red%20empresarial%20multisede%20%7C%20Santo%20Domingo%20%E2%80%A2%20Santiago%20%E2%80%A2%20La%20Romana&descSize=16&descAlignY=60" alt="NovaLink Comercial"/>

![ITLA](https://img.shields.io/badge/ITLA-ENSA-0077B6?style=for-the-badge)
![Curso](https://img.shields.io/badge/TI--203-Conmutaci%C3%B3n%20y%20Enrutamiento-00A884?style=for-the-badge)
![Equipo](https://img.shields.io/badge/Equipo-6-6C63FF?style=for-the-badge)
![Plataforma](https://img.shields.io/badge/Laboratorio-PNETLab-222222?style=for-the-badge)

**Proyecto Final ENSA · TI-203 · 2026-C3**  
**Profesor:** Onel Luis Pelegrino  
**Equipo académico:** LUNES-1-RODRIGO

</div>

---

## 🎯 Descripción del proyecto

Diseño, documentación e implementación parcial de una red empresarial multisede para **NovaLink Comercial, S.R.L.**, empresa simulada dominicana dedicada a la comercialización de equipos tecnológicos, accesorios, comercio electrónico y atención al cliente.

La arquitectura contempla una sede central en Santo Domingo (HQ) y sucursales en Santiago y La Romana. El laboratorio se desarrolla en PNETLab y documenta tecnologías de switching, routing, redundancia, conectividad WAN y seguridad.

> **Estado y alcance:** la documentación diferencia entre elementos probados, configurados/reportados, evidencia parcial, pendientes e incidencias. La existencia de una configuración o de un archivo de laboratorio no equivale por sí sola a una prueba funcional integral.

## 🏢 Arquitectura general

| Sede / bloque | Función |
|---|---|
| Santo Domingo (HQ) | Núcleo, distribución, acceso y servicios corporativos |
| Santiago | Sucursal con enrutamiento y segmentación departamental |
| La Romana | Sucursal con acceso y subinterfaces |
| ISP simulado | Salida externa de laboratorio y pruebas de publicación web |

## 🧩 Tecnologías contempladas

- VLAN y segmentación por departamentos
- VTP, STP y EtherChannel
- HSRP para redundancia de gateway
- OSPFv2 multiárea
- GRE protegido mediante IPsec
- NAT/PAT y publicación de servicio web
- DHCP y servicios de infraestructura
- ACL, SSH y controles de seguridad
- Automatización Python mediante SSH

## 👥 Equipo de trabajo

| Integrante | Matrícula | Área / responsabilidad declarada |
|---|---:|---|
| Taer Calderon | 2024-0969 | Soporte y pruebas |
| Yeider Poche Rosario | 2025-2239 | Servicios y operaciones |
| Wellington Mieses | 2025-2712 | WAN y enrutamiento |
| Rodrigo Araujo Suazo | 20252119 | Scrum Master e integración |
| Anderson Garcia Mercedes | 20252187 | Arquitectura y documentación |

## 📁 Estructura del repositorio

| Carpeta | Contenido |
|---|---|
| [configs/](configs/) | Configuraciones disponibles y fragmentos por dispositivo |
| [running-configs/](running-configs/) | Respaldos completos de configuraciones cuando están disponibles |
| [comandos/](comandos/) | Comandos de configuración, verificación y pruebas |
| [capturas/](capturas/) | Evidencias visuales organizadas por tema |
| [img/topologia/](img/topologia/) | Diagramas e imágenes de la topología |
| [docs/](docs/) | Informes, arquitectura, direccionamiento y documentación técnica |
| [docs/sprints/](docs/sprints/) | Entregables de los sprints y documentos de gestión |
| [laboratorio/](laboratorio/) | Exportaciones PNETLab y archivos del laboratorio |
| [automatizacion/](automatizacion/) | Código Python y documentación de automatización |

## 📚 Documentos principales

- Informe ejecutivo y documentación técnica de NovaLink.
- Documentación Scrum y backlog del equipo.
- Documentación empresarial.
- Cotización académica con ITBIS.
- Informe de evidencias de automatización.
- Bitácora de avance individual.
- Informes de avance y pendientes.

Los documentos se incorporarán en sus formatos originales y se acompañarán de índices técnicos para facilitar su revisión.

## 🧪 Evidencias y estado conocido al 06-12-2026

| Elemento | Estado documentado |
|---|---|
| DHCP en HQ | Asignaciones verificadas en hosts de prueba |
| PAT de HQ | Evidencia positiva reportada |
| NAT estática del servidor web | TCP/80 desde ISP-R1 comprobado; Telnet: Open |
| Automatización SSH | Ejecución y respaldo TXT acreditados para R1-CORE |
| Santiago hacia 8.8.8.8 | Incidencia pendiente de cierre |
| Persistencia/restauración del contenedor | Pendiente de verificación |
| Reimportación del ZIP PNETLab | Pendiente de verificación |
| IPv6 y pruebas integrales | Pendientes de completar o validar |
| Configuraciones de todos los dispositivos | No se declara auditoría integral de todas las running-config |

## 🔐 Seguridad del repositorio

- No publicar contraseñas, claves privadas, tokens, archivos de licencia ni credenciales.
- Los respaldos compartidos deben estar sanitizados.
- Las configuraciones parciales deben identificarse como parciales.
- Cada prueba debe incluir dispositivo, comando, resultado y evidencia.
- Los colaboradores deben utilizar commits descriptivos y evitar sobrescribir evidencias de otros integrantes.

## 🤝 Colaboración

Repositorio de trabajo del Equipo 6. Los integrantes autorizados pueden aportar configuraciones, evidencias y documentación. Se recomienda que cada cambio tenga un mensaje de commit claro y que las modificaciones importantes sean revisadas por otro integrante.

---

<div align="center">

**Instituto Tecnológico de Las Américas (ITLA)**  
Centro de Excelencia de Redes y Seguridad  
**Conmutación y Enrutamiento (TI-203) · Equipo 6**

</div>
