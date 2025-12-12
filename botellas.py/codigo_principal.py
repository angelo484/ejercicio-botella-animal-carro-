from clase_botella_vidrio import botella_vidrio
from clase_botella_plastico import botella_plastico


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
