from estudiantes import Estudiante
from cursos import Curso


class SistemaAcademico:
    def __init__(self):
        self.estudiantes = []  # Lista de todos los estudiantes
        self.cursos = []      # Lista de todos los cursos
    
    def registrar_estudiante(self, nombre, edad, identificacion, correo):
       
        for estudiante in self.estudiantes:
            if estudiante.identificacion == identificacion:
                return False
        
        nuevo_estudiante = Estudiante(nombre, edad, identificacion, correo)
        self.estudiantes.append(nuevo_estudiante)
        return True
    
    def consultar_estudiantes(self):
        # Muestra todos los estudiantes registrados
        
        if len(self.estudiantes) == 0:
            print("No hay estudiantes registrados")
            return
        
        print("\n--- LISTA DE ESTUDIANTES REGISTRADOS ---")
        for estudiante in self.estudiantes:
            print(f"- {estudiante.nombre} (ID: {estudiante.identificacion})")
    
    def obtener_estudiante_por_id(self, identificacion):
        """Busca un estudiante por su ID"""
        for estudiante in self.estudiantes:
            if estudiante.identificacion == identificacion:
                return estudiante
        return None
    
    def editar_estudiante(self, identificacion, nombre, edad, correo):
        # aquipodemos editar a los estudiantes con nuevos datos
        estudiante = self.obtener_estudiante_por_id(identificacion)
        if estudiante:
            estudiante.editar_info(nombre, edad, correo)
            return True
        return False
    
    def eliminar_estudiante(self, identificacion):
                                                        # aqui se elimina al estudiante
        for i in range(len(self.estudiantes)):
            if self.estudiantes[i].identificacion == identificacion:
                # Crear nueva lista sin el estudiante eliminado
                nueva_lista = []
                for j in range(len(self.estudiantes)):
                    if j != i:
                        nueva_lista.append(self.estudiantes[j])
                self.estudiantes = nueva_lista
                return True
        return False
    
    def crear_curso(self, nombre, codigo):
        #crear un curso
        
        # Verificar que no exista ya un curso con ese código
        for curso in self.cursos:
            if curso.codigo == codigo:
                return False
        
        nuevo_curso = Curso(nombre, codigo)
        self.cursos.append(nuevo_curso)
        return True
    
    def obtener_curso_por_codigo(self, codigo):
        """Busca un curso por su código"""
        for curso in self.cursos:
            if curso.codigo == codigo:
                return curso
        return None
    
    def menu_principal(self):
        #inicio del sistema
        while True:
            print("\n" + "="*50)
            print("    SISTEMA DE GESTIÓN ACADÉMICA")
            print("="*50)
            print("1. Gestión de Estudiantes")
            print("2. Gestión de Cursos")
            print("3. Salir")
            
            opcion = input("\nSeleccione una opción: ")
            
            if opcion == "1":
                self.menu_estudiantes()
            elif opcion == "2":
                self.menu_cursos()
            elif opcion == "3":
                print("¡Gracias por usar el sistema!")
                break
            else:
                print("Opción no válida")
    
    def menu_estudiantes(self):
        #registro de estudiantes
        while True:
            print("\n--- GESTIÓN DE ESTUDIANTES ---")
            print("1. Registrar estudiante")
            print("2. Consultar estudiantes")
            print("3. Editar estudiante")
            print("4. Eliminar estudiante")
            print("5. Ver información detallada")
            print("6. Volver al menú principal")
            
            opcion = input("\nSeleccione una opción: ")
            
            if opcion == "1":
                nombre = input("Nombre: ")
                edad = int(input("Edad: "))
                identificacion = input("Número de identificación: ")
                correo = input("Correo electrónico: ")
                
                if self.registrar_estudiante(nombre, edad, identificacion, correo):
                    print("Estudiante registrado exitosamente")
                else:
                    print("Error: Ya existe un estudiante con esa identificación")
            
            elif opcion == "2":
                self.consultar_estudiantes()
            
            elif opcion == "3":
                identificacion = input("ID del estudiante a editar: ")
                estudiante = self.obtener_estudiante_por_id(identificacion)
                if estudiante:
                    print(f"Datos actuales: {estudiante.nombre}, {estudiante.edad}, {estudiante.correo}")
                    nombre = input("Nuevo nombre: ")
                    edad = int(input("Nueva edad: "))
                    correo = input("Nuevo correo: ")
                    
                    if self.editar_estudiante(identificacion, nombre, edad, correo):
                        print("Estudiante editado exitosamente")
                else:
                    print("Estudiante no encontrado")
            
            elif opcion == "4":
                identificacion = input("ID del estudiante a eliminar: ")
                if self.eliminar_estudiante(identificacion):
                    print("Estudiante eliminado exitosamente")
                else:
                    print("Estudiante no encontrado")
            
            elif opcion == "5":
                identificacion = input("ID del estudiante: ")
                estudiante = self.obtener_estudiante_por_id(identificacion)
                if estudiante:
                    print("\n" + estudiante.obtener_info())
                else:
                    print("Estudiante no encontrado")
            
            elif opcion == "6":
                break
            else:
                print("Opción no válida")
    
    def menu_cursos(self):
        #gestión para los cursos
        while True:
            print("\n--- GESTIÓN DE CURSOS ---")
            print("1. Crear curso")
            print("2. Inscribir estudiante a curso")
            print("3. Mostrar estudiantes de un curso")
            print("4. Registrar nota")
            print("5. Generar reporte de curso")
            print("6. Eliminar estudiante de curso")
            print("7. Volver al menú principal")
            
            opcion = input("\nSeleccione una opción: ")
            
            if opcion == "1":
                nombre = input("Nombre del curso: ")
                codigo = input("Código del curso: ")
                
                if self.crear_curso(nombre, codigo):
                    print("Curso creado exitosamente")
                else:
                    print("Error: Ya existe un curso con ese código")
            
            elif opcion == "2":
                codigo_curso = input("Código del curso: ")
                id_estudiante = input("ID del estudiante: ")
                
                curso = self.obtener_curso_por_codigo(codigo_curso)
                estudiante = self.obtener_estudiante_por_id(id_estudiante)
                
                if curso and estudiante:
                    if curso.inscribir_estudiante(estudiante):
                        print("Estudiante inscrito exitosamente")
                    else:
                        print("Error: El estudiante ya está inscrito en este curso")
                else:
                    print("Curso o estudiante no encontrado")
            
            elif opcion == "3":
                codigo_curso = input("Código del curso: ")
                curso = self.obtener_curso_por_codigo(codigo_curso)
                if curso:
                    curso.mostrar_estudiantes()
                else:
                    print("Curso no encontrado")
            
            elif opcion == "4":
                codigo_curso = input("Código del curso: ")
                id_estudiante = input("ID del estudiante: ")
                nota = float(input("Nota (0-5): "))
                
                curso = self.obtener_curso_por_codigo(codigo_curso)
                if curso:
                    if curso.registrar_nota_estudiante(id_estudiante, nota):
                        print("Nota registrada exitosamente")
                    else:
                        print("Error: Estudiante no encontrado en el curso o nota inválida")
                else:
                    print("Curso no encontrado")
            
            elif opcion == "5":
                codigo_curso = input("Código del curso: ")
                nota_minima = float(input("Nota mínima aprobatoria (ej: 3.0): "))
                
                curso = self.obtener_curso_por_codigo(codigo_curso)
                if curso:
                    curso.generar_reporte(nota_minima)
                else:
                    print("Curso no encontrado")
            
            elif opcion == "6":
                codigo_curso = input("Código del curso: ")
                id_estudiante = input("ID del estudiante: ")
                
                curso = self.obtener_curso_por_codigo(codigo_curso)
                if curso:
                    if curso.eliminar_estudiante(id_estudiante):
                        print("Estudiante eliminado del curso")
                    else:
                        print("Estudiante no encontrado en el curso")
                else:
                    print("Curso no encontrado")
            
            elif opcion == "7":
                break
            else:
                print("Opción no válida")


# Función principal para ejecutar el sistema
def main():
    sistema = SistemaAcademico()
    sistema.menu_principal()

# Ejecutar el programa
if __name__ == "__main__":
    main()