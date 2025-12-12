from clase_botella import botella
class botella_plastico(botella):
    def __init__(self, material, capacidad, forma, diseño, tapa, grabados):
        super().__init__(material, capacidad, forma, diseño, tapa, grabados)
        self.resistente="resistente"
    def transparencia(self):
        print("Este envase puede ser transparente o de colores ")
    def transporte(self):
        print("Es muy adaptable a las carreteras ya que es muy", self.resistente)