# ClipperOS · Web informativa

Sitio estático de documentación del proyecto privado ClipperOS y de su piloto de consulta en Sandbox. El panel operativo y el código de la plataforma permanecen en un repositorio independiente; este sitio no ofrece registro, conexión a cuentas ni publicación de vídeos.

- **Estado:** integración experimental de solo lectura; no habilita el acceso real a TikTok y no constituye una aprobación por TikTok.
- **Sitio:** [Abrir web informativa](https://iagorobo24-hub.github.io/clipperos-website/) (publicación estática con GitHub Pages).
- **Páginas:** [Inicio](index.html), [Condiciones](terms.html) y [Privacidad](privacy.html).
- **Tecnología:** HTML, CSS y un icono SVG locales. Sin backend, JavaScript, analítica, credenciales ni datos de cuentas.

## Previsualización local

Clona el repositorio y abre `index.html` en un navegador. No se requiere instalar dependencias ni configurar claves. Si prefieres usar un servidor local:

```bash
python -m http.server 8000 --bind 127.0.0.1
```

Abre `http://127.0.0.1:8000`. Detén el servidor con Ctrl+C. La vista local no interactúa con ninguna cuenta.

## Verificación

```bash
python scripts/check_site.py
```

La comprobación offline valida los tres documentos, títulos, idioma, navegación, enlaces internos y fragmentos, recursos locales, alternativas de imágenes, ausencia de scripts/formularios y las declaraciones de privacidad del documento (robots, referrer y CSP). No sustituye una auditoría de accesibilidad completa, jurídica o de seguridad del navegador, ni verifica servicios externos.

## Alcance de las contribuciones

Las mejoras de presentación y documentación se revisan de manera independiente de cualquier cambio en la integración operativa. Mantén las declaraciones informativas del piloto y evita introducir datos reales, dependencias remotas o llamadas a plataformas. No publiques términos ni políticas nuevas por tu cuenta.

El sitio conserva `noindex, nofollow`: su finalidad es informativa, no captar usuarios. No se ha añadido una licencia de distribución nueva a este repositorio.
