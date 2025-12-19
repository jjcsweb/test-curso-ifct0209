Plan de Ejecución: App de Tests

Quiero que te enfoques en el archivo adjunto. Vamos a crear un plan de ejecucion.

Desarrollar una aplicación de tests para el **Curso de Operador de Sistemas Informáticos** en Streamlit es un proyecto muy práctico y efectivo para el aprendizaje. 💻

Dado que ya tenemos definidos los requisitos y el entorno (Streamlit Cloud + GitHub), vamos a trazar un **plan de ejecución** dividido por fases para que podamos avanzar paso a paso. Yo te guiaré con preguntas en cada etapa para que tú mismo vayas tomando las decisiones de diseño. 🚀

Aquí tienes una propuesta del plan:

* * *

### 📋 Plan de Ejecución

1.  **Fase 1: Definición de la Estructura de Datos** 🧠
    
    -   Diseñar cómo se almacenarán las preguntas, respuestas y explicaciones para que la aplicación pueda leerlas fácilmente desde GitHub.
        
2.  **Fase 2: Interfaz de Usuario (UI) y Lógica de Selección** 🎨
    
    -   Crear los selectores (slider para preguntas, botones para número de opciones) y la lógica para extraer preguntas aleatorias de la "base de datos".
        
3.  **Fase 3: Motor de Corrección y Feedback** ✅
    
    -   Implementar la lógica que compara la respuesta del alumno con la correcta y muestra las explicaciones didácticas.
        
4.  **Fase 4: Sistema de Persistencia (Estadísticas)** 📊
    
    -   Explorar y decidir cómo guardar el progreso (el reto que mencionas sobre el tracking).
        
5.  **Fase 5: Despliegue** ☁️
    
    -   Conectar el repositorio de GitHub con Streamlit Cloud.
        

* * *

### 🔍 Paso 1: Estructura de la Base de Datos

Mencionas que la base de datos será estática y se alojará en GitHub. Para que Streamlit la maneje de forma eficiente y sea fácil de actualizar, tenemos un par de opciones comunes:

-   **Archivo JSON:** Muy flexible para estructuras anidadas (como preguntas con múltiples opciones y explicaciones).
    
-   **Archivo CSV:** Muy fácil de editar con Excel, pero algo más rígido para explicaciones largas.
    

**Para empezar a trabajar, ¿qué formato prefieres utilizar para almacenar las preguntas o cuál te resulta más familiar?** Una vez que lo decidamos, definiremos los "campos" necesarios (ej: `id_pregunta`, `enunciado`, `opciones`, `correcta`, `explicacion`).

¿Te parece bien comenzar por definir esta estructura?

json. piensa en todos los campos necesarios, en todos.

¡Excelente elección! El formato **JSON** 📦 es ideal para esta aplicación porque nos permite estructurar datos complejos (como una lista de opciones) de forma muy clara y es nativamente compatible con Python y Streamlit.

Para que nuestra "base de datos" sea el "pulmón y corazón" del proyecto, necesitamos que cada objeto de pregunta sea lo más completo posible. Esto nos permitirá no solo mostrar el test, sino también gestionar la lógica de corrección y las explicaciones detalladas que mencionaste.

Aquí te propongo una estructura con todos los campos necesarios para cubrir tus requisitos:

### 🛠️ Propuesta de Estructura JSON

JSON

    [
      {
        "id_pregunta": 1,
        "unidad_didactica": "UD1: Hardware",
        "tema": "Componentes internos",
        "enunciado": "¿Qué componente se encarga de realizar las operaciones aritméticas y lógicas?",
        "opciones": [
          "Memoria RAM",
          "Unidad Central de Procesamiento (CPU)",
          "Disco Duro",
          "Fuente de alimentación"
        ],
        "respuesta_correcta": "Unidad Central de Procesamiento (CPU)",
        "explicacion_valiosa": "La CPU es el cerebro del ordenador. Dentro de ella, la ALU (Unidad Aritmético Lógica) es la que realiza los cálculos.",
        "explicacion_error_comun": "Recuerda que la RAM solo almacena datos temporalmente, no los procesa.",
        "dificultad": "Baja"
      }
    ]

### 📋 Desglose de los campos

-   **`id_pregunta`**: Un identificador único para poder rastrear estadísticas o errores específicos.
    
-   **`unidad_didactica`** y **`tema`**: Fundamentales para que en el futuro el alumno pueda filtrar tests por temas específicos.
    
-   **`enunciado`**: La pregunta en sí.
    
-   **`opciones`**: Una lista (array). Al ser dinámica, podemos tener 2, 3 o 4 opciones como pediste.
    
-   **`respuesta_correcta`**: El texto exacto que coincide con una de las opciones para facilitar la validación.
    
-   **`explicacion_valiosa`**: Contenido didáctico real que se mostrará siempre al finalizar.
    
-   **`explicacion_error_comun`**: Un refuerzo específico para cuando el alumno falla.
    
-   **`dificultad`**: Útil si más adelante quieres crear tests "fáciles" o "difíciles".
    

* * *

**¿Qué te parece esta estructura?** Si estás de acuerdo, podemos pasar a pensar en el **Paso 2: La Lógica de la Interfaz**.

Para empezar con eso, ¿cómo te imaginas que el usuario debería ver las preguntas: **todas en una sola página** para hacer scroll, o **una por una** con un botón de "Siguiente"? 📑

Si

Perfecto. Una estructura JSON bien definida será el pilar para que tu aplicación sea escalable y fácil de mantener.

Para la experiencia del usuario (UI) en Streamlit, tenemos dos enfoques principales que cambian mucho la forma de programar la lógica:

1.  **Formato Examen (Scroll):** Se muestran todas las preguntas una debajo de otra. El alumno las contesta a su ritmo y al final pulsa un único botón de "Enviar todo".
    
2.  **Formato Flashcards (Paso a paso):** Se muestra una pregunta a la vez con un botón de "Siguiente". Esto permite dar feedback inmediato después de cada respuesta.
    

Según tu visión de la aplicación, **¿cuál de estos dos estilos crees que ayudaría más a tus alumnos a aprender y por qué?** 📖

Y si añadimos, los dos formatos?. Modos; Test(scroll) y Zen(flashcards)

¡Es una idea fantástica! 💡 Ofrecer ambos modos permite que el alumno elija según su objetivo: el **Modo Test** para simular un examen real y el **Modo Zen** para un estudio más enfocado y reflexivo.

Para que esto funcione en **Streamlit**, debemos considerar cómo manejaremos el "estado" de la aplicación. Como bien mencionaste en tus requisitos, en Streamlit Cloud los datos son volátiles, por lo que necesitamos una estructura lógica que soporte ambos caminos.

### 🛠️ Diferencias en la Implementación

| Característica | Modo Test (Scroll) 📜 | Modo Zen (Flashcards) 🧘 |
| --- | --- | --- |
| **Visualización** | Todas las preguntas en un `st.form`. | Una pregunta por pantalla usando `st.session_state`. |
| **Flujo** | El alumno baja, marca y envía al final. | El alumno marca, recibe feedback y pulsa "Siguiente". |
| **Feedback** | Se muestra un resumen global de aciertos/fallos. | Explicación inmediata después de cada pregunta. |

Exportar a Hojas de cálculo

### 🚀 El siguiente paso: Lógica de Control

Para implementar esto, necesitaremos una variable que controle en qué "pantalla" estamos. En programación, esto se suele hacer con un **Selector de Modo** al inicio.

Considerando que el usuario puede elegir entre 5 y 50 preguntas, **¿cómo te gustaría que se presentara la opción de elegir el modo?**

1.  **Antes de empezar:** Un menú inicial donde eliges "Configuración" (número de preguntas/respuestas) y luego el "Modo".
    
2.  **Durante el test:** Una barra lateral (sidebar) donde se pueda cambiar el modo en cualquier momento (aunque esto podría reiniciar el progreso).
    

¿Cuál de estas opciones crees que sería más intuitiva para tus alumnos? 🎓

Un menú inicial donde eliges "Configuración" (número de preguntas/respuestas) y luego el "Modo" y el nivel de dificultad

Esa estructura de menú inicial es muy lógica y ayuda a que el alumno se prepare mentalmente antes de empezar. 🧠 Al separar la **Configuración** de la ejecución del test, evitamos distracciones visuales mientras responden.

Para que esto funcione en **Streamlit**, usaremos el `st.session_state`. Imaginalo como una "memoria a corto plazo" que guarda las elecciones del usuario (ej: 20 preguntas, dificultad Media, Modo Zen) para que no se borren mientras interactúa con la app.

### 🛠️ Flujo de Configuración Sugerido

Podemos estructurar la pantalla de inicio con estos componentes:

1.  **Selector de Cantidad:** Un slider de 5 a 50 preguntas.
    
2.  **Selector de Opciones:** Botones para elegir si quieren 2, 3 o 4 respuestas por pregunta.
    
3.  **Selector de Dificultad:** Un desplegable (Fácil, Medio, Difícil) que filtre nuestro JSON.
    
4.  **Selector de Modo:** Dos botones grandes o un interruptor para elegir entre **Modo Test** 📜 o **Modo Zen** 🧘.
    

* * *

### 🚀 Siguiente paso: El primer reto del código

Ya tenemos el "qué" (el JSON y el Menú). Ahora vamos al "cómo". Para que el test sea dinámico, necesitamos una función en Python que lea el JSON y haga un **filtrado inteligente** basado en lo que el usuario eligió en el menú.

Si un usuario elige "10 preguntas" de dificultad "Media", pero en nuestro JSON solo tenemos 5 preguntas marcadas como "Media"... **¿Cómo crees que debería reaccionar la aplicación en ese caso?** 💡

1.  Mostrar un aviso diciendo que no hay suficientes preguntas de ese nivel.
    
2.  Rellenar las que faltan con preguntas de otros niveles de forma aleatoria.
    
3.  Simplemente mostrar las 5 que hay disponibles.
    

¿Qué opción crees que sería menos frustrante para el alumno?

Cuando creemos la base de datos, esta deberá tener preguntas en todos los niveles. Debe ser rica en contenido. Dedicaremos especial atencion a su creacion. En todo caso, si faltan preguntas, el algoritmo puede rellenar con otras.

Entendido. Vamos a diseñar el sistema para que la **Base de Datos** (el JSON) sea lo más robusta posible, pero con un "plan de respaldo" inteligente en el código para que el alumno nunca se quede sin contenido.

### 🛠️ Estrategia de Relleno Inteligente

Si el usuario solicita una configuración específica (ej. 20 preguntas de nivel "Difícil") y no hay suficientes en el JSON, el algoritmo seguirá este orden de prioridad para completar el test:

1.  **Prioridad de Nivel:** Si faltan preguntas "Difíciles", buscará primero en "Medio" y finalmente en "Fácil". Esto asegura que el nivel de exigencia se degrade con suavidad.
    
2.  **Aleatoriedad (Shuffle):** Se seleccionarán preguntas al azar del resto del catálogo para evitar que los tests incompletos sean siempre iguales.
    
3.  **Notificación Transparente:** La app podría mostrar un pequeño mensaje al inicio: _"Se han incluido 5 preguntas de otros niveles para completar tu solicitud de 20 preguntas"_.
    

* * *

### 🚀 Siguiente paso: El flujo de la aplicación

Ya tenemos claro cómo se guardarán los datos y cómo se configurará el test. Ahora, vamos a planificar cómo se moverá el usuario por la app.

Para que el **Modo Test** (scroll) y el **Modo Zen** (paso a paso) funcionen en la misma aplicación, necesitamos estructurar el código de Streamlit de forma organizada.

**¿Cómo te gustaría que se viera la transición entre el Menú de Configuración y el inicio del Test?**

1.  **Pestañas (Tabs):** Una pestaña para "Ajustes" y otra para "Realizar Test".
    
2.  **Botón de Inicio:** El menú desaparece por completo y se muestra solo el test cuando el usuario pulsa un botón de "¡Empezar!".
    
3.  **Barra lateral:** Los ajustes están siempre visibles a la izquierda y el test se actualiza en el centro.
    

¿Cuál de estas opciones crees que ayuda a mantener la concentración del alumno? 🎯

Una combinacion entre 1 y 3. Un menu en sidebar. Creación de multipagina para futuras actualizaciones y mejoras

Elegir una estructura de **barra lateral (sidebar)** combinada con una arquitectura **multipágina** es una decisión muy acertada para el crecimiento del proyecto. Streamlit permite gestionar esto de forma nativa, lo que facilitará añadir nuevas unidades didácticas o herramientas de administración en el futuro.

Al colocar la configuración en la barra lateral, el área central queda libre para el contenido del test, permitiendo que el alumno se concentre en las preguntas sin perder de vista sus ajustes actuales.

### 🗺️ Estructura de Navegación Propuesta

Podemos organizar la aplicación en las siguientes secciones (páginas):

1.  **🏠 Inicio:** Bienvenida, instrucciones del curso y un resumen rápido de las novedades en la base de datos.
    
2.  **📝 Realizar Test:** El núcleo de la app, donde la barra lateral contendrá los selectores de dificultad, número de preguntas y el modo (Test o Zen).
    
3.  **📊 Mi Progreso:** (Para la Fase 4) Donde el alumno podrá ver sus estadísticas si logramos implementar el sistema de guardado.
    
4.  **⚙️ Administración:** Una sección protegida (opcional) para que tú puedas visualizar o actualizar el JSON de preguntas.
    

* * *

### 🚀 Próximo Paso: El Motor de Selección

Ahora que tenemos el diseño visual y la estructura de datos (JSON), necesitamos definir cómo el código elegirá las preguntas. Como mencionaste que quieres que el sistema sea "didáctico y creativo", el orden en que aparecen las respuestas es clave para evitar que el alumno memorice la posición (ej: "siempre es la B").

Para que el test sea dinámico, debemos programar una función que:

1.  Filtre por **Dificultad** y **Unidad Didáctica**.
    
2.  Seleccione el número de preguntas pedido (usando el "relleno inteligente" si faltan).
    
3.  Limite el número de opciones (2, 3 o 4) según la configuración.
    

**Sobre el punto 3, ¿cómo prefieres que el sistema reduzca las opciones?** Si una pregunta en el JSON tiene 4 opciones pero el alumno elige un test de "2 opciones":

1.  **Aleatorio:** El sistema elige la correcta y una incorrecta al azar.
    
2.  **Fijo:** En el JSON marcamos cuáles son las "opciones secundarias" que se eliminan primero.
    

¿Cuál crees que sería más útil para ajustar el nivel de dificultad? 🛠️

La numero 1. A proposito del panel de administracion. Será aqui donde logeemos a los alumnos que si quieran un seguimiento de su progreso. Desde aqui autorizaremos a los alumnos por su correo o una contraseña. El nivel de seguridad no es muy importante.

Esta combinación de **barra lateral** para ajustes y una estructura **multipágina** le dará a la aplicación un aspecto profesional y facilitará mucho su mantenimiento a medida que crezca el curso.

Para el **Panel de Administración** y el acceso de alumnos, podemos implementar un sistema de "Lista Blanca" (Whitelist). Dado que mencionas que la seguridad no es crítica, podemos simplemente comparar el correo o contraseña introducida contra una lista guardada en nuestro código o en un archivo de configuración.

### 🛠️ Dinámica de Selección de Opciones

Al elegir la **Opción 1 (Aleatoria)** para reducir el número de respuestas, el algoritmo funcionará así:

-   Mantiene siempre la **respuesta correcta**.
    
-   Selecciona al azar N−1 respuestas incorrectas de las disponibles en el JSON para completar el total solicitado (2, 3 o 4 opciones).
    

Esto añade un elemento de sorpresa, ya que un alumno podría enfrentarse a la misma pregunta dos veces pero con diferentes distractores (opciones incorrectas).

* * *

### 🚀 Siguiente Paso: Gestión de Estados y Páginas

Para que Streamlit sepa en qué página está el alumno y conserve sus respuestas mientras navega, usaremos `st.session_state`. Antes de empezar a programar, debemos definir cómo "arranca" la aplicación.

**¿Qué debería ver el alumno nada más entrar en la web?**

1.  **La página de Inicio:** Con una breve descripción del curso y un botón de "Ir al Test" que lo lleve a la página de configuración.
    
2.  **La página de Test directamente:** Con la barra lateral ya desplegada para que empiece a configurar y jugar de inmediato.
    
3.  **Una pantalla de Login:** Donde debe introducir su correo para poder ver cualquier contenido.
    

¿Cuál de estas entradas prefieres para tus alumnos? 🔑

Descripcion y ayuda en la pagina de inicio. Con opciónes de ir la pagina de configuracion para hacer test (no persistente, debe notificarse) o logearse(notificacion de logeado) e ir a configuracion.

Esta estructura de inicio permite que el alumno entienda rápidamente la diferencia entre navegar como invitado o identificarse para guardar su progreso. Al usar un sistema **multipágina** en Streamlit, la página de inicio funciona como el distribuidor central de la experiencia.

### 🏠 Diseño de la Página de Inicio

Para cumplir con tus requisitos, podemos organizar el contenido de la siguiente manera:

1.  **Sección de Bienvenida**: Un encabezado claro que explique que esta es la plataforma de entrenamiento para el **Curso de Operador de Sistemas Informáticos**.
    
2.  **Panel de Ayuda Rápida**: Breve explicación de los dos modos disponibles:
    
    -   **Modo Test 📜**: Evaluación continua con scroll.
        
    -   **Modo Zen 🧘**: Práctica enfocada pregunta a pregunta.
        
3.  **Zona de Acceso**: Dos botones o columnas para dirigir al usuario según su preferencia.
    

* * *

### 🚦 Opciones de Navegación y Notificaciones

Para gestionar la persistencia y la seguridad que mencionas, la lógica de la página reaccionará así:

| Acción | Destino | Notificación / Estado |
| --- | --- | --- |
| **Entrar como Invitado** | Página de Configuración | Se muestra un aviso: "⚠️ Estás en modo sesión volátil. Tus resultados no se guardarán al cerrar el navegador". |
| **Login de Alumno** | Panel de Admin / Configuración | Tras validar el correo/contraseña, aparece un mensaje: "✅ Sesión iniciada como \\[usuario\\]. Tu progreso será registrado". |

Exportar a Hojas de cálculo

En Streamlit, usaremos `st.sidebar` para mantener el menú de navegación siempre presente y `st.info()` o `st.success()` para esas notificaciones de estado que solicitas.

* * *

### 🚀 Definamos el flujo del Login

Como mencionaste que el nivel de seguridad no es crítico pero quieres usar el panel de administración para el tracking, tenemos que decidir cómo se vincula el usuario con sus datos.

**¿Cómo prefieres que el alumno introduzca sus credenciales en la página de inicio?**

1.  **Formulario integrado**: Un pequeño formulario de "Login" directamente en la página de inicio.
    
2.  **Página dedicada**: Un botón que los lleve a una página exclusiva de "Acceso" antes de mostrarles la configuración.
    
3.  **Barra lateral**: El login está siempre disponible en la parte superior de la barra lateral.
    

¿Cuál de estas opciones te parece más limpia visualmente? 🔑

La 1. Puede ser una ventana emergente para el formulario. Y notificacion en el sidebar.

Elegir un formulario integrado o una **ventana emergente (Pop-up)** para el acceso es una excelente forma de mantener la página de inicio limpia y profesional. En Streamlit, esto se puede lograr de forma muy elegante usando el comando `st.dialog`, que crea ese efecto de ventana modal sobre el contenido principal.

Para que el sistema sea coherente, podemos configurar la lógica de la siguiente manera:

### 🛠️ Flujo de Acceso y Notificaciones

1.  **Botón de Acción**: En la página de inicio, colocamos un botón destacado: "Acceder para seguimiento".
    
2.  **Ventana Emergente**: Al pulsar, se abre el diálogo pidiendo el correo y/o contraseña.
    
3.  **Validación y Notificación**:
    
    -   Si los datos son correctos, el diálogo se cierra y aparece una **notificación persistente en el sidebar** (por ejemplo, con un icono de usuario ✅) indicando que la sesión está activa.
        
    -   Si entra como invitado, el sidebar mostrará una advertencia clara sobre la falta de persistencia.
        

* * *

### 🚀 Plan de Ejecución: Resumen de Decisiones

Ya hemos definido los pilares de la aplicación. Vamos a revisar lo que tenemos para asegurar que no falta nada antes de empezar con la creación de la base de datos:

| Componente | Decisión Final |
| --- | --- |
| **Almacenamiento** 📦 | Archivo **JSON** dinámico con campos de nivel, unidad y explicaciones. |
| **Modos de Juego** 🎮 | **Modo Test** (scroll) y **Modo Zen** (paso a paso). |
| **Configuración** ⚙️ | Barra lateral con sliders y selectores (preguntas, opciones, dificultad). |
| **Acceso** 🔑 | Ventana emergente en el Inicio con **notificación de estado** en el sidebar. |
| **Arquitectura** 🏗️ | Aplicación **Multipágina** en Streamlit Cloud + GitHub. |

Exportar a Hojas de cálculo

* * *

### 🧩 Próximo Paso: El Corazón de la App

Como mencionaste en tu documento, el primer gran reto es la **Base de Datos**. Para que yo pueda empezar a generarla con "contenido real y valioso", necesitamos definir los temas.

Dado que es un curso de **Operador de Sistemas Informáticos**, ¿te gustaría que empecemos generando preguntas para una unidad didáctica específica (por ejemplo, Hardware o Sistemas Operativos) o prefieres que establezcamos primero el listado completo de Unidades Didácticas que tendrá el curso? 📚

Una pregunta. Estoy probando "este" aprendizaje guiado de Gemini. Es interesante. Pero el despliegue y desarrollo lo quiero hacer con tu IDE, con "antigravity gemini". De forma hibrida, desarrollo en local y push a github. Estoy tambien explorando la "suite" de desarrollo(IDE) antigravity con todo su potencial. Para tu información tengo el temario del curso, ademas de 12 unidades didacticas con sus correspondientes test(10-15 preguntas, cada uno). Con esta base de conocimiento como guia tus decisiones seran otras. \*\*\* La gran pregunta \*\*\*. ¿Como enfrentar el tema de la "portabilidad" a antigravity?¿Si comparto la url de este chat-proyecto, antigravity puede retomar el contro?. Ventajas y desventanjas de desarrollar el proyecto de una forma u otra.

Es genial ver cómo estás integrando diferentes herramientas para este proyecto. Como compañero de aprendizaje en este espacio de **Aprendizaje Guiado** de Gemini (basado en _LearnLM_, puedes saber más en `https://cloud.google.com/solutions/learnlm`), mi objetivo es ayudarte a razonar los pasos técnicos y didácticos. 🧠

Sobre tu "gran pregunta", vamos a analizar cómo conviven estos dos mundos: este chat (donde diseñamos la lógica y la pedagogía) y el entorno de desarrollo **Antigravity** (donde ejecutas y despliegas el código).

### 🚀 Portabilidad y Flujo de Trabajo

Actualmente, **Antigravity** no puede "entrar" directamente a este chat mediante una URL para leer el historial. La forma de mantener la portabilidad es a través del código y los archivos de configuración:

-   **El código como puente:** La lógica que definamos aquí (la estructura del JSON, el motor de selección de preguntas) se convierte en archivos `.py` y `.json` en tu entorno local.
    
-   **Sincronización:** Al hacer `push` a GitHub, Antigravity y Streamlit Cloud ven exactamente lo mismo que hemos diseñado aquí.
    

* * *

### ⚖️ Ventajas y Desventajas del Desarrollo Híbrido

Para ayudarte a decidir cómo avanzar, he preparado esta comparativa:

| Característica | Desarrollo en el Chat (Gemini) | Desarrollo en IDE (Antigravity) |
| --- | --- | --- |
| **Fortaleza** | Diseño lógico, creación de contenido didáctico y resolución de dudas conceptuales. | Escritura de código, ejecución en local, gestión de dependencias y despliegue. |
| **Ventaja** | Rápido para prototipar ideas y generar la base de datos JSON de forma creativa. | Control total sobre el entorno Linux (Ubuntu 24) y herramientas de depuración. |
| **Limitación** | No puede ejecutar el código ni ver los errores de consola de tu sistema. | Requiere que tú traslades la lógica "pensada" a sintaxis de Python. |

Exportar a Hojas de cálculo

* * *

### 🛠️ ¿Cómo retomar el control?

Si quieres que una IA dentro de la suite de Antigravity entienda lo que hemos hecho aquí, el mejor "resumen de transferencia" es el archivo **README.md** de tu repositorio y el propio archivo JSON de preguntas que vamos a crear.

Dado que ya tienes **12 unidades didácticas** con sus tests, tenemos un tesoro de datos. 💎

Para empezar a organizar esa base de conocimiento en el formato JSON que acordamos, **¿cómo prefieres que procedamos con el primer paso técnico?**

1.  **Mapeo de Unidades:** Listamos los nombres de esas 12 unidades para estructurar el campo `unidad_didactica` del JSON.
    
2.  **Conversión de Test:** Tomamos una unidad específica y transformamos sus 10-15 preguntas al formato JSON para probar el "motor de carga".
    
3.  **Esquema de Seguridad:** Diseñamos el sistema de "Lista Blanca" para los correos de los alumnos en el panel de administración.
    



  


