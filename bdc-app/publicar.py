"""Genera la versión para publicar como artefacto de claude.ai.

El visor de artefactos agrega su propio <!doctype>, <html>, <head> y <body>,
así que aquí se quitan esas etiquetas y queda solo el contenido de la página.
Uso:  python3 publicar.py <salida.html>
"""
import re, sys
src = open(__file__.replace('publicar.py', 'index.html'), encoding='utf-8').read()
out = re.sub(r'<!doctype html>\s*<html[^>]*>\s*<head>\s*<meta charset="utf-8">\s*<meta name="viewport"[^>]*>\s*', '', src, flags=re.I)
out = out.replace('</head>\n<body>\n', '\n', 1)
out = re.sub(r'\s*</body>\s*</html>\s*$', '\n', out)
assert out.lstrip().startswith('<title>') and '<body' not in out and '</html>' not in out
open(sys.argv[1], 'w', encoding='utf-8').write(out)
print('ok', len(out))
