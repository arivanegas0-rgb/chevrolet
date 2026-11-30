# BDC Ventas · app de la Gerencia BDC

Aplicación web de una sola página (`index.html`) para optimizar los procesos de la Gerencia de BDC Ventas.
Se abre en el navegador (doble clic al archivo o publicada como página); requiere internet solo para leer y escribir Excel.

## Módulos

| Pestaña | Qué resuelve |
|---|---|
| Hoy | Pendientes del día: leads esperando contacto (semáforo 20/60/90 min), sin asesor, no contactados sin plantilla, contactados sin alta en CRM, citas de mañana, no vendidos en ventana y checklist diario. |
| Leads | Sustituye el Excel de asignaciones: captura con hora, detección de duplicados por teléfono, sugerencia de asesor, importación del Excel actual y exportación por mes. |
| Reparto y equipo | Sistema de repartición de leads (unificación de duplicados vigentes, descartados/caducados a asesora digital, turno por carga) y cumplimiento diario de funciones del asesor digital. |
| Citas | Agenda, confirmación y listado de citas del día siguiente por correo (Estándar 4.1.3). |
| No vendidos | Fresh-up sin crédito ni anticipo: guía de una razón 24 h y ventana de contacto del día hábil 4 al 10 (SCNV). |
| Plantillas y guion | Plantillas de seguimiento con variables, envío por WhatsApp y guion telefónico interactivo EOD 4.1-GTI (escucha activa, TED, SPIN). |
| Análisis y PDF | Análisis de seguimientos por mes y asesor, calidad de datos, referencias de la industria y reporte PDF. |
| Responsabilidades | Funciones de la Gerencia BDC (diario, semanal, mensual), Estándar 4.1 con puntaje y conversión de leads reactivos 2.5 %. |

## Datos

- Se guardan solo en el navegador donde se usa (localStorage). Descargar un respaldo semanal en **Ajustes**.
- No subir a este repositorio archivos con datos de clientes (Excel de asignaciones, respaldos JSON).
- Días hábiles: lunes a viernes sin festivos oficiales (LFT art. 74).
