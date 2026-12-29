# BDC Ventas · app de la Gerencia BDC

Aplicación web de una sola página (`index.html`) para optimizar los procesos de la Gerencia de BDC Ventas.

- Página publicada: https://claude.ai/artifact/9KKXJKszpM14pND9XQMkMK (privada; se comparte desde el menú Compartir).
- También funciona abriendo `index.html` en el navegador. Requiere internet para Excel y PDF.

## Publicar una versión nueva

`python3 publicar.py salida.html` genera la página sin `<!doctype>/<html>/<head>/<body>` (el visor los agrega) y se publica en la misma URL con las capacidades `db`, `user` y `downloads`.

## Módulos

| Pestaña | Qué resuelve |
|---|---|
| Hoy | Pendientes del día: leads esperando contacto (semáforo 20/60/90 min), sin asesor, no contactados sin plantilla, contactados sin alta en CRM, citas de mañana, no vendidos en ventana y checklist diario. |
| Leads | Sustituye el Excel de asignaciones: captura con hora, detección de duplicados por teléfono, sugerencia de asesor, importación del Excel actual y exportación por mes. |
| Reparto y equipo | Sistema de repartición de leads (unificación de duplicados vigentes, descartados/caducados a asesora digital, turno por carga) y cumplimiento diario de funciones del asesor digital. |
| Citas | Agenda, confirmación y listado de citas del día siguiente por correo (Estándar 4.1.3). |
| No vendidos | Fresh-up sin crédito ni anticipo: guía de una razón 24 h y ventana de contacto del día hábil 4 al 10 (SCNV). |
| Rol de guardias | Calendario mensual de guardias (agencia mañana y tarde, módulos Walmart y Multiplaza), conflictos de horario, guardias por asesor, vacaciones y edición por día. El reparto de leads de piso asigna a quien está de guardia en la agencia en ese horario. Diciembre 2026 viene cargado. |
| WhatsApp | Medición con chats exportados de WhatsApp Business (.txt o .zip): primera respuesta, respuestas en menos de 90 min en horario de atención, si el cliente contestó, seguimientos en la primera semana, días entre seguimientos y clientes esperando respuesta. Solo guarda tiempos, no el texto. |
| Plantillas y guion | Plantillas de seguimiento con variables, envío por WhatsApp y guion telefónico interactivo EOD 4.1-GTI (escucha activa, TED, SPIN). |
| Análisis y PDF | Análisis de seguimientos por mes y asesor, calidad de datos, referencias de la industria y reporte PDF. |
| Responsabilidades | Funciones de la Gerencia BDC (diario, semanal, mensual), Estándar 4.1 con puntaje y conversión de leads reactivos 2.5 %. |

## Diseño

Paleta blanco, rosa pastel (acciones y sección activa) y amarillo pastel (fondo, avisos y siguientes pasos), con menú lateral agrupado (Día a día, Comunicación, Gestión) y barra de secciones en celular. El color se usa solo para estados.

## Datos

- En la página publicada se guardan en el espacio privado de cada usuaria (`data/users/<id>/`): nadie más los ve, ni el dueño del artefacto, y no se pierden al borrar el navegador. Los leads van en documentos por mes.
- Varios dispositivos con la misma cuenta se sincronizan: al abrir la app o volver a ella se unen los datos de la cuenta y del dispositivo (gana el cambio más reciente de cada registro; los borrados no reviven).
- Si el acceso no permite guardar en la cuenta (enlace público, solo lectura o sin sesión), la app muestra un aviso con el motivo y guarda en el dispositivo; en cuanto hay permiso, sube lo pendiente.
- Para guardar en la cuenta, la persona debe estar invitada por correo como Editor.
- Abierta como archivo local, se guardan solo en ese navegador (localStorage).
- En ambos casos conviene descargar un respaldo semanal en **Ajustes**.
- No subir a este repositorio archivos con datos de clientes (Excel de asignaciones, respaldos JSON).
- Días hábiles: lunes a viernes sin festivos oficiales (LFT art. 74).
