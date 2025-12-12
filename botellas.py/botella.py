class botella:
    def __init__(self, material, capacidad, forma, diseño, tapa, grabados):
        self.material = material
        self.capacidad = capacidad
        self.forma=forma
        self.diseño=diseño
        self.tapa=tapa
        self.grabados=grabados
    def contener_liquido(self):
        print("En este recipiente se agrega :agua y bebidas energizantes ")
    def facilitar_vertido(self):
        print("En este recipiente es fácil vertir")
    def cierre_hermetico(self):
        print("Es este recipiente que es complicado que se riegue")
    def manejo(self):
        print("Estas botellas tienen buena distribucion de su producto ")
    def compatibilidad_bebidas_calientes_frias(self):
        print("Las bebidas tienen que estar en su clima adecuado, como los clientes lo deseen")
    def reutilizacion(self):
        print("La reutilización es el recipiente ya utilizado anteriormente para darle otra funcion")
    

class botella_vidrio (botella):
    def __init__(self, material, capacidad, forma, diseño, tapa, grabados):
        super().__init__(material, capacidad, forma, diseño, tapa, grabados)
        self.fragil="fragil"
    def transparencia(self):
        print("Es un recipiente que es visible el contenido ")
    def transporte(self):
        print("Es muy riesgoso destribuirla por los golpes de la carretera ya que es", self.fragil)
        
class botella_plastico(botella):
    def __init__(self, material, capacidad, forma, diseño, tapa, grabados):
        super().__init__(material, capacidad, forma, diseño, tapa, grabados)
        self.resistente="resistente"
    def transparencia(self):
        print("Este envase puede ser transparente o de colores ")
    def transporte(self):
        print("Es muy adaptable a las carreteras ya que es muy", self.resistente)

#Codigo principal
print("BOTELLA DE PLÁSTICO")
Obj_plastico=botella_plastico("plastico","490ml","cilindro","envuelta en diamante","negro","sin grabados")
Obj_plastico.contener_liquido()
Obj_plastico.contener_liquido()
Obj_plastico.facilitar_vertido()
Obj_plastico.cierre_hermetico()
Obj_plastico.transporte()
Obj_plastico.manejo()
Obj_plastico.compatibilidad_bebidas_calientes_frias()
Obj_plastico.reutilizacion()
Obj_plastico.transparencia()

print("BOTELLA DE VIDRIO")
Obj_vidrio=botella_vidrio("Vidrio", "500ml","larga y redonda","envuelta en una placa de oro","azul","logo")
Obj_vidrio.contener_liquido()
Obj_vidrio.facilitar_vertido()
Obj_vidrio.cierre_hermetico()
Obj_vidrio.transporte()
Obj_vidrio.manejo()
Obj_vidrio.compatibilidad_bebidas_calientes_frias()
Obj_vidrio.reutilizacion()
Obj_vidrio.transparencia()
