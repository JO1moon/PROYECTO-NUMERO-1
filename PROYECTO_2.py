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


