### ¿Cómo manejaron la herencia y el polimorfismo en su diseño? ¿Qué ventajas les brindó?

Se usó herencia creando la clase base "Usuario" y las clases derivadas "Estudiante" y "AsignarCurso".
Esto permitió organizar mejor el código al indicar que ambos comparten características comunes.
Sin embargo, el polimorfismo no se aprovechó del todo, ya que los métodos no se sobrescriben.
podría mejorarse definiendo métodos comunes en la clase padre y especializándolos en las hijas.
La ventaja principal fue dar una estructura más clara y modular al sistema.

### ¿Qué estructuras de datos fueron más útiles y por qué?

Se utilizaron principalmente "diccionarios" para almacenar estudiantes, instructores, cursos, inscripciones y notas.
Esto fue útil porque permiten acceder rápidamente a la información mediante claves y organizar datos de manera anidada.
También se usaron "listas" para manejar colecciones como exámenes y tareas dentro de cada curso, lo que facilitó recorrer y mostrar información.

### ¿Qué errores comunes anticiparon y cómo los controlaron en el código?

Los principales errores fueron:

* "Códigos duplicados": al registrar estudiantes, instructores o cursos → se controló verificando si ya existían.
* "División por cero": al calcular promedios → se evitó comprobando si había notas antes de calcular.
* "Índices fuera de rango": al seleccionar estudiantes o cursos → se mostró la lista numerada y se validó la entrada.
* "Datos inválidos": (ejemplo: letras en vez de números) → se manejó con conversiones y condiciones.

### ¿Cómo organizaron su trabajo usando Git y GitHub?

Se uso Git y GitHub para controlar las versiones del proyecto, se usaron commits para guardar los cambios.

### ¿Qué mejoras harían si tuvieran más tiempo?

* Refactorizar el sistema para aplicar mejor los pilares de la POO, en especial encapsulamiento.
* Usar clases para representar entidades en lugar de solo diccionarios.
* Implementar una base de datos para no perder información.
* Desarrollar una interfaz gráfica o web para mejorar la experiencia del usuario.

### Reflejar las dificultades encontradas y cómo las resolvieron.

Las principales dificultades fueron el manejo de datos duplicados y la inicialización de estructuras anidadas.
Esto se resolvió usando comprobaciones previas y el método "setdefault". También fue un reto validar las entradas del usuario.
Que se resolvió implementando verificaciones de rangos y control de errores al convertir datos.
Otra dificultad fue organizar las funciones dentro de clases, lo cual se mejoró estructurando las responsabilidades por tipo de usuario.

