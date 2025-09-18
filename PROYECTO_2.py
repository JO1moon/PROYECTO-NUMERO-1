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
