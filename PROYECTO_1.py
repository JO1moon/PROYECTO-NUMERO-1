# Sistema de Gestión de Cursos y Evaluaciones
class Usuario:
    def __init__(self, nombre, codigo):
        self.nombre = nombre
        self.codigo = codigo

class Estudiante(Usuario):
    def __init__(self, nombre, codigo):
        super().__init__(nombre, codigo)
        self.cursos = []  # cursos inscritos

class Instructor(Usuario):
    def __init__(self, nombre, codigo):
        super().__init__(nombre, codigo)
        self.cursos = []  # cursos que imparte

class Evaluacion:
    def __init__(self, titulo, puntos):
        self.titulo = titulo
        self.puntos = puntos
        self.calificaciones = {}  

    def registrar_calificacion(self, estudiante, nota):
        if 0 <= nota <= self.puntos:
            self.calificaciones[estudiante.nombre] = nota
        else:
            print("Error: nota fuera de rango.")

class Curso:
    def __init__(self, nombre, codigo, instructor):
        self.nombre = nombre
        self.codigo = codigo
        self.instructor = instructor
        self.estudiantes = []
        self.evaluaciones = []

    def inscribir_estudiante(self, estudiante):
        if estudiante not in self.estudiantes:
            self.estudiantes.append(estudiante)
            estudiante.cursos.append(self)
        else:
            print("El estudiante ya está inscrito en el curso.")

    def agregar_evaluacion(self, evaluacion):
        self.evaluaciones.append(evaluacion)

    def promedio_estudiante(self, estudiante):
        notas = []
        for a in self.evaluaciones:
            if estudiante.nombre in a.calificaciones:
                nota = a.calificaciones[estudiante.nombre]
                notas.append((nota / a.puntos) * 100)
        if notas:
            return sum(notas) / len(notas)
        return None

estudiantes = []
instructores = []
cursos = []

while True:
    print("\n--- MENÚ PRINCIPAL ---")
    print("1. Registrar Instructor")
    print("2. Registrar Estudiante")
    print("3. Crear Curso")
    print("4. Inscribir Estudiante en Curso")
    print("5. Agregar Evaluación a Curso")
    print("6. Registrar Calificación")
    print("7. Ver Reporte del Curso")
    print("0. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        nombre = input("Nombre del instructor: ")
        codigo = input("Código del instructor: ")
        instr = Instructor(nombre, codigo)
        instructores.append(instr)
        print("Instructor registrado.")

    elif opcion == "2":
        nombre = input("Nombre del estudiante: ")
        codigo = input("Código del estudiante: ")
        est = Estudiante(nombre, codigo)
        estudiantes.append(est)
        print("Estudiante registrado.")

    elif opcion == "3":
        if not instructores:
            print("Debe haber al menos un instructor registrado.")
        else:
            nombre = input("Nombre del curso: ")
            codigo = input("Código del curso: ")
            print("Instructores disponibles:")
            for i, instr in enumerate(instructores):
                print(i, "-", instr.nombre)
            idx = int(input("Seleccione el instructor: "))
            curso = Curso(nombre, codigo, instructores[idx])
            instructores[idx].cursos.append(curso)
            cursos.append(curso)
            print("Curso creado.")

    elif opcion == "4":
        if not cursos or not estudiantes:
            print("Debe haber cursos y estudiantes registrados.")
        else:
            print("Cursos disponibles:")
            for i, curso in enumerate(cursos):
                print(i, "-", curso.nombre)
            idx_curso = int(input("Seleccione el curso: "))

            print("Estudiantes disponibles:")
            for j, est in enumerate(estudiantes):
                print(j, "-", est.nombre)
            idx_est = int(input("Seleccione el estudiante: "))

            cursos[idx_curso].inscribir_estudiante(estudiantes[idx_est])
            print("Estudiante inscrito en el curso.")

    elif opcion == "5":
        if not cursos:
            print("No hay cursos registrados.")
        else:
            print("Cursos disponibles:")
            for i, curso in enumerate(cursos):
                print(i, "-", curso.nombre)
            idx_curso = int(input("Seleccione el curso: "))

            titulo = input("Título de la evaluación: ")
            puntos = int(input("Puntos totales: "))
            ev = Evaluacion(titulo, puntos)
            cursos[idx_curso].agregar_evaluacion(ev)
            print("Evaluación agregada.")

    elif opcion == "6":
        if not cursos:
            print("No hay cursos registrados.")
        else:
            print("Cursos disponibles:")
            for i, curso in enumerate(cursos):
                print(i, "-", curso.nombre)
            idx_curso = int(input("Seleccione el curso: "))

            curso = cursos[idx_curso]
            if not curso.evaluaciones:
                print("Este curso no tiene evaluaciones.")
            else:
                print("Evaluaciones del curso:")
                for j, ev in enumerate(curso.evaluaciones):
                    print(j, "-", ev.titulo)
                idx_ev = int(input("Seleccione la evaluación: "))

                print("Estudiantes inscritos:")
                for k, est in enumerate(curso.estudiantes):
                    print(k, "-", est.nombre)
                idx_est = int(input("Seleccione el estudiante: "))

                nota = float(input("Ingrese la nota: "))
                curso.evaluaciones[idx_ev].registrar_calificacion(curso.estudiantes[idx_est], nota)
                print("Calificación registrada.")

    elif opcion == "7":
        if not cursos:
            print("No hay cursos registrados.")
        else:
            print("Cursos disponibles:")
            for i, curso in enumerate(cursos):
                print(i, "-", curso.nombre)
            idx_curso = int(input("Seleccione el curso: "))

            curso = cursos[idx_curso]
            print(f"\n--- Reporte del curso {curso.nombre} ---")
            for est in curso.estudiantes:
                prom = curso.promedio_estudiante(est)
                if prom is not None:
                    print(f"{est.nombre}: {prom:.2f}%")
                else:
                    print(f"{est.nombre}: Sin notas registradas")

    elif opcion == "0":
        print("Saliendo del sistema...")
        break

    else:
        print("Opción no válida, intente de nuevo.")
