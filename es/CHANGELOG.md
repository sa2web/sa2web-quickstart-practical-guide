# Historial de revisión

## Acceso de los grupos a los recursos

- El [Capítulo 7](chapters/07-users-permissions.qmd) muestra la lista de grupos actualizada y el nuevo orden de los iconos de sitios internos, sitios SaaS y espacios de trabajo.
- Se han actualizado los pasos para conceder, comprobar y retirar el acceso en el [Capítulo 3](chapters/03-saas-browser.qmd), el [Capítulo 5](chapters/05-multi-account.qmd), el [Capítulo 6](chapters/06-inner-sites.qmd) y el [apéndice de resolución de problemas](chapters/a-troubleshooting.qmd).

## Autorizaciones de acceso de Agent

- [Capítulo 7](chapters/07-users-permissions.qmd) Ejemplos con ChatGPT Dot y Muse y capturas para emitir, comprobar y revocar enlaces de un solo uso, enlaces temporales y autorizaciones de dispositivo a largo plazo.
- [Capítulo 11](chapters/11-mcp.qmd) Configuración de la URL completa en `SA2_LOGIN_URL`, conservación del directorio del dispositivo y solución de errores de acceso.

## 2.0.0

- Se revisaron 14 capítulos a partir de la [evaluación didáctica](REVIEW.md). Se añadió una página de consulta de pedidos con tres capturas de resultados.

- Se añadieron los capítulos 16–23. Se conservan las rutas de los capítulos 1–15 y los cuatro formatos de Quarto.
- La instalación se explica por plataforma. Se actualizaron las credenciales iniciales, las licencias, los puertos y la gestión de versiones del navegador. Antes de actualizar se comprueban los montajes de los contenedores y se practica la recuperación en un entorno aislado.
- El sistema de pedidos ilustra las diferencias entre usuarios, categorías de cuentas e identidades empresariales. Se incluyen ejercicios sobre el orden de los elementos compartidos, los permisos de varios grupos, la vista dividida y la reproducción por recurso.
- Nuevos ejemplos de aislamiento de red, DLP, chat, flujos de trabajo, pasarela de IA, bases de conocimientos, revisión humana y WebAgents. Se actualizaron MCP, la API de scripts y las claves de acceso.
- Se incorporaron capturas oficiales, se renovaron la portada y los recorridos de lectura y se mejoraron los saltos de línea en tablas y comandos largos del PDF.

### El ámbito de aplicación de la verificación

- `sa_doc/docs/zh` se basa en la documentación local, la línea de base de la versión es `26ba073`.
- `sa_admin` es la línea de base para `2a23e49`, verificar el puerto predeterminado de Machines.vue, el acceso a la página de inicio del usuario y WebAgents autorización, CleanupUserSessionJob fecha límite de reproducción.
- `redom` es la base para `ec0e19b` y verifica SplitViewPanel, casos de prueba de pantalla dividida y interfaces de uso compartido de páginas AI.

## 1.0.0

- El proyecto es construir un proyecto de Quarto Book.
- El documento oficial chino Sa2web se reorganiza en 15 capítulos principales.
- Se añadió la arquitectura SVG, la configuración HTML / PDF / DOCX / EPUB y lo siguiente:
