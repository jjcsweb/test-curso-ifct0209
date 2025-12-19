### Tests del Curso de Operador de Sistemas Informaticos
Esta aplicacion tendra como fin crear tests a a partir de una base de datos con las preguntas y respuestas. Los usuarios serán los alumnos del curso.

## Contexto
La aplicacion correra en Streamlit Cloud. El codigo y la base de datos(la crearé con IA de Gemini) que será estatica, ya creada, se alojara en Github. Será publica para los alumnos.

## Espacios de Trabajo
Como administrador Trabajo en linux, ubuntu 24. En local con el IDE de Google Antigravity. 

## Como serán los test
1. Permitirá elegir el numero de preguntas. Por ejemplo, usando un slider. Minimo 5, maximo 50.
2. Permitirá elegir el numero de respuestas -> 2, 3, o 4. Solo una es correcta.
3. Una vez acabado, se envía para su correccion. Mostrara informacion sobre aciertos y fallos, será en linea sobre el test realizado.Mostrára siempre la explicación(breve pero con contenido real y valioso) de la respuesta correcta, y si se ha fallado, una breve explicacion del error.

## Base de datos
La creación de esta db será el primer reto.
1. Se te proporcionara una base de conocimiento con contexto sobre los temas tratados(unidades didacticas) y las actividades(test). Si necesitas más informacion para crear las respuestas, que sean objetivas y reales, busca en interner o en tu base de conocimiento(no la que te proporciono). Se creativo. Didactico. Esta db será el pulmon y el corazon de la app.
2. Ten en cuenta que el numero de unidades didacticas y actividades irá creciendo por lo que habrá que ir actualizando. ¿Mejor sistema?

## Usuarios
1. Los usuarios podrán realizar estos test  directamente, online. Como en Streamlit Cloud estos datos desaparecen cuando finalizas sesion, o en otras condiciones,  seŕa ideal para tests sin "tracking"
2. El reto aquí es guardar las estadisticas de cada usuario. Usar login con mail de gmail?. Guardar las estadisticas y progreso en local, en el pc del usuario?. Dame ideas para dessarrollarlo.
