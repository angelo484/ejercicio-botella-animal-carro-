from clase_botella import botella
class botella_vidrio (botella):
    def __init__(self, material, capacidad, forma, diseño, tapa, grabados):
        super().__init__(material, capacidad, forma, diseño, tapa, grabados)
        self.fragil="fragil"
    def transparencia(self):
        print("Es un recipiente que es visible el contenido ")
    def transporte(self):
        print("Es muy riesgoso destribuirla por los golpes de la carretera ya que es", self.fragil)