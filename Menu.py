import os


class numeroAbsoluto:

    # este metodo inicia los atributos
    def __init__(self):
        self.numero = 0
        self.absoluto = 0

    # el siguiente metodo hace la operacion
    def evaluarNumero(self):
        self.numero = raw_input("Introduzca un valor: ")
        if (int(self.numero) >= 0):
            print "El valor absoluto es: ", self.numero
        else:
            self.absoluto = int(self.numero) * (-1)
            print "El valor absoluto es: ", self.absoluto
        raw_input("presione <<ENTER>> para volver al menu principal")


class Operacion:

    def __init__(self):
        self.A = 0
        self.B = 0
        self.C = 0
        self.D = 0

    def calcular(self):
        self.A = raw_input("Introduzca un numero: ")
        self.B = raw_input("Introduzca un numero: ")
        self.C = raw_input("Introduzca un numero: ")
        self.D = raw_input("Introduzca un numero: ")
        if ((int(self.B) == 0) or (int(self.D) == 0)):
            print "Indefinido"
        else:
            if((int(self.A) / int(self.B)) == (int(self.C) / int(self.D))):
                print "SI"
            else:
                print "NO"
        raw_input("presione <<ENTER>> para volver al menu principal")


class calculoDeCat:
    # Iniciador de los atributos generales

    def __init__(self):
        self.numeroX = 0
        self.CAT = 0
        self.numeroA = 0
        self.numeroB = 0
        self.numeroC = 0
        self.numeroD = 0

    # metodo para verificar los datos
    def validarDatos(self):
        self.numeroX = int(raw_input("digite el valor de X: "))
        self.numeroA = int(raw_input("digite el valor de A: "))
        self.numeroB = int(raw_input("digite el valor de B: "))
        self.numeroC = int(raw_input("digite el valor de C: "))
        self.numeroD = int(raw_input("digite el valor de D: "))
        if (self.numeroX > 0):
            (self.CAT) = (self.numeroA + self.numeroB) * (self.numeroC + self.numeroD)
        elif (self.numeroX == 0):
            (self.CAT) = (self.numeroA + self.numeroB) / (self.numeroC + self.numeroD)
        else:
            (self.CAT) = (self.numeroA + self.numeroB) - (self.numeroC + self.numeroD)
        print "El valor de CAT es: ", self.CAT
        raw_input("presione <<ENTER>> para volver al menu principal")


class calculoEcuacionCuadratica:

    def __init__(self):
        self.raiz = 0
        self.valorX1 = 0
        self.valorX2 = 0
        self.numeroA = 0
        self.numeroB = 0
        self.numeroC = 0

    # metodo para verificar los datos
    def realizarCalculos(self):
        self.numeroA = float(raw_input("digite el valor de A: "))
        self.numeroB = float(raw_input("digite el valor de B: "))
        self.numeroC = float(raw_input("digite el valor de C: "))

        if (self.numeroA == 0):
            print "Error: Inposible se divide por cero"
        else:
            self.raiz = (self.numeroB ** 2) - (4 * (self.numeroA * self.numeroC))
            if (self.raiz < 0):
                print "Error: Inposible, raiz negativa"
            elif (self.raiz == 0):
                self.valorX1 = (-1 * self.numeroB) / (2 * self.numeroA)
                print "La solucion unica es X1 =  ", self.valorX1
            else:
                self.valorX1 = ((-1 * self.numeroB) - ((self.raiz))) / (2 * self.numeroA)
                self.valorX2 = ((-1 * self.numeroB) + ((self.raiz))) / (2 * self.numeroA)
                print "Las dos soluciones reales son:"
                print "X1 = ", self.valorX1
                print "X2 = ", self.valorX2
        raw_input("presione <<ENTER>> para volver al menu principal")


class numeros:

    # atributos de la clase
    def __init__(self):
        self.numero = 0
        self.calculo = 0

        #metodo de la clase que realiza el calculo
    def calcular(self):
        self.numero = float(raw_input("introduzca un numero: "))
        if (self.numero > 100):
            self.calculo = self.numero + 20
            print self.calculo
        else:
            if (self.numero == 100):
                self.calculo = self.numero + 1
                print self.calculo
            else:
                self.calculo = self.numero - 20
                print self.calculo
        raw_input("presione <<ENTER>> para volver al menu principal")


class mayorymenor:

    # declaracion de los atributos de la clase
    def __init__(self):
        self.menor = 0
        self.mayor = 0
        self.numero = 0
        self.cont = 0

    #metodo calcular cual es el mayor y el menor
    def calcular(self):
        self.numero = float(raw_input("Introduzca un numero: "))
        self.menor = self.numero
        self.mayor = self.numero
        while (int(self.cont < 2)):
            self.numero = float(raw_input("Introduzca un numero: "))
            if (self.numero < self.menor):
                self.menor = self.numero
            if (self.numero > self.mayor):
                self.mayor = self.numero
            self.cont = int(self.cont) + 1
        print "El numero menor es: ", self.menor
        print "El numero mayor es: ", self.mayor
        raw_input("presione <<ENTER>> para volver al menu principal")


class prestamo:

    # declaracion de los atributos de la clase
    def __init__(self):
        self.adeudado = 0
        self.pagado = 0
        self.estado = 0
        self.estado1 = 0

    # metodo que determina el estado de prestamo
    def determinarEstado(self):
        self.adeudado = float(raw_input("Introduzca el monto adeudado: "))
        self.pagado = float(raw_input("Introduzca el monto pagado: "))
        if (self.adeudado == self.pagado):
            print "El cliente no debe nada y a pagado todas sus facturas"
        else:
            if (self.adeudado < self.pagado):
                self.estado = self.pagado - self.adeudado
                print "usted tiene un credito de: ", self.estado
            else:
                self.estado = self.adeudado - self.pagado
                self.estado1 = (self.estado * 0.03) + self.estado
                print "usted tiene una deuda pendiente de: ", self.estado1
        raw_input("presione <<ENTER>> para volver al menu principal")


class queEs:

    # atrubutos de la clase
    def __init__(self):
        self.caracter = 0

    #metodo para ver si es vocal o numero
    def validarCaracter(self):
        self.caracter = raw_input("introduzca un caracter: ")
        if ((self.caracter == "a") or (self.caracter == "e") or (self.caracter == "i") or (self.caracter == "o") or (self.caracter == "u")):
            print "Es una vocal"
        else:
            if ((self.caracter == "A") or (self.caracter == "E") or (self.caracter == "I") or (self.caracter == "O") or (self.caracter == "U")):
                print "Es una vocal"
            else:
                if ((self.caracter == "0") or (self.caracter == "1") or (self.caracter == "2") or (self.caracter == "3") or (self.caracter == "4") or (self.caracter == "5") or (self.caracter == "6") or (self.caracter == "7") or (self.caracter == "8") or (self.caracter == "9")):
                    print "Es un numero"
                else:
                    print "No es un numero ni una vocal"
        raw_input("presione <<ENTER>> para volver al menu principal")


class sueldo:

    #declaracion de los atributos
    def __init__(self):
        self.nombre = ""
        self.rata = 0
        self.horasTrabajadas = 0
        self.sueldo = 0

    #declaracion del metodo para calcular el sueldo del empleado
    def calcularSueldo(self):
        self.nombre = raw_input("Introduzca el nombre: ")
        self.rata = float(raw_input("Introduzca la rata por hora: "))
        self.horasTrabajadas = float(raw_input("Introduzca la cantidad de horas trabajadas: "))
        if (self.horasTrabajadas <= 40):
            self.sueldo = self.rata * self.horasTrabajadas
            print "Nombre del empleado: ", self.nombre
            print "Sueldo del empleado: Bl/", self.sueldo
        else:
            self.sueldo = ((((40 * self.rata) + (self.horasTrabajadas - 40)) * self.rata) * 1.5)
            print "Nombre del empleado: ", self.nombre
            print "Sueldo del empleado: Bl/", self.sueldo
        raw_input("presione <<ENTER>> para volver al menu principal")


class Menu:

    def __init__(self):
        self.eleccion = 0

    def hacerMenu(self):
        print "    TALLER 3"
        print "    1- Calcular valor absoluto"
        print "    2- Realizar operacion"
        print "    3- Calcular CAT"
        print "    4- Encontrar las raices de una ecuacion cuadratica"
        print "    5- Numeros"
        print "    6- Calcular mayor y menor de tres numeros"
        print "    7- Prestamo"
        print "    8- Determinar si es una vocal o un numero"
        print "    9- Calcular sueldo de un empleado"
        print "    0- Salir"
        self.eleccion = raw_input("    Escoja una opcion: ")
        while (self.eleccion != "0"):
            if (self.eleccion == "1"):
                os.system('cls')
                objetoAbsoluto = numeroAbsoluto()
                objetoAbsoluto.evaluarNumero()
            elif (self.eleccion == "2"):
                os.system('cls')
                objetoOperacion = Operacion()
                objetoOperacion.calcular()
            elif (self.eleccion == "3"):
                os.system('cls')
                objetoCAT = calculoDeCat()
                objetoCAT.validarDatos()
            elif (self.eleccion == "4"):
                os.system('cls')
                objetoCAT = calculoEcuacionCuadratica()
                objetoCAT.realizarCalculos()
            elif (self.eleccion == "5"):
                os.system('cls')
                objetoNumero = numeros()
                objetoNumero.calcular()
            elif (self.eleccion == "6"):
                os.system('cls')
                objetoMayor = mayorymenor()
                objetoMayor.calcular()
            elif (self.eleccion == "7"):
                os.system('cls')
                objetoPrestamo = prestamo()
                objetoPrestamo.determinarEstado()
            elif (self.eleccion == "8"):
                os.system('cls')
                objetoQue = queEs()
                objetoQue.validarCaracter()
            elif (self.eleccion == "9"):
                os.system('cls')
                objetoSueldo = sueldo()
                objetoSueldo.calcularSueldo()
            else:
                os.system('cls')
                raw_input("Error: esta fuera del rango presiona <<ENTER>> para volver a intentarlo")
            os.system('cls')
            print "    TALLER 3"
            print "    1- Calcular valor absoluto"
            print "    2- Realizar operacion"
            print "    3- Calcular CAT"
            print "    4- Encontrar las raices de una ecuacion cuadratica"
            print "    5- Numeros"
            print "    6- Calcular mayor y menor de tres numeros"
            print "    7- Prestamo"
            print "    8- Determinar si es una vocal o un numero"
            print "    9- Calcular sueldo de un empleado"
            print "    0- Salir"
            self.eleccion = raw_input("    Escoja una opcion: ")

objetoMenu = Menu()
objetoMenu.hacerMenu()
