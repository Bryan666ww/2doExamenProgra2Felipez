class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad


class Cabina:
    def __init__(self, nro_cabina):
        self.nro_cabina = nro_cabina
        self.personas = []                 
    def agregarPrimeraPersona(self, persona):
        if len(self.personas) == 0:
            self.personas.append(persona)
        else:
            print(f"La cabina {self.nro_cabina} ya tiene personas.")

    def agregarPersona(self, persona):
        if len(self.personas) < 10:
            self.personas.append(persona)
        else:
            print("La cabina está llena")

    def calcularIngresoCabina(self):
        ingreso = 0
        for p in self.personas:
            if p.edad < 25 or p.edad > 60:
                ingreso += 1.5   
            else:
                ingreso += 3    
        return ingreso

   
    def calcularIngresoRegular(self):
        ingreso = 0
        for p in self.personas:
            if 25 <= p.edad <= 60:
                ingreso += 3
        return ingreso

    def cumpleReglas(self):
       
        if len(self.personas) > 10:
            return False
        for p in self.personas:
            if p.edad < 0:
                return False
        return True


class Linea:
    def __init__(self, color):
        self.color = color
        self.cabinas = []               

   
    def agregarCabina(self, cabina):
        self.cabinas.append(cabina)

    def verificarReglas(self):
        for c in self.cabinas:
            if not c.cumpleReglas():
                return False
        return True

    def calcularIngresoLinea(self):
        total = 0
        for c in self.cabinas:
            total += c.calcularIngresoCabina()
        return total
 
    def ingresoRegular(self):
        total = 0
        for c in self.cabinas:
            total+=c.calcularIngresoRegular()
        return total


class Teleferico:
    def __init__(self):
        self.lineas = []    

    def agregarLinea(self, linea):
        self.lineas.append(linea)

    
    def verificarReglasTodas(self):
        for l in self.lineas:
            if not l.verificarReglas():
                return False
        return True

    
    def ingresoTotal(self):
        total = 0
        for l in self.lineas:
            total += l.calcularIngresoLinea()
        return total

    
    def lineaMayorIngresoRegular(self):
        if not self.lineas:
            return None

        mayor = self.lineas[0]
        for l in self.lineas[1:]:
            if l.ingresoRegular() > mayor.ingresoRegular():
                mayor = l
        return mayor

if __name__ == "__main__":


    t = Teleferico()

    amarillo = Linea("Amarillo")
    rojo = Linea("Rojo")
    verde = Linea("Verde")

    #ag
    t.agregarLinea(amarillo)
    t.agregarLinea(rojo)
    t.agregarLinea(verde)

    #cre
    c1 = Cabina(1)
    c2 = Cabina(2)
    c3 = Cabina(3)

    #agr p
    amarillo.agregarCabina(c1)
    amarillo.agregarCabina(c2)

    #agr r
    rojo.agregarCabina(c3)

    #p
    p1 = Persona("Ana", 20)   
    p2 = Persona("Luis", 30)  
    p3 = Persona("Mario", 70) 

    # a
    c1.agregarPrimeraPersona(p1)

    # ag + p
    c1.agregarPersona(p2)
    c2.agregarPrimeraPersona(p3)

    # c t
    print("Ingreso total:", t.ingresoTotal())

    # d
    linea_max = t.lineaMayorIngresoRegular()
    print("Línea con más ingreso regular:", linea_max.color)
