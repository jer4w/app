class Curso:
    def __init__(self, nombre, codigo):
        self.nombre = nombre
        self.codigo = codigo
        self.estudiantes_inscritos = []  # Lista de estudiantes en el curso
    
    def inscribir_estudiante(self, estudiante):
        """Inscribe un estudiante al curso"""
        # Verificar que no esté ya inscrito
        for est in self.estudiantes_inscritos:
            if est.identificacion == estudiante.identificacion:
                return False  # Ya está inscrito
        
        self.estudiantes_inscritos.append(estudiante)
        return True
    
    def eliminar_estudiante(self, identificacion):
        """Elimina un estudiante del curso"""
        for i in range(len(self.estudiantes_inscritos)):
            if self.estudiantes_inscritos[i].identificacion == identificacion:
                # Crear nueva lista sin el estudiante eliminado
                nueva_lista = []
                for j in range(len(self.estudiantes_inscritos)):
                    if j != i:
                        nueva_lista.append(self.estudiantes_inscritos[j])
                self.estudiantes_inscritos = nueva_lista
                return True
        return False
    
    def mostrar_estudiantes(self):
        """Muestra todos los estudiantes inscritos en el curso"""
        if len(self.estudiantes_inscritos) == 0:
            print(f"No hay estudiantes inscritos en el curso {self.nombre}")
            return
        
        print(f"\n--- Estudiantes del curso {self.nombre} ({self.codigo}) ---")
        for estudiante in self.estudiantes_inscritos:
            print(f"- {estudiante.nombre} (ID: {estudiante.identificacion})")
    
    def obtener_estudiante_por_id(self, identificacion):
        """Busca un estudiante por su ID en el curso"""
        for estudiante in self.estudiantes_inscritos:
            if estudiante.identificacion == identificacion:
                return estudiante
        return None
    
    def registrar_nota_estudiante(self, identificacion, nota):
        """Registra una nota para un estudiante específico"""
        estudiante = self.obtener_estudiante_por_id(identificacion)
        if estudiante:
            return estudiante.agregar_nota(nota)
        return False
    
    def generar_reporte(self, nota_minima):
        """Genera reporte de estudiantes aprobados y reprobados"""
        if len(self.estudiantes_inscritos) == 0:
            print("No hay estudiantes para generar reporte")
            return
        
        aprobados = []
        reprobados = []
        
        for estudiante in self.estudiantes_inscritos:
            promedio = estudiante.calcular_promedio()
            if promedio >= nota_minima:
                aprobados.append(estudiante)
            else:
                reprobados.append(estudiante)
        
        print(f"\n--- REPORTE DEL CURSO {self.nombre} ---")
        print(f"Nota mínima aprobatoria: {nota_minima}")
        
        print(f"\nESTUDIANTES APROBADOS ({len(aprobados)}):")
        for estudiante in aprobados:
            print(f"- {estudiante.nombre}: {estudiante.calcular_promedio():.2f}")
        
        print(f"\nESTUDIANTES REPROBADOS ({len(reprobados)}):")
        for estudiante in reprobados:
            print(f"- {estudiante.nombre}: {estudiante.calcular_promedio():.2f}")