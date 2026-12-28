# Sa2web Guía de inicio rápido y práctica · Segunda edición

Empiece por la [introducción](index.qmd). Acompañe a un equipo de soporte que configura el acceso al sistema de pedidos, compara permisos, revisa sesiones y automatiza consultas.

## Consulta de pedidos

Abra la [página de prácticas](labs/orders.html) y busque A100, B200 y Z999. Los datos son ficticios. Al actualizar la página se borra el borrador. Para grabar acciones o usar agentes, aloje la página en un sitio de prueba accesible desde la instancia del navegador.

## Guía de lectura

| Parte | Capítulos | Ejercicios y referencias |
|---|---|---|
| Despliegue y acceso a aplicaciones | 1–7 | [Instalar Sa2web y registrar la licencia](chapters/01-install-deploy.qmd) · [Conectar Keeper y activar la navegación en la nube](chapters/02-cloud-browser.qmd) · [Dar acceso a los pedidos al equipo de soporte](chapters/03-saas-browser.qmd) |
| Control de acceso y personalización | 8–13 | [Proteger las URL de destino](chapters/08-target-url-protection.qmd) · [Grabar y revisar sesiones](chapters/10-record-replay.qmd) · [Conectar un agente externo mediante MCP](chapters/11-mcp.qmd) |
| Desarrollo y autenticación | 14–15 | [Referencia de la API de scripts](chapters/14-script-api.qmd) · [Iniciar sesión con una clave de acceso y cambiar de dispositivo](chapters/15-passkey.qmd) |
| Redes, protección de datos y colaboración | 16–18 | [Verificar redes aisladas y rutas de proxy](chapters/16-network.qmd) · [Evitar fugas de datos con DLP](chapters/17-dlp.qmd) · [Activar el chat y las notificaciones](chapters/18-chat.qmd) |
| Automatización y agentes | 19–22 | [Grabar flujos de trabajo y crear automatizaciones](chapters/19-workflow.qmd) · [Conectar la pasarela de IA y trabajar en la página actual](chapters/20-agent.qmd) · [Redactar respuestas con una base de conocimientos y solicitar aprobación](chapters/21-knowledge.qmd) · [Comparar anuncios de dos sitios con WebAgents](chapters/22-webagents.qmd) |
| Operaciones y apéndices | 23 + A, B | [Supervisión, copias de seguridad y pruebas de actualización](chapters/23-operations.qmd) · [Solución de problemas](chapters/a-troubleshooting.qmd) · [Glosario](chapters/b-glossary.qmd) |

Para instalaciones existentes, compruebe la ruta de instalación y el puerto de Keeper. Las instalaciones nuevas usan el puerto `6061` de forma predeterminada.

## Comprobar y generar el libro

Ejecute el comando en la carpeta `es/`. Quarto genera HTML, PDF, DOCX y EPUB en `_book/`. Para el PDF se necesitan XeLaTeX, fvextra, Noto Sans y Noto Sans Mono.

```bash
bash scripts/render.sh
```

Para generar solo HTML, ejecute `quarto render --to html`. Añada `--no-clean` para conservar los demás formatos. Vista previa local con `quarto preview`.

## Fuentes y revisión

[Documentación original](https://www.sa2web.com/docs/zh/) · [Evaluación didáctica](REVIEW.md) · [Historial de cambios](CHANGELOG.md)
