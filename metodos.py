from tkinter import END

trabajoresBd = []

VisitantesBd = []
RecaudadoBd = 0

VentasBd = []
VendidosBd = 0

IntentosM = 0
CorrectosM=0

rangoI=0
rangoCorrectos=[]
rangoIncorrectos=[]
rangoNumeros=[]

nums=[]
suma=0

numsHastaLimite=[]
sumaLimite=0

trabajoresBd = []
pagosBd = []

#1
def calcularAumento (self):
    global trabajoresBd
    nombreT = self.nombre.get()
    sueldo = self.sueldo.get()

    if nombreT.strip()== "" or nombreT.isdigit()  or nombreT== "Ingrese un nombre válido":
        self.nombre.delete(0, END)
        self.nombre.insert(0, "Ingrese un nombre válido")
        self.sueldo.delete(0, END)
        return
    if sueldo.strip()== "" or not es_numero(sueldo) or  sueldo == "Ingrese un sueldo válido":
        self.sueldo.delete(0, END)
        self.sueldo.insert(0, "Ingrese un sueldo válido")
        self.nombre.delete(0, END)
        return
    else:
        sueldo = float(sueldo)
        if sueldo < 0:
            self.sueldo.delete(0, END)
            self.sueldo.insert(0, "Ingrese un sueldo válido")
            self.nombre.delete(0, END)
            return
        if sueldo < 4000:
            aumento = sueldo * 0.15
        if sueldo >= 4000 and sueldo <7000:
            aumento = sueldo * 0.10
        if sueldo >= 7000:
            aumento = sueldo * 0.8
        nuevoSueldo = sueldo + aumento
        self.lblVerAumento.config(text=f"{nuevoSueldo:.2f}")

        if any(trabajador[0].lower() == nombreT.lower() for trabajador in trabajoresBd):
            self.nombre.delete(0, END)
            self.sueldo.delete(0, END)
            self.lblVerAumento.config(text="Ya existe un aumento registrado para este trabajador.", fg="red")

            print("El trabajador ya existe en la base de datos.")
            return

        trabajoresBd.append((nombreT, sueldo, aumento, nuevoSueldo))
#2
def calcularPrecioParque(self):
    global RecaudadoBd, VisitantesBd
    edad = self.edadP.get()
    juegos = self.juegosP.get()
    nombre = self.nombreP.get()

    if nombre.strip() == "" or nombre.isdigit() or nombre == "Ingrese un nombre válido":
        self.nombreP.delete(0, END)
        self.nombreP.insert(0, "Ingrese un nombre válido")
        self.edadP.delete(0, END)
        self.juegosP.delete(0, END)
        return

    if juegos.strip() == "" or not juegos.isdigit():
        self.juegosP.delete(0, END)
        self.juegosP.insert(0, "Ingrese un número de juegos válido")
        return

    if edad.strip() == "" or not edad.isdigit():
        self.edadP.delete(0, END)
        self.edadP.insert(0, "Ingrese una edad válida")
        return
    
    edad = int(edad)
    juegos = int(juegos)
    precioBase = juegos * 50

    if edad > 102:
        self.edadP.delete(0, END)
        self.edadP.insert(0, "Ingrese una edad válida")
        return

    if edad < 10:
        descuento = precioBase * 0.2
    if edad >= 10 and edad < 18:
        descuento = precioBase * 0.1
    if edad >= 18:
        descuento = 0

    precioFinal = precioBase - descuento
    VisitantesBd.append((nombre, edad, juegos, precioFinal))
    RecaudadoBd += precioFinal
    self.lblVerPrecioP.config(text=f"{precioFinal:.2f}")
#3
def calcularDescuento(self):
    global VentasBd, VendidosBd
    nombre = self.nombreD.get()
    mes = self.mesD.get()
    importe = self.importeD.get()

    meses_validos = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
    if nombre.strip() == "" or nombre.isdigit() or nombre == "Ingrese un nombre válido":
        self.nombreD.delete(0, END)
        self.nombreD.insert(0, "Ingrese un nombre válido")
        self.mesD.delete(0, END)
        self.importeD.delete(0, END)
        return

    if mes.strip() == "" or mes== "Ingrese un mes válido" or mes.lower() not in meses_validos:
        self.mesD.delete(0, END)
        self.mesD.insert(0, "Ingrese un mes válido")
        return

    if importe.strip() == "" or not es_numero(importe) or importe == "Ingrese un importe válido":
        float(importe)
        if float(importe) < 0:
            self.importeD.delete(0, END)
            self.importeD.insert(0, "Ingrese un importe válido")
            return
        self.importeD.delete(0, END)
        self.importeD.insert(0, "Ingrese un importe válido")
        return

    
    importe = float(importe)

    if mes.lower() == "octubre":
        descuento = importe * 0.15
    if mes.lower() == "diciembre":
        descuento = importe * 0.2
    if mes.lower() == "julio":
        descuento = importe * 0.1
    else:
        descuento = 0

    precioFinal = importe - descuento
    VentasBd.append((nombre, mes, importe, precioFinal))
    VendidosBd += precioFinal
    self.montoFinalD.config(text=f"{precioFinal:.2f}")
#4
def verificarMenorDiez(self):
    global IntentosM, CorrectosM
    numero = self.numeroM.get()

    if numero.strip() == "" or not es_numero(numero):
        self.numeroM.delete(0, END)
        self.lblVerificarM.config(text="Ingrese un número válido")
        return
    
    numero = float(numero)

    if numero < 10:
        resultado = "El número es menor que 10."
        CorrectosM+=1
    else:
        resultado = "El número no es menor que 10."
    
    IntentosM+=1
    print(f"Intentos: {IntentosM}, Correctos: {CorrectosM}")
    self.lblVerificarM.config(text=resultado)
#5
def validarRango(self):
    global rangoI, rangoCorrectos, rangoNumeros
    numero = self.numeroV.get()

    if numero.strip() == "" or not es_numero(numero):
        self.numeroV.delete(0, END)
        self.lblNumeroV.config(text="Ingrese un número válido", fg="red")
        return
    
    numero = float(numero)
    rangoNumeros.append(numero)
    if rango(0, 20, numero):
        resultado = "El número está dentro del rango (0,20)."
        rangoCorrectos.append(numero)
        self.lblVerificarV.config(text=f"Números correcto: {numero}")
    else:
        resultado = "El número está fuera del rango (0,20)."
        rangoIncorrectos.append(numero)

    
    self.numeroV.delete(0, END)
    rangoI+=1
    self.lblNumeroV.config(text=resultado, fg="green")
#7
def sumarEnteros(self):
    self.lblSumaE.config(text="")
    numero = self.numerosC.get()
    suma = 0
    ingresados = "Numeros sumados: "
    if numero.strip() == "":
        self.numerosC.delete(0, END)
        self.lblSumaE.config(text="Ingrese numeros", fg="red")
        return
    if not numero.isdigit():
        self.numerosC.delete(0, END)
        self.lblSumaE.config(text="Ingrese solo numeros enteros", fg="red")
        return
    numero = int(numero)
    if numero >236:
        self.numerosC.delete(0, END)
        self.lblSumaE.config(text="Ingrese un numero menor a 236 (se me rompe el label :(  )", fg="red")
        return
    for num in range(1, numero + 1):
        suma += num
        ingresados += f"{num} "
    self.lblSumaE.config(text=f"Suma total: {suma},", fg ="white")
    self.lblVerNumerosC.config(text=ingresados)
    self.numerosC.delete(0, END)    
#8
def sumaAcumulativa(self):
    global nums, suma
    self.lblSumaA.config(text="")
    self.lblCantidadNumeros.config(text="")
    self.numeroIngresadosA.config(text="")
    num = self.numeroA.get()
    
    if num.strip() == "" or not es_numero(num):
        self.numeroA.delete(0, END)
        self.numeroIngresadosA.config(text="Ingrese un numero valido", fg="red")
        return
    num = float(num)
    if num==0:
        self.numeroIngresadosA.config(text=f"Numeros ingresados: {nums}",  fg="white", wraplength=600)
        self.lblSumaA.config(text=f"Suma acumulada: {suma}", fg="white")
        self.lblCantidadNumeros.config(text=f"Cantidad de numeros ingresados: {len(nums)}", fg="white")
        nums.clear()
        suma=0
        return
    
    nums.append(num)

    suma += num
    print(nums, suma)
    self.numeroIngresadosA.config(text=f"Numeros ingresado correctamente: {num}",  fg="white", wraplength=600)
    self.numeroA.delete(0, END)
#9      
def sumaHastaLimite(self):
    global numsHastaLimite, sumaLimite
    
    num = self.numeroL.get()
    self.lblSumaLimite.config(text="")
    self.lblVerNumerosL.config(text="")

    if num.strip() == "" or not es_numero(num):
        self.numeroL.delete(0, END)
        self.lblSumaLimite.config(text="Ingrese un numero valido", fg="red")
        return
    num = float(num)
    if num < 0:
        self.numeroL.delete(0, END)
        self.lblSumaLimite.config(text="Ingrese un numero positivo", fg="red")
        return
    
    self.numeroL.delete(0, END)
    self.lblSumaLimite.config(text=f"Numero ingresado correctamente: {num}", fg="white")
    numsHastaLimite.append(num)
    sumaLimite = float(sumaLimite)
    sumaLimite += num
    print(numsHastaLimite, sumaLimite)

    if sumaLimite >= 100:
        self.numeroL.delete(0, END)
        self.lblSumaLimite.config(text=f"Suma acumulada: {sumaLimite}, se ha alcanzado el límite de 100", fg="white")
        self.lblVerNumerosL.config(text=f"Números ingresados: {numsHastaLimite}", fg="white", wraplength=600)
        numsHastaLimite.clear()
        sumaLimite=0   
#10
def sistemaPagoTrabajadores(self):
    global trabajoresBd, pagosBd
    nombre = self.nombrePT.get()
    horas = self.horasPT.get()
    pagoH = self.pagoHPT.get()
    extras = self.extrasPT.get()
    hijos = self.hijosPT.get()

    if nombre.strip() == "" or nombre.isdigit() or nombre == "Ingrese un nombre válido":
        self.nombrePT.insert(0, "Ingrese un nombre válido")
        return
    if horas.strip() == "" or not horas.isdigit() or horas == "Ingrese horas trabajadas válidas":
        self.horasPT.delete(0, END)
        self.horasPT.insert(0, "Ingrese horas trabajadas válidas")
        return
    if pagoH.strip() == "" or not es_numero(pagoH) or pagoH == "Ingrese un pago por hora válido":
        self.pagoHPT.delete(0, END)
        self.pagoHPT.insert(0, "Ingrese un pago por hora válido")
        return
    if extras.strip() == "" or not extras.isdigit() or extras == "Ingrese horas extras válidas":
        self.extrasPT.delete(0, END)
        self.extrasPT.insert(0, "Ingrese horas extras válidas")
        return
    if hijos.strip() == "" or not hijos.isdigit() or hijos == "Ingrese cantidad de hijos válida":
        self.hijosPT.delete(0, END)
        self.hijosPT.insert(0, "Ingrese cantidad de hijos válida")
        return
    
    horas = int(horas)
    pagoH = float(pagoH)
    extras = float(extras)
    hijos = int(hijos)
    if nombre in [trabajador[0] for trabajador in trabajoresBd]:
        self.nombrePT.delete(0, END)
        self.horasPT.delete(0, END)
        self.pagoHPT.delete(0, END)
        self.extrasPT.delete(0, END)
        self.hijosPT.delete(0, END)
        self.lblPagoTotalPT.config(text="Ya existe un registro para este trabajador.", fg="red")
        print("El trabajador ya existe en la base de datos.")
        return
    
    if extras == 0:
        extras = 1

    trabajoresBd.append((nombre, pagoH, hijos))
    pagoTotal = (horas * pagoH) + (extras * pagoH * .5) + (hijos * horas*pagoH*extras*(0.005))
    self.lblPagoTotalPT.config(text=f"Pago total a recibir: ${pagoTotal:.2f}", fg="white")
    pagosBd.append((nombre, horas, pagoH, extras, hijos, pagoTotal))
    self.nombrePT.delete(0, END)
    self.horasPT.delete(0, END)
    self.pagoHPT.delete(0, END)
    self.extrasPT.delete(0, END)
    self.hijosPT.delete(0, END)


def es_numero(valor):
    try:
        float(valor)
        return True
    except ValueError:
        return False

def  rango(li,ls,valor):
    if valor >= li and valor <= ls:
        return True
    else:
        return False
       