# Documentación de NovaLink

## Arquitectura
La red representa una empresa multisede con HQ en Santo Domingo y sucursales en Santiago y La Romana. En HQ se documentan R1-CORE, R2, SWM1/SWM2, switches de acceso y servicios. Santiago utiliza router y switches de distribución/acceso; La Romana utiliza router y subinterfaces. El ISP es simulado.

## Tecnologías
VLAN, VTP, EtherChannel, STP, HSRP, OSPFv2 multiárea, GRE/IPsec, NAT/PAT, DHCP, ACL y automatización SSH.

## Estado
Implementación parcial. El informe ejecutivo señala DHCP/PAT en HQ, NAT estática del servidor web con conexión TCP/80 probada desde ISP-R1 y automatización SSH acreditada para R1-CORE. Persisten incidencias y validaciones pendientes. Consultar estado-y-pendientes.md y pruebas.md.
