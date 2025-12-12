from carro_camion import carro
class carro_camion (carro):
    def __init__(self,modelo,color,motor,numero_puertas,capacidad_pasejo,tipo_combustible):
            super().__init__(modelo,color,motor,numero_puertas,capacidad_pasejo,tipo_combustible)
            self.grande="grande"
    def arranque (self):
        print("es la aceleracion que da el coche es muy lenta pero con mucha fuerza")
    def tipo_seguridad(self):
        print("es la seguridad que nos da el coche haci los accidentes ya que es un coche",self.grande)