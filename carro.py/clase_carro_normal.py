from carro_normal import carro
class carro_normal (carro):
    def __init__(self,modelo,color,motor,numero_puertas,capacidad_pasejo,tipo_combustible):
            super().__init__(modelo,color,motor,numero_puertas,capacidad_pasejo,tipo_combustible)
            self.normal="normal"
    def arranque (self):
        print("es la aceleracion que da el coche es moderada")
    def tipo_seguridad(self):
        print("es la seguridad que nos da el coche haci los accidentes ya que es un coche",self.normal)