#Parte 3. Composición.#

class Espadas:
    def __init__(self, nombre, factor_daño_extra):
        self.nombre = nombre
        self.factor_daño_extra = factor_daño_extra

class Hechizos:
    def __init__(self, nombre, factor_daño_extra):
        self.nombre = nombre
        self.factor_daño_extra = factor_daño_extra

pool_armas = [
Espadas('Espada Larga', 1.6),
Espadas('Espada Corta', 1.3),
Espadas('Espadón', 1.9),
Hechizos('Bola de Fuego', 1.8),
Hechizos('Rayo', 1.5),
Hechizos('Tormenta de Hielo', 2.0),
]

#Parte 1. Implementación Básica y encapsulamiento.#

class Personaje:
    daño_base = 1.2
    total_personajes = 0
    def __init__(self, nombre, vida, nivel, ataque):
        self.nombre = nombre
        self._vida = vida
        self.nivel = nivel
        self.ataque = ataque
        self.estado = "Vivo"
        Personaje.total_personajes += 1
    def atacar(self, objetivo, arma):
        if self.estado == "Derrotado" or objetivo.estado == "Derrotado":
            return  #No puede atacar o ser atacado

        daño = self.ataque * self.daño_base

        if arma is not None:
            daño = self.ataque * self.daño_base * arma.factor_daño_extra 
            print(f"{self.nombre} ataca a {objetivo.nombre} con {arma.nombre}")
            objetivo.recibir_daño(daño)
        else: 
            print(f"{self.nombre} ataca a {objetivo.nombre} sin arma")
            objetivo.recibir_daño(daño)

    def recibir_daño(self, daño):
        self.vida -= daño
        if self.vida <= 0:
            self.estado = "Derrotado"
            return print(f"{self.nombre} ha sido derrotado.")
        return print(f"{self.nombre} ha recibido {daño} de daño, vida restante: {self.vida}.")
    
    def subir_de_nivel(self):
        self.nivel += 1
        self.ataque += 5  
        return print(f"{self.nombre} ha subido al nivel {self.nivel}. Ataque aumentado a {self.ataque}.")
    
    def esta_vivo(self):
        return self.estado == "Vivo"
    
    def mostrar_informacion(self):
        return print(f"Nombre: {self.nombre}, Vida: {self.vida}, Nivel: {self.nivel}, Ataque: {self.ataque}, Estado: {self.estado}.")
    
    @property
    def vida(self):
        return self._vida
    
    @vida.setter
    def vida(self, valor):  
        if valor < 0:
            self._vida = 0
            self.estado = "Derrotado"
            print(f"{self.nombre} ha sido derrotado.")
        else:
            self._vida = valor
    
    def __eq__(self, other):
            return self.nivel == other.nivel
        
#Parte 2. Herencia.#

class Guerrero(Personaje):
    def __init__(self, nombre, vida, nivel,ataque):
        super().__init__(nombre, vida, nivel,ataque)
        self.vida_inicial = vida
        self.furia = False
    
    def activar_furia(self):
        if self._vida <= self.vida_inicial * 0.1 and not self.furia:
            self.furia = True
            self.ataque += 10
            return print(f"{self.nombre} ha activado la furia! Ataque aumentado a {self.ataque}.")
        else:
            pass
    def atacar(self, objetivo, arma):
        if not isinstance(arma, Espadas):
            print(f"{self.nombre} solo puede usar espadas.")
            arma = None
            super().atacar(objetivo, arma)
        else:
            super().atacar(objetivo, arma)

class Mago(Personaje):
    def __init__(self, nombre, vida, nivel, ataque):
        super().__init__(nombre, vida, nivel, ataque)
        self.vida_inicial = vida
        self.pocion = False
    
    def usar_pocion(self, atacante):
        if self._vida <= self.vida_inicial * 0.2 and not self.pocion:
            self.pocion = True
            return print(f"{self.nombre} ha usado una poción! se a reducido el daño recibido.")
        else:
            pass

    def atacar(self, objetivo, arma):
        if not isinstance(arma, Hechizos):
            print(f"{self.nombre} solo puede usar hechizos.")
            arma = None
            super().atacar(objetivo, arma)
        else:
            super().atacar(objetivo, arma)

    def recibir_daño(self, daño):
        if self.pocion == True:
            daño_reducido = daño * 0.8
            super().recibir_daño(daño_reducido)
        else:
            super().recibir_daño(daño)

#Parte 4. Simulación de prueba:#

import random

class Batalla:
    MAX_TURNOS = 20
    
    def __init__(self, personaje1, personaje2):
        self.personaje1 = personaje1
        self.personaje2 = personaje2
        self.turnos = 0

    def sortear_arma(self):
        arma = random.choice(pool_armas)
        return arma 
        
        
    def validar_inicio_batalla(self):
        Estado = (self.personaje1 == self.personaje2)
        if Estado == True:
            print("¡Los personajes tienen el mismo nivel! La batalla puede iniciarse.")
            return True
        else:
            print("¡Los personajes tienen niveles diferentes! La batalla no puede iniciarse.")
            return False
    
    def ejecutar_ataque(self, atacante, defensor):
        """Ejecuta un turno de ataque"""
        # Activa efectos especiales
        if isinstance(atacante, Guerrero):
            atacante.activar_furia()
        if isinstance(defensor, Mago):
            defensor.usar_pocion(atacante)
        
        # Sortea arma
        arma = self.sortear_arma()
        print(f"{atacante.nombre} ha sorteado el arma: {arma.nombre}")
        
        # Ejecuta ataque
        atacante.atacar(defensor, arma)
    
    def iniciar_batalla(self):
        """Inicia la batalla automática por turnos"""
        if self.validar_inicio_batalla() == False:
            return None
        
        print(f"\n{'='*60}")
        print(f"¡INICIO DE LA BATALLA!")
        print(f"{self.personaje1.nombre} (Guerrero) vs {self.personaje2.nombre} (Mago)")
        print(f"{'='*60}\n")
        self.personaje1.mostrar_informacion()
        self.personaje2.mostrar_informacion()


        # Combate por turnos
        while (self.personaje1.estado == "Vivo" and self.personaje2.estado == "Vivo" 
               and self.turnos < self.MAX_TURNOS):
            
            self.turnos += 1
            print(f"\n--- TURNO {self.turnos} ---")
            
            # Personaje 1 ataca
            if self.personaje1.estado == "Vivo":
                self.ejecutar_ataque(self.personaje1, self.personaje2)
            
            # Verificar si personaje 2 fue derrotado
            if self.personaje2.estado == "Derrotado":
                break
            
            # Personaje 2 ataca
            if self.personaje2.estado == "Vivo":
                self.ejecutar_ataque(self.personaje2, self.personaje1)
            
            # Mostrar estados
            print(f"\n[Estado] {self.personaje1.nombre}: {self.personaje1.vida:.1f} HP | "
                  f"{self.personaje2.nombre}: {self.personaje2.vida:.1f} HP")
        
        # Resultado final
        print(f"\n{'='*60}")
        if self.personaje1.estado == "Derrotado":
            print(f"¡{self.personaje2.nombre} es el ganador! (Turnos: {self.turnos})")
            print(f"Total de personajes creados : {Personaje.total_personajes}")
        elif self.personaje2.estado == "Derrotado":
            print(f"¡{self.personaje1.nombre} es el ganador! (Turnos: {self.turnos})")
            print(f"Total de personajes creados : {Personaje.total_personajes}")
        elif self.turnos >= self.MAX_TURNOS:
            print(f"¡EMPATE! Se alcanzó el límite de {self.MAX_TURNOS} turnos")
            print(f"{self.personaje1.nombre}: {self.personaje1.vida:.1f} HP")
            print(f"{self.personaje2.nombre}: {self.personaje2.vida:.1f} HP")
            print(f"Total de personajes creados : {Personaje.total_personajes}")
        print(f"{'='*60}\n")
        
        return self.personaje1 if self.personaje2.estado == "Derrotado" else self.personaje2
    
#Simulacion#
Aragorn = Guerrero('Aragorn', 120, 4, 8)
Sarumam = Mago('Sarumam', 100, 4, 10)
combate = Batalla(Aragorn, Sarumam)
combate.iniciar_batalla()