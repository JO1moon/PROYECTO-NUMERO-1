# Sistema de Gestión de Cursos y Evaluaciones
estudiantes = {}    
instructores = {}   
cursos = {}         
asignaciones = {}   
inscripciones = {}  
examenes = {}       
tareas = {}         
notas = {}          

class Usuario:
    def __init__(self, nombre='', codigo=''):
        self.nombre = nombre
        self.codigo = codigo

class Estudiante(Usuario):
    def ingresar_estudiante():
        while True:
            nombre = input("Ingrese el nombre del estudiante: ")
            codigo = input("Ingrese el código del estudiante: ")
            if codigo in estudiantes.values():
                print("El código ya está registrado para otro estudiante.")
            else:
                estudiantes[nombre] = codigo
                print(f"Estudiante '{nombre}' registrado con código {codigo}.")
            if input("¿Desea registrar otro estudiante? (s/n): ").strip().lower() != 's':
                break

    def inscribir_estudiante():
        if not estudiantes or not cursos:
            print("Debe registrar estudiantes y cursos antes.")
            return

        estudiante_list = list(estudiantes.keys())
        print("Estudiantes disponibles:")
        for i, nombre in enumerate(estudiante_list, start=1):
            print(f"{i}. {nombre}")
        numero_estudiante = int(input("Seleccione el número del estudiante: ")) - 1
        nombre_estudiante = estudiante_list[numero_estudiante]

        curso_list = list(cursos.keys())
        print("Cursos disponibles:")
        for i, nombre in enumerate(curso_list, start=1):
            print(f"{i}. {nombre}")
        numero_curso = int(input("Seleccione el número del curso: ")) - 1
        curso_nombre = curso_list[numero_curso]

        inscripciones.setdefault(curso_nombre, []).append(nombre_estudiante)
        notas.setdefault(curso_nombre, {})[nombre_estudiante] = {"examenes": [], "tareas": []}
        print(f"Estudiante '{nombre_estudiante}' inscrito en el curso '{curso_nombre}'.")

class AsignarCurso(Usuario):
    def registrar_instructor():
        while True:
            nombre = input("Ingrese el nombre del instructor: ")
            codigo = input("Ingrese el código del instructor: ")
            if codigo in instructores.values():
                print("El código ya está registrado para otro instructor.")
            else:
                instructores[nombre] = codigo
                print(f"Instructor '{nombre}' registrado con código {codigo}.")
            if input("¿Desea registrar otro instructor? (s/n): ").strip().lower() != 's':
                break

    def crear_curso():
        while True:
            nombre = input("Ingrese el nombre del curso: ")
            codigo = input("Ingrese el código del curso: ")
            if codigo in cursos.values():
                print("El código ya está registrado para otro curso.")
            elif nombre in cursos:
                print("El curso ya está registrado por nombre.")
            else:
                cursos[nombre] = codigo
                print(f"Curso '{nombre}' registrado con código {codigo}.")
            if input("¿Desea registrar otro curso? (s/n): ").strip().lower() != 's':
                break

    def asignar_curso():
        if not instructores or not cursos:
            print("Debe registrar instructores y cursos antes.")
            return

        instructor_list = list(instructores.keys())
        print("Instructores disponibles:")
        for i, nombre in enumerate(instructor_list, start=1):
            print(f"{i}. {nombre}")
        numero_instructor = int(input("Seleccione el número del instructor: ")) - 1
        instr_nombre = instructor_list[numero_instructor]

        curso_list = list(cursos.keys())
        print("Cursos disponibles:")
        for i, nombre in enumerate(curso_list, start=1):
            print(f"{i}. {nombre}")
        numero_curso = int(input("Seleccione el número del curso: ")) - 1
        curso_nombre = curso_list[numero_curso]

        asignaciones.setdefault(instr_nombre, []).append(curso_nombre)
        print(f"Curso '{curso_nombre}' asignado al instructor '{instr_nombre}'.")

class Evaluacion:
    def examen():
        if not cursos:
            print("No hay cursos registrados.")
            return
        curso_list = list(cursos.keys())
        for i, nombre in enumerate(curso_list, start=1):
            print(f"{i}. {nombre}")
        numero_curso = int(input("Seleccione el curso: ")) - 1
        curso_nombre = curso_list[numero_curso]
        titulo = input("Ingrese el nombre del examen: ").strip()
        examenes.setdefault(curso_nombre, []).append(titulo)
        print(f"Examen '{titulo}' asignado al curso '{curso_nombre}'.")

    def tareas():
        if not cursos:
            print("No hay cursos registrados.")
            return
        curso_list = list(cursos.keys())
        for i, nombre in enumerate(curso_list, start=1):
            print(f"{i}. {nombre}")
        numero_curso = int(input("Seleccione el curso: ")) - 1
        curso_nombre = curso_list[numero_curso]
        titulo = input("Ingrese el nombre de la tarea: ").strip()
        tareas.setdefault(curso_nombre, []).append(titulo)
        print(f"Tarea '{titulo}' asignada al curso '{curso_nombre}'.")

    def calificacion():
        if not inscripciones:
            print("No hay estudiantes inscritos.")
            return

        curso_list = list(inscripciones.keys())
        for i, nombre in enumerate(curso_list, start=1):
            print(f"{i}. {nombre}")
        numero_curso = int(input("Seleccione el curso: ")) - 1
        curso_nombre = curso_list[numero_curso]

        estudiantes_curso = inscripciones[curso_nombre]
        print(f"Estudiantes en {curso_nombre}: {', '.join(estudiantes_curso)}")

        for i in estudiantes_curso:
            print(f"Calificando a {i}:")
            for x in examenes.get(curso_nombre, []):
                nota = float(input(f"Ingrese nota del examen '{x}' (0-100): "))
                notas[curso_nombre][i]["examenes"].append(nota)
            for y in tareas.get(curso_nombre, []):
                nota = float(input(f"Ingrese nota de la tarea '{y}' (0-100): "))
                notas[curso_nombre][i]["tareas"].append(nota)

    def reporte():
        if not notas:
            print("No hay información para reportar.")
            return
        curso_list = list(notas.keys())
        for i, nombre in enumerate(curso_list, start=1):
            print(f"{i}. {nombre}")
        numero_curso = int(input("Seleccione el curso para reporte: ")) - 1
        curso_nombre = curso_list[numero_curso]

        print(f"\nReporte del curso: {curso_nombre}")
        estudiantes_curso = notas[curso_nombre]
        for i, califs in estudiantes_curso.items():
            todas = califs["examenes"] + califs["tareas"]
            promedio = sum(todas) / len(todas) if todas else 0
            estado = "Alto" if promedio >= 60 else "Bajo"
            print(f"- {i}: Exámenes {califs['examenes']}, Tareas {califs['tareas']}, Promedio {promedio:.2f} ({estado})")

# Menú principal
while True:
    print("--- Sistema de Gestión Escolar ---")
    print("1. Registrar Estudiante")
    print("2. Registrar Instructor")
    print("3. Crear Curso")
    print("4. Asignar Curso a Instructor")
    print("5. Inscribir Estudiante a Curso")
    print("6. Asignar Examen a Curso")
    print("7. Asignar Tarea a Curso")
    print("8. Calificar Estudiantes")
    print("9. Generar Reporte")
    print("10. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        Estudiante.ingresar_estudiante()
    elif opcion == "2":
        AsignarCurso.registrar_instructor()
    elif opcion == "3":
        AsignarCurso.crear_curso()
    elif opcion == "4":
        AsignarCurso.asignar_curso()
    elif opcion == "5":
        Estudiante.inscribir_estudiante()
    elif opcion == "6":
        Evaluacion.examen()
    elif opcion == "7":
        Evaluacion.tareas()
    elif opcion == "8":
        Evaluacion.calificacion()
    elif opcion == "9":
        Evaluacion.reporte()
    elif opcion == "10":
        print("Saliendo del sistema...")
        break
    else:
        print("Opción no válida, intente de nuevo.")
