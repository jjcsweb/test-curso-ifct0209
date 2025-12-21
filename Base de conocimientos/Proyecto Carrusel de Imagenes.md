# Proyecto Carrusel de Imagenes

Para situarte en el contexto. Esta aplicacion es didactica, educativa, sin fines comerciales. Se basa en los recursos que me ofrece streamlit(1 GB de ram y procesador compartido). La carga de imagenes locales supondría a la larga mucho peso y ralentización de la web. ***Es inaceptable***

## Cabezeras anti bloqueo

- A tu respuesta:
Depuración de Imágenes en Flashcards (Local).
He modificado el archivo flashcards.json
 para que las rutas de las imágenes apunten a una ubicación local en assets/flashcards/. He intentado descargar las imágenes técnicas automáticamente, pero debido a restricciones de seguridad en los servidores externos (Wikimedia, etc.), será necesario colocarlas manualmente en esa carpeta para garantizar que se vean en local sin depender de la conexión o bloqueos del navegador. 
 
- Solución:
**CABECERAS ANTI-BLOQUEO:** Simulamos ser un navegador estándar

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "es-ES,es;q=0.9,en;q=0.8",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
    "Referer": "https://www.google.com/",
}

## Página "Flashcard" se apoyará en la tecnologia de la Página "Carrusel" 

Vamos a crear una nueva pagina que será un carrusel de imagenes basado en urls. **Los tres archivos adjuntos**: galería_img.py, select_file.py y visor_carrusel.py, son de otro proyecto. Está operativo y funcionando. 


1. Implantar el nuevo modelo y crear la 20 primeras flashcard.
2. Crear en el sidebar un nuevo menu para "Herramientas". Contendrá la nueva pagina "Carrusel"
3. Integra estos scripts(los adjuntos) en mi app para la creacion de  la nueva herramienta.
