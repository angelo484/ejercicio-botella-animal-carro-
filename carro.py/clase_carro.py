class carro:
    def _init_(self,modelo,color,motor,numero_puertas,capacidad_pasejo,tipo_combustible):
        self.modelo=modelo 
        self.color=color
        self.motor=motor 
        self.numero_puertas=numero_puertas
        self.capacidad_pasejo=capacidad_pasejo
        self.tipo_combustible=tipo_combustible
    
    def apagado (self):
        print("es cuando el coche esta apagado")
    def acelerado_frenado(self):
        print("es cuando arranca y desminuye la velocidad constantemente")
    def sistema_direccion(self):
        print("es la guia que nosotros tomamos ")
    def climatizacion(self):
        print("es la calidad de temperatura que uno desee")
    def luces(self):
        print("es la luz que mas nos adapta en la noche")
    def sistema_ventanas(self):
        print("la ventana tiene un mecanismo de bajado y subida ")
    def sietema_espejo(self):
        print("es una vista para evitar accidentes")