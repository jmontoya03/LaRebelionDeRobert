class ObjectiveSystem:
    
    def __init__(self, objetivos):
        self.objetivos = objetivos
        self.indice_actual = 0
        
    def obtener_objetivo(self):
        if self.indice_actual < len(self.objetivos):
            return self.objetivos[self.indice_actual]
        
        return "Captitulo Completado"
    
    def avanzar(self):
        if self.indice_actual < len(self.objetivos):
            self.indice_actual += 1
            
    def complatado(self):
        return self.indice_actual >= len(self.objetivos)
    
    def reiniciar(self):
        self.indice_actual = 0