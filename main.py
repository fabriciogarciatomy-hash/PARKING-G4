
# ==========================================================
# PROYECTO: SISTEMA DE GESTION DE ESTACIONAMIENTO
# GRUPO: G4
# ARCHIVO: main.py
# FUNCION: Panel principal del sistema
# ==========================================================

import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
from pathlib import Path

from views.panel_usuarios import PanelUsuarios
from views.login import VentanaLogin
from views.panel_estadisticas import PanelEstadisticas
from views.panel_busqueda import PanelBusqueda
from views.panel_espacios import PanelEspacios
from database import conectar
from models.estacionamiento import Estacionamiento
from views.panel_vehiculos import PanelVehiculos
from config import TARIFA_POR_HORA
from views.panel_movimientos import PanelMovimientos
from views.panel_historial import PanelHistorial
from views.panel_reportes import PanelReportes


# RUTA PRINCIPAL DEL PROYECTO
BASE_DIR = Path(__file__).resolve().parent


# PALETA DE COLORES
AZUL_OSCURO = "#17243A"
AZUL_MENU = "#1E304A"
VERDE = "#167D4A"
VERDE_OSCURO = "#0F5C35"
FONDO = "#F4F7F6"
BLANCO = "#FFFFFF"
TEXTO = "#1F2937"
GRIS = "#64748B"
BORDE = "#E2E8F0"


class SistemaEstacionamiento(tk.Tk):

    def __init__(self, usuario_actual):
        self.usuario_actual = usuario_actual
        super().__init__()

        self.title("PARKING G4 | Sistema de Estacionamiento")
        self.geometry("1250x760")
        self.minsize(1050, 650)
        self.configure(bg=FONDO)

        self.crear_interfaz()
        self.actualizar_estadisticas()

    # ======================================================
    # INTERFAZ PRINCIPAL
    # ======================================================

    def crear_interfaz(self):

        # MENU LATERAL
        self.menu = tk.Frame(
            self,
            bg=AZUL_OSCURO,
            width=245
        )
        self.menu.pack(side="left", fill="y")
        self.menu.pack_propagate(False)

        self.crear_menu() 

        # AREA DE CONTENIDO
        self.contenido = tk.Frame(
            self,
            bg=FONDO
        )
        self.contenido.pack(
            side="right",
            fill="both",
            expand=True
        )

        self.crear_panel_principal()

    # ======================================================
    # MENU LATERAL
    # ======================================================

    def crear_menu(self):

        encabezado = tk.Frame(
            self.menu,
            bg=AZUL_OSCURO
        )
        encabezado.pack(fill="x", pady=(30, 35))

        tk.Label(
            encabezado,
            text="P",
            font=("Segoe UI", 28, "bold"),
            bg=VERDE,
            fg=BLANCO,
            width=2,
            height=1
        ).pack(pady=(0, 10))

        tk.Label(
            encabezado,
            text="PARKING G4",
            font=("Segoe UI", 17, "bold"),
            bg=AZUL_OSCURO,
            fg=BLANCO
        ).pack()

        tk.Label(
            encabezado,
            text="GESTION DE ESTACIONAMIENTO",
            font=("Segoe UI", 8, "bold"),
            bg=AZUL_OSCURO,
            fg="#AAB8CA"
        ).pack(pady=(5, 0))

        tk.Label(
            self.menu,
            text="MENU PRINCIPAL",
            font=("Segoe UI", 9, "bold"),
            bg=AZUL_OSCURO,
            fg="#8FA0B7"
        ).pack(anchor="w", padx=24, pady=(0, 12))

       
      
        self.boton_menu("⌂", "Panel principal", self.mostrar_inicio, activo=True)
        self.boton_menu("▣", "Vehiculos", self.mostrar_vehiculos)
        self.boton_menu("▦", "Espacios", self.mostrar_espacios)
        self.boton_menu("⌕", "Buscar vehículo", self.mostrar_busqueda)

        if self.usuario_actual["rol"] == "Administrador":
            self.boton_menu("↘", "Registrar entrada", lambda: self.mostrar_movimientos("entrada"))
            self.boton_menu("↗", "Registrar salida", lambda: self.mostrar_movimientos("salida"))
            self.boton_menu("▤", "Historial", self.mostrar_historial)
            self.boton_menu("▥", "Reportes", self.mostrar_reportes)
            self.boton_menu("▥", "Estadísticas", self.mostrar_estadisticas)
            self.boton_menu("♙", "Usuarios", self.mostrar_usuarios)

        self.boton_menu("⏻", "Cerrar sesión", self.cerrar_sesion)

        # INFORMACION INFERIOR
        tk.Frame(
            self.menu,
            bg="#34445B",
            height=1
        ).pack(fill="x", padx=20, pady=(25, 15))

        tk.Label(
            self.menu,
            text="SISTEMA ACADEMICO G4",
            font=("Segoe UI", 8, "bold"),
            bg=AZUL_OSCURO,
            fg="#AAB8CA"
        ).pack(side="bottom", pady=(0, 8))

        tk.Label(
            self.menu,
            text="Version 1.0",
            font=("Segoe UI", 8),
            bg=AZUL_OSCURO,
            fg="#71839C"
        ).pack(side="bottom", pady=(0, 20))
     

   
    def boton_menu(self, icono, texto, comando, activo=False):

        color = VERDE if activo else AZUL_OSCURO

        boton = tk.Button(
            self.menu,
            text=f"  {icono}      {texto}",
            command=comando,
            font=("Segoe UI", 10, "bold"),
            bg=color,
            fg=BLANCO if activo else "#D5DEEA",
            activebackground=VERDE_OSCURO,
            activeforeground=BLANCO,
            relief="flat",
            # bd=0,
            anchor="w",
            padx=18,
            pady=6,
            cursor="hand2"
        )

        boton.pack(fill="x", padx=12, pady=2)

        if not activo:
            boton.bind(
                "<Enter>",
                lambda evento: boton.config(bg=AZUL_MENU)
            )
            boton.bind(
                "<Leave>",
                lambda evento: boton.config(bg=AZUL_OSCURO)
            )


    # ======================================================
    # PANEL PRINCIPAL
    # ======================================================

    def crear_panel_principal(self):

        # BARRA SUPERIOR
        barra = tk.Frame(
            self.contenido,
            bg=BLANCO,
            height=75
        )
        barra.pack(fill="x")
        barra.pack_propagate(False)

        tk.Label(
            barra,
            text="Panel de control",
            font=("Segoe UI", 18, "bold"),
            bg=BLANCO,
            fg=TEXTO
        ).pack(side="left", padx=30)

        tk.Label(
            barra,
            text="● SISTEMA ACTIVO",
            font=("Segoe UI", 9, "bold"),
            bg=BLANCO,
            fg=VERDE
        ).pack(side="right", padx=30)

        # CONTENIDO
        cuerpo = tk.Frame(
            self.contenido,
            bg=FONDO,
            padx=30,
            pady=25
        )
        cuerpo.pack(fill="both", expand=True)

        tk.Label(
            cuerpo,
            text="Bienvenido a PARKING G4",
            font=("Segoe UI", 22, "bold"),
            bg=FONDO,
            fg=TEXTO
        ).pack(anchor="w")

        tk.Label(
            cuerpo,
            text="Resumen general del estacionamiento y sus operaciones.",
            font=("Segoe UI", 10),
            bg=FONDO,
            fg=GRIS
        ).pack(anchor="w", pady=(5, 22))

        # TARJETAS DE ESTADISTICAS
        tarjetas = tk.Frame(cuerpo, bg=FONDO)
        tarjetas.pack(fill="x")

        self.valor_total = self.crear_tarjeta(
            tarjetas, "ESPACIOS TOTALES", "0", "#2563EB"
        )

        self.valor_ocupados = self.crear_tarjeta(
            tarjetas, "ESPACIOS OCUPADOS", "0", "#D97706"
        )

        self.valor_disponibles = self.crear_tarjeta(
            tarjetas, "ESPACIOS DISPONIBLES", "0", VERDE
        )

        self.valor_vehiculos = self.crear_tarjeta(
            tarjetas, "VEHICULOS REGISTRADOS", "0", "#7C3AED"
        )

        # SECCION INFERIOR
        inferior = tk.Frame(cuerpo, bg=FONDO)
        inferior.pack(fill="both", expand=True, pady=(25, 0))

        # TARJETA DE OCUPACION
        panel_ocupacion = tk.Frame(
            inferior,
            bg=BLANCO,
            highlightbackground=BORDE,
            highlightthickness=1
        )
        panel_ocupacion.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 12)
        )

        tk.Label(
            panel_ocupacion,
            text="Estado del estacionamiento",
            font=("Segoe UI", 13, "bold"),
            bg=BLANCO,
            fg=TEXTO
        ).pack(anchor="w", padx=22, pady=(22, 8))

        tk.Label(
            panel_ocupacion,
            text="Distribucion actual de espacios",
            font=("Segoe UI", 9),
            bg=BLANCO,
            fg=GRIS
        ).pack(anchor="w", padx=22)

        self.barra_ocupacion = tk.Canvas(
            panel_ocupacion,
            height=22,
            bg="#E8EDF2",
            highlightthickness=0
        )
        self.barra_ocupacion.pack(
            fill="x",
            padx=22,
            pady=(25, 12)
        )

        self.texto_ocupacion = tk.Label(
            panel_ocupacion,
            text="0% de ocupacion",
            font=("Segoe UI", 11, "bold"),
            bg=BLANCO,
            fg=VERDE
        )
        self.texto_ocupacion.pack(anchor="w", padx=22)

        tk.Label(
            panel_ocupacion,
            text=f"Tarifa configurada: S/ {TARIFA_POR_HORA:.2f} por hora",
            font=("Segoe UI", 9),
            bg=BLANCO,
            fg=GRIS
        ).pack(anchor="w", padx=22, pady=(20, 10))

        # TARJETA DE ACCESOS
        panel_accesos = tk.Frame(
            inferior,
            bg=BLANCO,
            highlightbackground=BORDE,
            highlightthickness=1
        )
        panel_accesos.pack(
            side="right",
            fill="both",
            expand=True,
            padx=(12, 0)
        )

        tk.Label(
            panel_accesos,
            text="Accesos rapidos",
            font=("Segoe UI", 13, "bold"),
            bg=BLANCO,
            fg=TEXTO
        ).pack(anchor="w", padx=22, pady=(22, 15))

        self.boton_acceso(
            panel_accesos,
            "Registrar vehiculo",
            "Agregar un nuevo vehiculo al sistema",
            self.abrir_vehiculos
        )

        self.boton_acceso(
            panel_accesos,
            "Actualizar estadisticas",
            "Consultar los datos actuales de la base de datos",
            self.actualizar_estadisticas
        )

        self.boton_acceso(
            panel_accesos,
            "Ver espacios",
            "Consultar el estado de los espacios",
            self.pendiente
        )

        # PIE DE PAGINA
        tk.Label(
            cuerpo,
            text="PARKING G4  |  Sistema de Gestion de Estacionamiento",
            font=("Segoe UI", 8),
            bg=FONDO,
            fg="#94A3B8"
        ).pack(anchor="w", pady=(18, 0))

    # ======================================================
    # CREAR TARJETAS
    # ======================================================

    def crear_tarjeta(self, padre, titulo, valor, color):

        tarjeta = tk.Frame(
            padre,
            bg=BLANCO,
            highlightbackground=BORDE,
            highlightthickness=1,
            height=125
        )

        tarjeta.pack(
            side="left",
            fill="both",
            expand=True,
            padx=6
        )
        tarjeta.pack_propagate(False)

        tk.Frame(
            tarjeta,
            bg=color,
            width=5
        ).pack(side="left", fill="y")

        contenido = tk.Frame(tarjeta, bg=BLANCO)
        contenido.pack(
            side="left",
            fill="both",
            expand=True,
            padx=15,
            pady=17
        )

        tk.Label(
            contenido,
            text=titulo,
            font=("Segoe UI", 8, "bold"),
            bg=BLANCO,
            fg=GRIS
        ).pack(anchor="w")

        etiqueta_valor = tk.Label(
            contenido,
            text=valor,
            font=("Segoe UI", 25, "bold"),
            bg=BLANCO,
            fg=TEXTO
        )
        etiqueta_valor.pack(anchor="w", pady=(7, 0))

        return etiqueta_valor

    # ======================================================
    # BOTONES DE ACCESO
    # ======================================================

    def boton_acceso(self, padre, titulo, descripcion, comando):

        boton = tk.Frame(
            padre,
            bg="#F8FAFC",
            highlightbackground=BORDE,
            highlightthickness=1,
            cursor="hand2"
        )
        boton.pack(fill="x", padx=18, pady=5)

        tk.Label(
            boton,
            text=titulo,
            font=("Segoe UI", 10, "bold"),
            bg="#F8FAFC",
            fg=VERDE_OSCURO
        ).pack(anchor="w", padx=13, pady=(9, 2))

        tk.Label(
            boton,
            text=descripcion,
            font=("Segoe UI", 8),
            bg="#F8FAFC",
            fg=GRIS
        ).pack(anchor="w", padx=13, pady=(0, 9))

        boton.bind("<Button-1>", lambda evento: comando())

        for elemento in boton.winfo_children():
            elemento.bind("<Button-1>", lambda evento: comando())

    # ======================================================
    # CONSULTAR ESTADISTICAS REALES
    # ======================================================

    def actualizar_estadisticas(self):

        try:
            resumen = Estacionamiento.obtener_resumen()

            conexion = conectar()

            try:
                cantidad_vehiculos = conexion.execute("""
                    SELECT COUNT(*)
                    FROM vehiculos
                """).fetchone()[0]
            finally:
                conexion.close()

            total = resumen["total"]
            ocupados = resumen["ocupados"]
            disponibles = resumen["disponibles"]

            self.valor_total.config(text=str(total))
            self.valor_ocupados.config(text=str(ocupados))
            self.valor_disponibles.config(text=str(disponibles))
            self.valor_vehiculos.config(text=str(cantidad_vehiculos))

            porcentaje = (
                (ocupados / total) * 100
                if total > 0 else 0
            )

            self.texto_ocupacion.config(
                text=f"{porcentaje:.1f}% de ocupacion"
            )

            self.barra_ocupacion.update_idletasks()
            ancho = self.barra_ocupacion.winfo_width()

            if ancho < 10:
                ancho = 400

            self.barra_ocupacion.delete("all")
            self.barra_ocupacion.create_rectangle(
                0, 0, ancho, 22,
                fill="#E8EDF2",
                outline=""
            )

            self.barra_ocupacion.create_rectangle(
                0, 0, ancho * porcentaje / 100, 22,
                fill=VERDE,
                outline=""
            )

        except Exception as error:
            messagebox.showerror(
                "Error de conexion",
                f"No se pudieron cargar las estadisticas:\n{error}"
            )

    # ======================================================
    # ABRIR MODULO DE VEHICULOS EXISTENTE
    # ======================================================

    def abrir_vehiculos(self):

        try:
            subprocess.Popen(
                [sys.executable, "-m", "views.vehiculos"],
                cwd=str(BASE_DIR)
            )
        except Exception as error:
            messagebox.showerror(
                "Error",
                f"No se pudo abrir el modulo de vehiculos:\n{error}"
            )

    # ======================================================
    # OPCIONES QUE INTEGRAREMOS EN LOS SIGUIENTES PASOS
    # ======================================================

    def pendiente(self):

        messagebox.showinfo(
            "Modulo en desarrollo",
            "Este modulo se integrara en el siguiente avance."
        )


    # ======================================================
    # NAVEGACION ENTRE PANTALLAS
    # ======================================================

    def limpiar_contenido(self):
        for widget in self.contenido.winfo_children():
            widget.destroy()

    def mostrar_vehiculos(self):
        self.limpiar_contenido()

        panel = PanelVehiculos(self.contenido)
        panel.pack(fill="both", expand=True)

    
    def mostrar_movimientos(self, modo):
        self.limpiar_contenido()

        panel = PanelMovimientos(self.contenido, modo=modo)
        panel.pack(fill="both", expand=True)

    def mostrar_espacios(self):
        self.limpiar_contenido()

        panel = PanelEspacios(self.contenido)
        panel.pack(fill="both", expand=True)
   
    def mostrar_historial(self):
        self.limpiar_contenido()

        panel = PanelHistorial(self.contenido)
        panel.pack(fill="both", expand=True)

    def mostrar_reportes(self):
        self.limpiar_contenido()

        panel = PanelReportes(self.contenido)
        panel.pack(fill="both", expand=True)

    def mostrar_busqueda(self):
        self.limpiar_contenido()

        panel = PanelBusqueda(self.contenido)
        panel.pack(fill="both", expand=True)

    
    def mostrar_estadisticas(self):
        self.limpiar_contenido()

        panel = PanelEstadisticas(self.contenido)
        panel.pack(fill="both", expand=True)   

    def mostrar_usuarios(self):

        if self.usuario_actual["rol"] != "Administrador":
            messagebox.showwarning(
                "Acceso denegado",
                "No tienes permisos para gestionar usuarios."
            )
            return

        self.limpiar_contenido()

        panel = PanelUsuarios(self.contenido)
        panel.pack(fill="both", expand=True)

    def mostrar_inicio(self):
        self.limpiar_contenido()
        self.crear_panel_principal()
        self.actualizar_estadisticas()



# ==========================================================
# EJECUTAR SISTEMA
# ==========================================================




    def cerrar_sesion(self):

        confirmar = messagebox.askyesno(
            "Cerrar sesión",
            "¿Estás seguro de que deseas cerrar sesión?"
        )

        if confirmar:
            self.destroy()

            subprocess.Popen(
                [sys.executable, str(Path(__file__).resolve())],
                cwd=str(Path(__file__).resolve().parent)
            )

if __name__ == "__main__":


    
            
    ventana_login = VentanaLogin()
    ventana_login.mainloop()

    if ventana_login.usuario_autenticado:
     aplicacion = SistemaEstacionamiento(ventana_login.usuario_autenticado)
     aplicacion.mainloop()