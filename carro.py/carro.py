class carro:
    def __init_(self,modelo,color,motor,numero_puertas,capacidad_pasejo,tipo_combustible):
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
        
class carro_deportivo (carro):
    def __init__(self,modelo,color,motor,numero_puertas,capacidad_pasejo,tipo_combustible):
        super().__init__(modelo,color,motor,numero_puertas,capacidad_pasejo,tipo_combustible)
        self.lujoso="lujoso"
    def arranque (self):
        print("es la aceleracion que da el coche es muy rapida")
    def tipo_seguridad(self):
        print("es la seguridad que nos da el coche haci los accidentes ya que es muy rapido y es",self.lujoso)
                
class carro_normal (carro):
    def __init__(self,modelo,color,motor,numero_puertas,capacidad_pasejo,tipo_combustible):
        super().__init__(modelo,color,motor,numero_puertas,capacidad_pasejo,tipo_combustible)
        self.normal="normal"
    def arranque (self):
        print("es la aceleracion que da el coche es moderada")
    def tipo_seguridad(self):
        print("es la seguridad que nos da el coche haci los accidentes ya que es un coche",self.normal)

class carro_camion (carro):
    def __init__(self,modelo,color,motor,numero_puertas,capacidad_pasejo,tipo_combustible):
        super().__init__(modelo,color,motor,numero_puertas,capacidad_pasejo,tipo_combustible)
        self.grande="grande"
    def arranque (self):
        print("es la aceleracion que da el coche es muy lenta pero con mucha fuerza")
    def tipo_seguridad(self):
        print("es la seguridad que nos da el coche haci los accidentes ya que es un coche",self.grande)
        
#codigo principal
print("carro deportivo")
Obj_deportivo=carro_deportivo("ferrari","rojo","v8","2","2 personas","gasolina")
Obj_deportivo.arranque()
Obj_deportivo.apagado()
Obj_deportivo.acelerado_frenado()
Obj_deportivo.sistema_direccion()
Obj_deportivo.climatizacion()
Obj_deportivo.tipo_seguridad()
Obj_deportivo.luces()
Obj_deportivo.sistema_ventanas()
Obj_deportivo.sistema_ventanas()

print("carro normal")
Obj_normal=carro_normal("Mini Van de carga ligera","Blanco","gasolina","4 o 5","2 a 7 personas","gasolina")
Obj_normal.arranque()
Obj_normal.apagado()
Obj_normal.acelerado_frenado()
Obj_normal.sistema_direccion()
Obj_normal.climatizacion()
Obj_normal.tipo_seguridad()
Obj_normal.luces()
Obj_normal.sistema_ventanas()
Obj_normal.sistema_ventanas()

print("carro camion")
Obj_camion=carro_camion("Camión recolector","negro","Diésel, de alto torque","2","2 personas","Diésel")
Obj_camion.arranque()
Obj_camion.apagado()
Obj_camion.acelerado_frenado()
Obj_camion.sistema_direccion()
Obj_camion.climatizacion()
Obj_camion.tipo_seguridad()
Obj_camion.luces()
Obj_camion.sistema_ventanas()
Obj_camion.sistema_ventanas()
