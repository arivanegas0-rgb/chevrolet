# Rol de guardias · Gerencia de Ventas

- Página publicada: https://claude.ai/artifact/B1DUdDEofvTiPXvFntKHuo (privada; se comparte desde el menú Compartir).

Página para que Briceida (auxiliar de la Gerencia de Ventas) arme y envíe cada mes el rol de guardias de los asesores. Es independiente de la app de BDC.

- **Rol del mes:** la misma cuadrícula de la hoja (mañana, tarde, Walmart y Multiplaza por día); se escribe el número de cada asesor. Días cerrados y de medio día.
- **Llenar vacíos:** reparte de forma pareja (menos guardias primero, un turno por día, respeta vacaciones y máximo 6 días seguidos).
- **Revisión:** choques de horario, doble turno, guardias en vacaciones, más de 6 días seguidos, conteo por asesor y descansos.
- **Enviar:** PDF e imagen con el formato de la hoja original, Excel, mensaje para el grupo y mensaje individual por asesor (WhatsApp si tiene número).
- **Diseño y personalización:** editor visual con vista previa en tiempo real, separado de las guardias (solo cambia la presentación):
  - Formato de una casilla, varias (Ctrl/Shift), una fila, una columna o zonas completas: fondo y texto (selector y HEX), tipografía, tamaño, negritas, cursivas, subrayado, alineación, bordes, alto de filas y ancho de columnas.
  - Elementos: imágenes PNG/JPG/WEBP/SVG (con transparencia), logotipo, emojis, formas, stickers y cuadros de texto; arrastrar, redimensionar, rotar, duplicar, eliminar, orden, bloqueo, opacidad y colocación dentro de una casilla o día.
  - Fechas especiales: decoración, color, anotación e imagen por día, sin cambiar si el día es cerrado o medio día.
  - Documento: tamaño carta, A4 u oficio, orientación, márgenes, fondo (color o imagen), título y subtítulo ({MES} {AÑO}), posición y visibilidad de las tablas de asesores, horarios y notas.
  - Plantillas: Original, Corporativa Chevrolet, Minimalista, Navidad, Año Nuevo y En blanco; plantillas propias para crear, renombrar, duplicar, actualizar, eliminar y aplicar a cualquier mes. Cada mes tiene su propio diseño.
  - Zoom, guías de alineación, deshacer y rehacer, vista previa, restaurar diseño original y guardado automático.
  - Exportación: PDF alta calidad, PNG alta resolución y PDF para imprimir (300 ppp), con la misma composición de la vista previa. La pestaña Enviar usa el mismo diseño.
- **Personal y horarios:** lista numerada por mes, teléfonos, vacaciones, horarios por sede y nota al pie.
- **Directorio:** los 14 asesores con nombre completo y WhatsApp vienen en el código; los teléfonos vacíos se completan solos una vez por mes, y en Personal hay «Agregar del directorio» para quien no esté en la lista.
- **Respaldo y archivos:** estado real del guardado, descargar y restaurar un respaldo (.json con guardias, diseños y plantillas), espacio usado por las imágenes y apariencia.
- **Meses:** selector con flechas que incluye todo 2027; al elegir un mes que no existe se crea con los asesores del mes anterior (el 1 de enero queda cerrado).

### Interfaz (Liquid Glass)
Paleta solo de azules y blanco (#B8E0FF, #D9EFFF, #EAF6FF, #0088FF, #0066D9, #003FAD, #10264D). Fondo líquido fijo en SVG/CSS, componentes de cristal (desenfoque 16–28 px), menú lateral plegable, encabezado con estado de guardado, campana (errores y avisos) e Imprimir/Exportar, cinco indicadores calculados de los datos reales, semanas en contenedores de cristal con el día de hoy en cápsula, filas con íconos (mañana, tarde, Walmart, Multiplaza) y panel de asesores plegable con búsqueda, orden, resaltado y distribución. Modo «Cristal ligero» con menos desenfoque; respeta movimiento y transparencia reducidos del sistema. La apariencia de la app es independiente del diseño del documento.

Diciembre 2026 viene cargado de la hoja «ROL DE GUARDIAS DICIEMBRE 2026».

Los datos de guardias, el diseño de cada mes (`diseno-AAAA-MM`) y las plantillas (`plantillas`) se guardan en documentos separados; las imágenes van al almacén de archivos de la página. Todo en el espacio privado de la cuenta de quien la usa (debe estar invitada como Editor) y se sincronizan entre computadora y celular.

Publicar una versión nueva: `python3 publicar.py salida.html` y publicar ese archivo en la misma URL con las capacidades `db`, `user`, `downloads` y `assets`.
