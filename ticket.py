import datetime

class ticket:
  def __init__(self, id_ticket, nombre, descripcion, prioridad):
    self.id = id_ticket
    self.nombre = nombre
    self.descripcion = descripcion
    self.prioridad = prioridad
    
    self.estado = "Pendiente"
    self.solucion = None