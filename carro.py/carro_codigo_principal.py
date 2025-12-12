from clase_carro_deportivo import carro_deportivo
from clase_carro_normal import carro_normal
from clase_carro_camion import carro_camion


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