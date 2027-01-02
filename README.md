# Momentum Media

Revista estática en español. GitHub Pages publica la raíz de main. Mantener CNAME y las rutas de los artículos. No hay servidor de aplicaciones ni instalación necesaria para leer la revista.

## Desarrollo

Desde la raíz, ejecuta `python3 -m http.server 8000 --bind 127.0.0.1`. Edita los HTML publicados y ejecuta `python3 _src/build.py` para comprobar los enlaces, las imágenes, los metadatos y el RSS sin sobrescribir el contenido. El generador histórico se conserva en `_src/build_legacy.py` únicamente como referencia.

Con el servidor activo, Node, Playwright y Chromium disponibles, ejecuta `node _src/test.cjs`. La variable CHROMIUM permite indicar otra ruta del navegador. La prueba imprime los enlaces externos para su comprobación por separado.

## Fotografías

Los originales se encuentran en [scikit-image 0.24.0](https://github.com/scikit-image/scikit-image/tree/v0.24.0/skimage/data). Las [notas individuales](https://github.com/scikit-image/scikit-image/blob/v0.24.0/skimage/data/_fetchers.py) identifican retina.jpg, camera.png y coffee.png como CC0 y clock_motion.png como dominio público. [CC0 admite uso comercial](https://github.com/github/choosealicense.com/blob/gh-pages/_licenses/cc0-1.0.txt). Conversión a WebP de calidad 83 con ancho máximo de 1080 píxeles. No se presupone patrocinio de los autores.

Las fotografías editoriales adicionales proceden de Pexels (uso gratuito bajo [su licencia](https://www.pexels.com/es-es/license/)) y una fotografía de NOAA publicada en Wikimedia Commons bajo CC BY-SA 2.0. Consulta `_src/photos.json` para la fuente individual, autor, licencia y URL del original. Se sirven localmente como WebP de 1100 × 620 píxeles, recortadas y optimizadas; los pies de foto conservan atribución y licencia. La imagen de NOAA modificada se distribuye bajo la misma CC BY-SA 2.0. Las imágenes son ilustrativas y no presuponen patrocinio.

## Antes de publicar

- Revisar por una persona los textos asistidos por IA y las referencias, especialmente el mapa de totalidad de la ESA, las fechas del INE y los ejemplos numéricos. Los capítulos enlazados aportan contexto general.
- Completar la identificación del titular y el correo privado. Confirmar jurisdicción, tratamientos y condiciones del alojamiento, conservación, transferencias y procedimiento de derechos. Revisar la información legal con un profesional.
- La fusión permite el rastreo. Verificar HTTPS, respuesta real de robots y sitemap, indexación y métricas móviles en Search Console tras publicar.
- Antes de monetizar, comprobar las condiciones de GitHub Pages y las políticas vigentes de Google. Verificar titularidad con los datos que facilite AdSense. Configurar una plataforma de consentimiento certificada por Google donde proceda, con rechazo y retirada accesibles. Probar sin consentimiento, con aceptación y tras revocación. Actualizar privacidad y cookies. Usar solo la línea ads.txt que corresponda a la cuenta y comprobar el dominio raíz y el subdominio. No se incluyen etiquetas publicitarias ni identificadores ficticios.
- Revisar cada mes consultas, clics, páginas vistas y, solo tras la aprobación, RPM de página e ingresos reales por sección. Para estimar páginas vistas mensuales, multiplicar el objetivo de ingresos por 1000 y dividir por el RPM observado. Si el objetivo es beneficio, sumar antes los costes. Priorizar mejoras de guías que resuelvan consultas reales.

## Edición del portal (2027-01-02)

Los HTML publicados son la fuente de verdad: conservan los textos ampliados, créditos, referencias y ejercicios. No ejecutar el antiguo generador sobre ellos. Se ha desactivado su sobrescritura por defecto; utilizar `python3 _src/build.py` para comprobar enlaces, metadatos y RSS. Al añadir una guía, actualizar portada, categoría, sitemap y RSS. `_src/test.cjs` prueba el portal con Playwright y Chromium.
