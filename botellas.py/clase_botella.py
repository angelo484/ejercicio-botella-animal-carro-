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