# Visor del Carrusel

## Revision de Github 
He modificado archivos en github, con sus commits. Y en local tambien. **Prevalecen los cambios en local **.Trabaja con esto antes de iniciar las nuevas modificaciones.(Si lo consideras oportuno)

## Carrusel
He creado un nuevo directorio en data/galerias/ llamado visor_carrusel. Contiene imagenes para mostrar.

1. Crear subdirectorios en visor_carrusel para clasificar(clasificalas) las imagenes.Basandote en el temario y los temas tratados hasta ahora, crea una estructura e incluye futuras subidas de imagenes.
2. Antes del "editor de listas de urls"(sugiereme estructuras logicas y usables) habrá que crear un selector de imagenes que trabaje con los directorios de visor_carrusel
3. En nuestra pagina de carrusel, en el editor de urls, actualizar su contenido con el directorio elegido.

4. Mantenemos la usabilidad de carga de archivos.txt( en el sidebar) y la entrada manual de url en la caja de texto.

# *** Importantísimo ***

- Debido a la latencia cuando accedemos a las url externas vamos a cambiarlas por las servidas por github.
- Piensa que "solo" tengo 1 Giga de ram, y habra que optimizar el rendimiento al servir imagenes.

Para ello tendremos que servirlas en su formato ***RAW***

- Ejemplo:
En github mi logo_sidebar.png que utilizo en mi sidebar es:
    https://github.com/jjcsweb/test-curso-ifct0209/blob/main/assets/img/logo_sidebar.png
Debe ser servido como:
    https://raw.githubusercontent.com/jjcsweb/test-curso-ifct0209/main/assets/img/logo_sidebar.png
- Este modelo de "url" es el que  se mostrará mi "editor de lista de urls". 
