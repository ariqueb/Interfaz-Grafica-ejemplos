import sys
from gui.visor_materias import Aplicacion_Gui
from PyQt5.QtWidgets import QApplication
#El main.py es donde va a contener la logica del codigo y el gui/visor_materias es el que contiene la interfaz(qué mostrar, botones, etiquetas)

#Se crea la clase organizador Materias donde se organizan por nombre de ramo, semestre del ramo, nota de la interrogación 1 y 2
class Organizador_Materias():
    def __init__(self):
        self.lista_materias = []
        self.lista_materias.append({"Nombre":"Programación Avanzada", "Semestre":"2025-2", "Nota_1":3.1, "Nota_2":"?"})
        self.lista_materias.append({"Nombre":"Introducción A la Ciencia de Datos", "Semestre":"2025-2", "Nota_1": 3.1,"Nota_2":"?"})
        self.lista_materias.append({"Nombre":"Álgebra lineal para Ciencias de Datos", "Semestre":"2025-2", "Nota_1":4.5, "Nota_2":"?"})
        self.lista_materias.append({"Nombre":"Cálculo 1", "Semestre":"2020-2", "Nota_1":3.5, "Nota_2":"?"})
        self.actual = 0
#Devuelve el ítem que está en la posición del índice actual
    def dar_materia_actual(self):
        return self.lista_materias[self.actual]

#Pasa al siguiente item
    def avanzar(self):
        self.actual += 1
        self.actual = self.actual % len(self.lista_materias)

#Retrocede al indice anterior
    def retroceder(self):
        self.actual -= 1
        self.actual = self.actual % len(self.lista_materias)

#Definimos la clase de aplicación (El lanzador)
class App(QApplication):
    def __init__(self, sys_argv):
        super(App, self).__init__(sys_argv)
#Crea la instancia de Organizador_materia 
        self.logica = Organizador_Materias()
#Acá se conceta la interfaz con la logica
        self.gui = Aplicacion_Gui(self.logica)


if __name__ == '__main__':
    app = App(sys.argv)
    sys.exit(app.exec_())

