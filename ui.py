from tkinter import *
from tkinter import ttk
from tkinter import messagebox

import metodos
class UI:
    def __init__(self, master, title, mostrar_boton_regreso):
        self.master = master
        self.master.title(title)
        self.master.geometry("700x700")
        self.master.configure(bg="#1b004b")
        self.master.resizable(False, False)
        self.tipografiaTitulo = ("Arial", 24, "bold")
        self.tipografia = ("Arial", 12)
        self.color_fondo = "#1b004b"
        self.color_texto = "white"
        # notones
        self.btnBkg = "#4a0072"
        self.btnHover = "#6a00a1"
        self.style = ttk.Style()
        self.style.configure("Custom.TButton", background=self.btnBkg, foreground="black", font=self.tipografia, borderwidth=0, focusthickness=0, padding=10)
        self.style.map("Custom.TButton", background=[("active", self.btnHover)])
        
        if mostrar_boton_regreso:
            self.botonRegreso()
        
    def botonRegreso(self):
        self.btnRegreso=ttk.Button(self.master, text="Regresar", command=self.regresar)
        self.btnRegreso.pack(pady=20)

    def limpiarPantalla(self):
        for widget in self.master.winfo_children():
            widget.destroy()
    
    def regresar(self):
        print("Regresando al menú principal...")
        self.limpiarPantalla()
        self.menu()

class app(UI):
    #Herencia de UI
    def __init__(self, master):
        super().__init__(master, "Ejercicios-Python ALV", mostrar_boton_regreso=False)
        self.Menulogin()
    #Menu principal
    def Menulogin(self):
        print("Login")
        self.limpiarPantalla()
        self.encabezado = Label(self.master, text="Bienvenido al programa", font=self.tipografiaTitulo, bg=self.color_fondo, fg=self.color_texto)
        self.encabezado.pack(pady=40)

        self.lblUsuario = Label(self.master, text="Usuario:", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblUsuario.pack(pady=10)
        self.usuario = Entry(self.master, font=self.tipografia)
        self.usuario.pack(pady=10)
        self.lblContraseña = Label(self.master, text="Contraseña:", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblContraseña.pack(pady=10)
        self.contraseña = Entry(self.master, show="*", font=self.tipografia)
        self.contraseña.pack(pady=10)

        self.lblMensajeLogin = Label(self.master, text="", font=self.tipografia, bg=self.color_fondo, fg="red")
        self.lblMensajeLogin.pack(pady=10)

        self.btnIngresar = ttk.Button(self.master, text="Iniciar sesión", style="Custom.TButton", command=self.iniciarSesion)
        self.btnIngresar.pack(pady=10)
        ttk.Button(self.master, text="Salir", style="Custom.TButton", command=self.master.quit, width=25).pack(pady=50, padx=15)
        
    def iniciarSesion(self):
        print("Iniciando sesión...")
        usuario = self.usuario.get()
        contraseña = self.contraseña.get()
        if usuario == "admin" and contraseña == "1234":
            self.menu()
        else:
            self.lblMensajeLogin.config(text="Usuario o contraseña incorrectos.")

    def menu(self):
        self.limpiarPantalla()
        self.encabezado = Label(self.master, text="Selecciona que quieres hacer", font=self.tipografiaTitulo, bg=self.color_fondo, fg=self.color_texto)
        self.encabezado.pack(pady=40)
        
        

        self.btnFrame=Frame(self.master, bg=self.color_fondo)
        self.btnFrame.pack(pady=20)

        opciones = [
            ("Aumento de Sueldos", self.aumentoSueldos, 0, 0),
            ("Parque de Diversiones", self.parqueDeDiversiones, 0, 1),
            ("Descuentos Mensuales", self.descuentosMensuales, 1, 0),
            ("Menor a 10", self.menorDiez, 1, 1),
            ("Validacion de rango", self.validacionRango, 2, 0),
            ("Registro de intentos", self.registroIntentos, 2, 1),
            ("Calculos sumas enteros", self.calculosSumasEnteros, 3,0), 
            ("Suma acumulativa", self.sumaAcumulativa, 3,1),
            ("Suma hasta un limite", self.sumaHastaLimite, 4,0),
            ("Sistema de pago trabajadores", self.sistemaPagoTrabajadores, 4,1)
        ]

        for texto, comando, fila, col in opciones:
            btn = ttk.Button(self.btnFrame, text=texto, style="Custom.TButton", command=comando, width=25)
            btn.grid(row=fila, column=col, padx=15, pady=15)

        ttk.Button(self.master, text="Salir", style="Custom.TButton", command=self.Menulogin, width=25).pack(pady=50, padx=15)
    #1 Aumento de sueldos
    def aumentoSueldos(self):
        print("Aumento de Sueldos")
        self.limpiarPantalla()
        self.encabezado = Label(self.master, text="Aumento de Sueldos", font=self.tipografiaTitulo, bg=self.color_fondo, fg=self.color_texto)
        self.encabezado.pack(pady=40)

        self.lblnombreT = Label(self.master, text="Nombre del trabajador:", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblnombreT.pack(pady=10)
        self.nombre = Entry(self.master, font=self.tipografia)
        self.nombre.pack(pady=10)

        self.lblsueldoT = Label(self.master, text="Sueldo del trabajador:", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblsueldoT.pack(pady=10)
        self.sueldo = Entry(self.master, font=self.tipografia)
        self.sueldo.pack(pady=10)

        self.btnCalcular = ttk.Button(self.master, text="Calcular", style="Custom.TButton", command=lambda: metodos.calcularAumento(self))
        self.btnCalcular.pack(pady=10)

        self.lblAumento= Label(self.master, text="Nuevo sueldo:", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblAumento.pack(pady=10)
        self.lblVerAumento= Label(self.master, text="", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblVerAumento.pack(pady=10)


        self.btnVer= ttk.Button(self.master, text="Ver antiguos aumentos", style="Custom.TButton", command= self.verAumentos)
        self.btnVer.pack(pady=10)

        self.btnInformacionP = ttk.Button(self.master, text="Información", style="Custom.TButton", command=self.mostrarInformacionAumentos)
        self.btnInformacionP.pack(pady=10)

        self.botonRegreso()

    def verAumentos(self):
        print("Ver aumentos")
        if not metodos.trabajoresBd:
            messagebox.showinfo("Información", "No hay aumentos registrados.")
            return
        
        mensaje = "Lista de Trabajadores:\n\n"
        for t in metodos.trabajoresBd:
            mensaje += f"• {t[0]}   -Antiguo Sueldo: ${t[1]:.2f}   -Aumento: ${t[2]:.2f}   Nuevo Sueldo: ${t[3]:.2f}\n"
        
        messagebox.showinfo("Reporte de Sueldos", mensaje)

    def mostrarInformacionAumentos(self):
        mensajeT= "Información de aumentos por sueldo:\n\n"
        mensajeT += "• Sueldo menor a $4000: Aumento del 15%\n"
        mensajeT += "• Sueldo entre $4000 y $7000: Aumento del 10%\n"
        mensajeT += "• Sueldo mayor a $7000: Aumento del 8%\n"
        messagebox.showinfo("Información de Aumentos", mensajeT)

    #2 Parque de Diversiones
    def parqueDeDiversiones(self):
        print("Parque de Diversiones")
        self.limpiarPantalla()
        
        self.encabezado = Label(self.master, text="Parque de Diversiones", font=self.tipografiaTitulo, bg=self.color_fondo, fg=self.color_texto)
        self.encabezado.pack(pady=20)

        self.lblNombreP = Label(self.master, text="Nombre del visitante:", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblNombreP.pack(pady=10)
        self.nombreP = Entry(self.master, font=self.tipografia)
        self.nombreP.pack(pady=10)

        self.lblEdadP = Label(self.master, text="Edad del visitante:", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblEdadP.pack(pady=10)
        self.edadP = Entry(self.master, font=self.tipografia)
        self.edadP.pack(pady=10)
        
        self.lblJuegosP = Label(self.master, text="Número de juegos a jugar:", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblJuegosP.pack(pady=10)
        self.juegosP = Entry(self.master, font=self.tipografia)
        self.juegosP.pack(pady=10)

        self.lblPrecioP = Label(self.master, text="Precio a pagar:", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblPrecioP.pack(pady=10)
        self.lblVerPrecioP = Label(self.master, text="", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblVerPrecioP.pack(pady=10)

        
        # Botones
        self.contenedor_botones = Frame(self.master, bg=self.color_fondo)
        self.contenedor_botones.pack(pady=20)

        self.btnCalcularP = ttk.Button(self.contenedor_botones, text="Calcular", style="Custom.TButton", command=lambda: metodos.calcularPrecioParque(self))
        self.btnCalcularP.grid(row=0, column=0, padx=10, pady=10)

        self.btnVisitantesP = ttk.Button(self.contenedor_botones, text="Ver visitantes", style="Custom.TButton", command=self.verVisitantesP)
        self.btnVisitantesP.grid(row=0, column=1, padx=10, pady=10)

        self.btnVerRecaudadoP = ttk.Button(self.contenedor_botones, text="Ver recaudado", style="Custom.TButton", command=self.verRecaudadoP)
        self.btnVerRecaudadoP.grid(row=1, column=0, padx=10, pady=10)

        self.btnInformacionP = ttk.Button(self.contenedor_botones, text="Información", style="Custom.TButton", command=self.mostrarInformacionParque)
        self.btnInformacionP.grid(row=1, column=1, padx=10, pady=10)

        self.botonRegreso()

    def verVisitantesP(self):
        print("Ver visitantes")
        if not metodos.VisitantesBd:
            messagebox.showinfo("Información", "No hay visitantes registrados.")
            return
        mensajeV = "Lista de Visitantes:\n\n"
        for v in metodos.VisitantesBd:
            mensajeV += f"• {v[0]}   -Edad: {v[1]}   -Juegos: {v[2]}   -Precio a pagar: ${v[3]:.2f}\n"
        print(mensajeV)
        messagebox.showinfo("Reporte de Visitantes", mensajeV)


    def verRecaudadoP(self):
        print("Ver recaudado")
        messagebox.showinfo("Total Recaudado", f"Total recaudado: ${metodos.RecaudadoBd:.2f}")

    def mostrarInformacionParque(self):
        mensajeP = "Información de precios por edad:\n\n"
        mensajeP += "El precio base por juego es de 50 soles\n\n"
        mensajeP += "• Menores de 10 años: 25% descuento\n"
        mensajeP += "• Entre 10 y 17 años: 10% descuento\n"
        mensajeP += "• Adultos : sin descuento\n"
        messagebox.showinfo("Información de Precios", mensajeP)
    
    #3 Descuentos Mensuales
    def descuentosMensuales(self):
        print("Descuentos Mensuales")
        self.limpiarPantalla()

        self.encabezado = Label(self.master, text="Descuentos Mensuales", font=self.tipografiaTitulo, bg=self.color_fondo, fg=self.color_texto)
        self.encabezado.pack(pady=20)

        self.lblNombreD = Label(self.master, text="Nombre del cliente:", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblNombreD.pack(pady=10)
        self.nombreD = Entry(self.master, font=self.tipografia)
        self.nombreD.pack(pady=10)

        meses=["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]
        self.lblMesD = Label(self.master, text="Mes del año:", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblMesD.pack(pady=10)
        self.mesD = ttk.Combobox(self.master, values=meses, font=self.tipografia)
        self.mesD.pack(pady=10)

        self.lblImporteD = Label(self.master, text="Importe de la compra:", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblImporteD.pack(pady=10)
        self.importeD = Entry(self.master, font=self.tipografia)
        self.importeD.pack(pady=10)

        self.lblMontoFinalD = Label(self.master, text="Monto final a pagar:", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblMontoFinalD.pack(pady=10)
        self.montoFinalD = Label(self.master, font=self.tipografia, text="", bg=self.color_fondo, fg=self.color_texto)
        self.montoFinalD.pack(pady=10)

        # Botones
        self.contenedor_botones = Frame(self.master, bg=self.color_fondo)
        self.contenedor_botones.pack(pady=20)

        self.btnCalcularD = ttk.Button(self.contenedor_botones, text="Calcular", style="Custom.TButton" , command=lambda: metodos.calcularDescuento(self))
        self.btnCalcularD.grid(row=0, column=0, padx=10, pady=10)
        
        self.btnInformacionD = ttk.Button(self.contenedor_botones, text="Información", style="Custom.TButton", command=self.mostrarInformacionDescuentosD)
        self.btnInformacionD.grid(row=0, column=1, padx=10, pady=10)
        
        self.btnInformacionVentasD = ttk.Button(self.contenedor_botones, text="Información de Ventas", style="Custom.TButton", command=self.mostrarInformacionVentasD)
        self.btnInformacionVentasD.grid(row=1, column=0, padx=10, pady=10)
        
        self.btnVerTotalD = ttk.Button(self.contenedor_botones, text="Ver Total",  style="Custom.TButton", command=self.verTotalD)
        self.btnVerTotalD.grid(row=1, column=1, padx=10, pady=10)


        self.botonRegreso()

    def mostrarInformacionDescuentosD(self):
        mensajeD = "Información de descuentos:\n\n"
        mensajeD += "• Octubre: 15% de descuento\n"
        mensajeD += "• Diciembre: 20% de descuento\n"
        mensajeD += "• Julio: 10% de descuento\n"
        mensajeD += "• Resto de meses: sin descuento\n"
        messagebox.showinfo("Información de Descuentos", mensajeD)

    def verTotalD(self):
        mensajeV = "Información de ventas:\n\n"
        mensajeV += f"Total de ventas realizadas: {len(metodos.VentasBd)}\n"
        mensajeV += f"Total vendido: ${metodos.VendidosBd:.2f}\n"
        messagebox.showinfo("Información de Ventas", mensajeV)
    
    def mostrarInformacionVentasD(self):
        if not metodos.VentasBd:
            messagebox.showinfo("Información", "No hay ventas registradas.")
            return
        
        mensaje = "Lista de Ventas:\n\n"
        for v in metodos.VentasBd:
            mensaje += f"• {v[0]}   -Mes: {v[1]}   -Importe: ${v[2]:.2f}   -Precio final: ${v[3]:.2f}\n"
        
        messagebox.showinfo("Reporte de Ventas", mensaje)   

    #4 Menor a 10
    def menorDiez(self):
        print("Menor a 10")
        self.limpiarPantalla()
        self.encabezado = Label(self.master, text="Menor a 10", font=self.tipografiaTitulo, bg=self.color_fondo, fg=self.color_texto)
        self.encabezado.pack(pady=40)

        self.lblNumeroM = Label(self.master, text="Ingrese un número:", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblNumeroM.pack(pady=10)
        self.numeroM = Entry(self.master, font=self.tipografia)
        self.numeroM.pack(pady=10)

        self.lblResultadoM = Label(self.master, text="Resultado:", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblResultadoM.pack(pady=10)

        self.lblVerificarM = Label(self.master, text="", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblVerificarM.pack(pady=10)


        self.btnVerificarM = ttk.Button( self.master, text="Verificar si es menor de 10", style="Custom.TButton", command=lambda: metodos.verificarMenorDiez(self))
        self.btnVerificarM.pack(pady=10)

        self.btnIntentosM = ttk.Button(self.master, text="Ver intentos", style="Custom.TButton", command=self.verIntentosM)
        self.btnIntentosM.pack(pady=10)


        self.botonRegreso()

    def verIntentosM(self):
        print("Ver intentos")
        IntentosCorrectos= f"Numero de intentos: {metodos.IntentosM}\nNumero de intentos con numero menor a 10: {metodos.CorrectosM}"
        messagebox.showinfo("Intentos", IntentosCorrectos)

    #5 Validacion de rango
    def validacionRango(self):
        print("Validacion de rango")
        self.limpiarPantalla()
        self.encabezado = Label(self.master, text="Validacion de rango (0,20)" , font=self.tipografiaTitulo, bg=self.color_fondo, fg=self.color_texto)
        self.encabezado.pack(pady=40)

        self.lblNumeroV = Label(self.master, text="Ingrese un número:", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblNumeroV.pack(pady=10)
        self.numeroV = Entry(self.master, font=self.tipografia)
        self.numeroV.pack(pady=10)

        self.btnVerificarV = ttk.Button(self.master, text="Verificar", style="Custom.TButton", command=lambda: metodos.validarRango(self))
        self.btnVerificarV.pack(pady=10)

        self.lblNumeroIngresadoV = Label(self.master, text="Número ingresado:", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblNumeroIngresadoV.pack(pady=10)
        self.lblVerificarV = Label(self.master, text="", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblVerificarV.pack(pady=10)
        self.botonRegreso()
    #6 Registro de intentos
    def registroIntentos(self):
        print("Registro de intentos")
        self.limpiarPantalla()
        self.encabezado = Label(self.master, text="Registro de intentos", font=self.tipografiaTitulo, bg=self.color_fondo, fg=self.color_texto)
        self.encabezado.pack(pady=40)

        self.lblIntentosR = Label(self.master, text=f"Numero de intentos de validacion de rango: {metodos.rangoI}", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblIntentosR.pack(pady=10)

        self.lblMostrarNumerosIngresados= Label(self.master, text=f"Numeros ingresados: {metodos.rangoNumeros}", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblMostrarNumerosIngresados.pack(pady=10)

        self.lblIncorrectosR = Label(self.master, text=f"Numeros fuera de rango: {metodos.rangoIncorrectos}", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblIncorrectosR.pack(pady=10)

        self.lblCorrectosR = Label(self.master, text=f"Numeros dentro de rango: {metodos.rangoCorrectos}", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblCorrectosR.pack(pady=10)
        self.botonRegreso()
    
    def mostrarIntentosR(self):
        print("Mostrar intentos")
        if self.lblIntentosR.cget("text") == "":
            self.lblIntentosR.config(text=f"Numero de intentos de validacion de rango: {metodos.rangoI}")
        if self.lblMostrarNumerosIngresados.cget("text") == "":
            self.lblMostrarNumerosIngresados.config(text=f"Numeros ingresados: {metodos.rangoNumeros}")
        if self.lblIncorrectosR.cget("text") == "":
            self.lblIncorrectosR.config(text=f"Numeros fuera de rango: {metodos.rangoIncorrectos}")
        if self.lblCorrectosR.cget("text") == "":
            self.lblCorrectosR.config(text=f"Numeros dentro de rango: {metodos.rangoCorrectos}")
    #7 Calculos sumas enteros
    def calculosSumasEnteros(self): 
        print("Calculos sumas enteros")
        self.limpiarPantalla()
        self.encabezado = Label(self.master, text="Calculos sumas enteros", font=self.tipografiaTitulo, bg=self.color_fondo, fg=self.color_texto)
        self.encabezado.pack(pady=40)

        self.lblNnumerosC = Label(self.master, text="Ingrese la cantidad de números a sumar:", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblNnumerosC.pack(pady=10)
        self.numerosC = Entry(self.master, font=self.tipografia)
        self.numerosC.pack(pady=10)

        self.btnSumarEnteros = ttk.Button(self.master, text="Sumar enteros", style="Custom.TButton", command=lambda: metodos.sumarEnteros(self))
        self.btnSumarEnteros.pack(pady=10)

        self.lblResultadoC = Label(self.master, text="Resultado:", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblResultadoC.pack(pady=10)

        self.lblSumaE = Label(self.master, text="", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblSumaE.pack(pady=10)

        self.lblNumeros = Label(self.master, text="Numeros ingresados:", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblNumeros.pack(pady=10)
        self.lblVerNumerosC = Label(self.master, text="", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto, wraplength=600)
        self.lblVerNumerosC.pack(pady=10)

        self.botonRegreso()
    
    #8 Suma acumulativa
    def sumaAcumulativa(self):
        print("Suma acumulativa")
        self.limpiarPantalla()
        self.encabezado = Label(self.master, text="Suma acumulativa", font=self.tipografiaTitulo, bg=self.color_fondo, fg=self.color_texto)
        self.encabezado.pack(pady=40)

        self.lblNumerosIngresados = Label (self.master, text="Ingrese el numero a sumar (si escrribe 0 se mostraran los resultados)", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblNumerosIngresados.pack(pady=20)

        self.numeroA= Entry(self.master, font=self.tipografia)
        self.numeroA.pack(pady=10)

        self.btnSumarA = ttk.Button(self.master, text="Sumar", style="Custom.TButton", command=lambda: metodos.sumaAcumulativa(self))
        self.btnSumarA.pack(pady=10)

        self.numeroIngresadosA = Label(self.master, text="", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.numeroIngresadosA.pack(pady=10)
        
        self.lblCantidadNumeros = Label(self.master, text="", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblCantidadNumeros.pack(pady=10)

        self.lblSumaA = Label(self.master, text="", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblSumaA.pack(pady=10)

        self.botonRegreso()
    #9 Suma hasta un limite
    def sumaHastaLimite(self):
        print("Suma hasta un limite")
        self.limpiarPantalla()
        self.encabezado = Label(self.master, text="Suma hasta un limite ", font=self.tipografiaTitulo, bg=self.color_fondo, fg=self.color_texto)
        self.encabezado.pack(pady=40)
        self.lblNumerosIngresadosL = Label (self.master, text="Ingrese el numero a sumar (cuando supere 100 se mostrara el resultado):", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblNumerosIngresadosL.pack(pady=20)

        self.numeroL= Entry(self.master, font=self.tipografia)
        self.numeroL.pack(pady=10)

        self.btnSumarL = ttk.Button(self.master, text="Sumar", style="Custom.TButton", command=lambda: metodos.sumaHastaLimite(self))
        self.btnSumarL.pack(pady=10)

        self.lblSumaLimite = Label(self.master, text="", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto, wraplength=600)
        self.lblSumaLimite.pack(pady=10)
        self.lblVerNumerosL = Label(self.master, text="", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto, wraplength=600)
        self.lblVerNumerosL.pack(pady=10)

        self.botonRegreso()
    #10
    def sistemaPagoTrabajadores(self):

        print("Sistema de pago trabajadores")
        self.limpiarPantalla()
        self.encabezado = Label(self.master, text="Sistema de pago trabajadores", font=self.tipografiaTitulo, bg=self.color_fondo, fg=self.color_texto)
        self.encabezado.pack(pady=40)

        self.contedor= Frame(self.master, bg=self.color_fondo)
        self.contedor.pack(pady=20)

        self.lblNombrePT = Label(self.contedor, text="Nombre del trabajador:", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblNombrePT.grid(row=0, column=0, pady=10)
        self.nombrePT = Entry(self.contedor, font=self.tipografia)  
        self.nombrePT.grid(row=0, column=1, pady=10)
        
        self.lblHorasPT = Label(self.contedor, text="Horas trabajadas:", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblHorasPT.grid(row=1, column=0, pady=10)
        self.horasPT = Entry(self.contedor, font=self.tipografia)
        self.horasPT.grid(row=1, column=1, pady=10)

        self.lblPagoHPT = Label(self.contedor, text="Pago por hora:", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblPagoHPT.grid(row=2, column=0, pady=10)
        self.pagoHPT = Entry(self.contedor, font=self.tipografia)
        self.pagoHPT.grid(row=2, column=1, pady=10)

        self.lblExtrasPT = Label(self.contedor, text="Trabajo horas extras (si no coloque 0):", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblExtrasPT.grid(row=3, column=0, pady=10)
        self.extrasPT = Entry(self.contedor, font=self.tipografia)
        self.extrasPT.grid(row=3, column=1, pady=10)

        self .lblHijosPT = Label(self.contedor, text="Número de hijos:", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblHijosPT.grid(row=4, column=0, pady=10)
        self.hijosPT = Entry(self.contedor, font=self.tipografia)
        self.hijosPT.grid(row=4, column=1, pady=10)

        self.lblPagoTotalPT = Label(self.master, text="", font=self.tipografia, bg=self.color_fondo, fg=self.color_texto)
        self.lblPagoTotalPT.pack(pady=10)

        self.btnCalcularPT = ttk.Button(self.contedor, text="Calcular pago", style="Custom.TButton", command=lambda: metodos.sistemaPagoTrabajadores(self))
        self.btnCalcularPT.grid(row=5, column=0, pady=20)
        self.btnVerPT = ttk.Button(self.contedor, text="Ver pagos realizados", style="Custom.TButton", command=self.verPagosPT)
        self.btnVerPT.grid(row=5, column=1, pady=20)
        self.btnVerEmpleadosPT = ttk.Button(self.contedor, text="Ver empleados registrados", style="Custom.TButton", command=self.verEmpleadosPT)
        self.btnVerEmpleadosPT.grid(row=6, column=0, pady=10)
        self.btnInformacionPT = ttk.Button(self.contedor, text="Información", style="Custom.TButton", command=self.mostrarInformacionPT)
        self.btnInformacionPT.grid(row=6, column=1, pady=10)

        self.botonRegreso()

    def mostrarInformacionPT(self):
            mensajePT = "Información de sistema de pago:\n\n"
            mensajePT += "El pago por hora extra es 50% mayor que la hora normal\n"
            mensajePT += "El bono por hijo es de 0.5% por cada hijo\n"
            messagebox.showinfo("Información de Sistema de Pago", mensajePT)
        
    def verPagosPT(self):
        print("Ver pagos realizados")
        if not metodos.pagosBd:
            messagebox.showinfo("Información", "No hay pagos registrados.")
            return
        mensajeP = "Lista de Pagos Realizados:\n\n"
        for p in metodos.pagosBd:
            mensajeP += f"• {p[0]}   -Horas trabajadas: {p[1]}   -Pago por hora: ${p[2]:.2f}   -Pago total: ${p[3]:.2f}\n"
        print(mensajeP)
        messagebox.showinfo("Reporte de Pagos", mensajeP)

    def verEmpleadosPT(self):
        print("Ver empleados registrados")
        if not metodos.trabajoresBd:
            messagebox.showinfo("Información", "No hay empleados registrados.")
            return
        mensajeE = "Lista de Empleados Registrados:\n\n"
        for e in metodos.trabajoresBd:
            mensajeE += f"• {e[0]}   -Pago por hora: ${e[1]:.2f}  -Hijos: {e[2]}\n"
        print(mensajeE)
        messagebox.showinfo("Reporte de Empleados", mensajeE)

if __name__ == "__main__":
    root = Tk()
    app(root)
    root.mainloop()