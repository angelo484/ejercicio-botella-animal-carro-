from carro_deportivo import carro
class carro_deportivo (carro):
    def __init__ (self,modelo,color,motor,numero_puertas,capacidad_pasejo,tipo_combustible):
            super().__init__(modelo,color,motor,numero_puertas,capacidad_pasejo,tipo_combustible)
            self.lujoso="lujoso"
    def arranque (self):
        print("es la aceleracion que da el coche es muy rapida")
    def tipo_seguridad(self):
        print("es la seguridad que nos da el coche haci los accidentes ya que es muy rapido y es",self.lujoso)