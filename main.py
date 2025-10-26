import sys
from PyQt5.QtWidgets import QWidget, QPushButton, QHBoxLayout, QGroupBox, QGridLayout, QLabel, QLineEdit, QVBoxLayout
class Organizador_Materias():
    def __init__(self):
        self.lista_materias = []
        self.lista_materias.append({"Nombre":"Introducción a la programación", "Semestre":"2019-1", "Profesor":"Antonio Andrade", "Nota":4.5})
        self.lista_materias.append({"Nombre":"Estructuras de datos", "Semestre":"2019-2", "Profesor":"Hamid Abdallah", "Nota":3.5})
        self.lista_materias.append({"Nombre":"Desarrollo de software", "Semestre":"2020-1", "Profesor":"Rubby Casallas", "Nota":2.0})
        self.lista_materias.append({"Nombre":"Arquitectura de software", "Semestre":"2020-2", "Profesor":"Xiao Lihua", "Nota":4.0})
        self.actual = 0

    def dar_materia_actual(self):
        return self.lista_materias[self.actual]

    def avanzar(self):
        self.actual += 1
        self.actual = self.actual % len(self.lista_materias)

    def retroceder(self):
        self.actual -= 1
        self.actual = self.actual % len(self.lista_materias)

import sys
from gui.visor_materias import Aplicacion_Gui
from PyQt5.QtWidgets import QApplication
from PyQt5.QtWidgets import QWidget, QPushButton, QHBoxLayout, QGroupBox, QGridLayout, QLabel, QLineEdit, QVBoxLayout
class App(QApplication):
    def __init__(self, sys_argv):
        super(App, self).__init__(sys_argv)
        self.gui = Aplicacion_Gui()


if __name__ == '__main__':
    app = App(sys.argv)
    sys.exit(app.exec_())


