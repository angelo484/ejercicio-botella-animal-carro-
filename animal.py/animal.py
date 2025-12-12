class animal:
    def __init__(self,nombre,edad,habitat,dieta,tamaño,color):
        self.nombre = nombre
        self.edad = edad 
        self.habitat = habitat
        self.dieta = dieta
        self.tamaño = tamaño 
        self. color = color
    def moverse (self):
        print("los aniamles se mueven de diferentes formas segun su especie ")
    def comunicacion (self):
        print("los animales se comunican entre si de diferentes formas segun su especie ")
    def reproduccion (self):
        print("los animales se reproducen de diferentes formas segun su especie ")
    def alimentarse (self):
        print("los aniamles se aliamentan de diferentes formas segun su especie")
    def adaptacion (self):
        print("los animales se adaptan a su entorno de diferentes formas segun su especie ")
    def instintos (self):
        print(" los animales tiene diferentes instintos segun su especie ")
    def descanso (self):
        print("los animales descanse de diferentes formas ")
    def sueño (self):
        print("los animales duermen de diferentes formas segun su especie ")
    def interaccion_social (self):
        print("los animales interactuan socialmente de diferentes formas segun su esopecie ")
        
class mamifero (animal):
    def __init__(self,nombre,edad,habitat,dieta,tamaño,color):
        super().__init__(nombre,edad,habitat,dieta,tamaño,color)
        self.mamifero="mamifero"
    def moverse (self):
        print("los aniamles se mueven de diferentes formas segun su especie ")
    def alimentarse (self):
        print("los aniamles se aliamentan de diferentes formas segun su especie")
        
class ave (animal):
    def __init__(self,nombre,edad,habitat,dieta,tamaño,color):
        super().__init__(nombre,edad,habitat,dieta,tamaño,color)
        self.ave="ave"
    def moverse (self):
        print("los aniamles se mueven de diferentes formas segun su especie ")
    def alimentarse (self):
        print("los aniamles se aliamentan de diferentes formas segun su especie")
        
class reptil (animal):
    def __init__(self,nombre,edad,habitat,dieta,tamaño,color):
        super().__init__(nombre,edad,habitat,dieta,tamaño,color)
        self.reptil="reptil"
    def moverse (self):
        print("los aniamles se mueven de diferentes formas segun su especie ")
    def alimentarse (self):
        print("los aniamles se aliamentan de diferentes formas segun su especie")
        
class pez (animal):
    def _init__(self,nombre,edad,habitat,dieta,tamaño,color):
        super().__init__(nombre,edad,habitat,dieta,tamaño,color)
    def moverse (self):
        print("los aniamles se mueven de diferentes formas segun su especie ")
    def alimentarse (self):
        print("los aniamles se aliamentan de diferentes formas segun su especie")
        
class insecto (animal):
    def __init__(self,nombre,edad,habitat,dieta,tamaño,color):
        super().__init__(nombre,edad,habitat,dieta,tamaño,color)
    def moverse (self):
        print("los aniamles se mueven de diferentes formas segun su especie ")
    def alimentarse (self):
        print("los aniamles se aliamentan de diferentes formas segun su especie")
        
        
#codigo primcipal
print("mamifero")
obj_animal=mamifero("caballo","3 años","pradera","herbivoro","1.4 o 1.8 metros","marron")
obj_animal.moverse()
obj_animal.comunicacion()
obj_animal.reproduccion()
obj_animal.alimentarse()
obj_animal.adaptacion()
obj_animal.instintos()
obj_animal.descanso()
obj_animal.sueño()
obj_animal.interaccion_social()

print("ave")
obj_animal=ave("pato","5 años","lago","omnivoro","40 cm","verde")
obj_animal.moverse()
obj_animal.comunicacion()
obj_animal.reproduccion()
obj_animal.alimentarse()
obj_animal.adaptacion()
obj_animal.instintos()
obj_animal.descanso()
obj_animal.sueño()
obj_animal.interaccion_social()

print("reptil")
obj_animal=reptil("cocodrilo","30 años","rios","carnivoro","2 a 4 metros","verde oscuro")
obj_animal.moverse()
obj_animal.comunicacion()
obj_animal.reproduccion()
obj_animal.alimentarse()
obj_animal.adaptacion()
obj_animal.instintos()
obj_animal.descanso()
obj_animal.sueño()
obj_animal.interaccion_social()

print("pez")
obj_animal=pez("pez tropical","1 año","agua dulce","omnivoro","10 cm","varios colores")
obj_animal.moverse()
obj_animal.comunicacion()
obj_animal.reproduccion()
obj_animal.alimentarse()
obj_animal.adaptacion()
obj_animal.instintos()
obj_animal.descanso()
obj_animal.sueño()
obj_animal.interaccion_social()

print("insecto")
obj_animal=insecto("escarabajo","1 año","bosque","frutas","10 cm","negro ")
obj_animal.moverse()
obj_animal.comunicacion()
obj_animal.reproduccion()
obj_animal.alimentarse()
obj_animal.adaptacion()
obj_animal.instintos()
obj_animal.descanso()
obj_animal.sueño()
obj_animal.interaccion_social()