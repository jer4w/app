class Estudiante:
    def __init__(self, nombre, edad, identificacion, correo):
        self.nombre = nombre
        self.edad = edad
        self.identificacion = identificacion
        self.correo = correo
        self.notas = []  # Lista para guardar las notas
    
    def agregar_nota(self, nota):
        """Agrega una nota al estudiante"""
        if nota >= 0 and nota <= 5:  # Validación básica de nota
            self.notas.append(nota)
            return True
        return False
    
    def calcular_promedio(self):
        """Calcula el promedio de las notas del estudiante"""
        if len(self.notas) == 0:
            return 0
        
        suma = 0
        for nota in self.notas:
            suma = suma + nota
        
        promedio = suma / len(self.notas)
        return promedio
    
    def obtener_info(self):
        """Retorna la información del estudiante"""
        info = f"Nombre: {self.nombre}\n"
        info = info + f"Edad: {self.edad}\n"
        info = info + f"ID: {self.identificacion}\n"
        info = info + f"Correo: {self.correo}\n"
        info = info + f"Notas: {self.notas}\n"
        info = info + f"Promedio: {self.calcular_promedio():.2f}"
        return info
    
    def editar_info(self, nombre, edad, correo):
        """Edita la información del estudiante"""
        self.nombre = nombre
        self.edad = edad
        self.correo = correo