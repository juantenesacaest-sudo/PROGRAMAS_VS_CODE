# Plantilla base · PyQt6 · POO II · TEC Azuay
# Copie este archivo para los retos o para un ejercicio nuevo.

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                             QLineEdit, QTextEdit, QComboBox, QCheckBox,
                             QRadioButton, QPushButton, QTableWidget,
                             QTableWidgetItem, QMessageBox,
                             QVBoxLayout, QHBoxLayout, QFormLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Mi ventana")
ventana.resize(800, 600)

contenedor = QWidget()
#Me ayuda a ordenar los componentes en una columna vertical
columna = QVBoxLayout()


#Me ayuda a ordenar los componentes en una fila horizontal
fila=QHBoxLayout()

# ================= ESCRIBA AQUÍ ==================
# 1. Cree los componentes
# 2. Agréguelos a la columna (addWidget) o meta otros layouts (addLayout)
# 3. Escriba las funciones y conéctelas con clicked.connect(funcion)

lbl_titulo=QLabel("SISTEMA DE REGISTRO DE PERSONAS")
columna.addWidget(lbl_titulo)
forumulario=QFormLayout()
txt_nombre=QLineEdit()
txt_nombre.setPlaceholderText("Ingrese su nombre")
txt_apellido=QLineEdit()
txt_apellido.setPlaceholderText("Ingrese su apellido")
txt_cedula=QLineEdit()
txt_cedula.setPlaceholderText("Ingrese su cédula")
txt_direccion=QTextEdit()
txt_direccion.setPlaceholderText("Ingrese su dirección")
txt_direccion.setMaximumHeight(100)
txt_celular=QLineEdit()
txt_celular.setPlaceholderText("Ingrese su celular")
btn_guardar=QPushButton("GUARDAR")
combo_box_estado_civil=QComboBox()
combo_box_estado_civil.addItems(["Seleccione una opción:","Soltero", "Casado", "Divorciado","Viudo"])
l_horizaontal=QHBoxLayout()
rb_masculino=QRadioButton("Masculino")
rb_femenino=QRadioButton("Femenino")
fila_genero=QHBoxLayout()
checbox_terminos=QCheckBox("Acepto los términos y condiciones")
tabla=QTableWidget(0, 8)
tabla.setHorizontalHeaderLabels(["Nombre", "Apellido", "Cédula", "Dirección", "Celular", "Estado Civil", "Género", "Términos y Condiciones"])

def guardar():
    nombre=txt_nombre.text()
    apellido=txt_apellido.text()
    cedula=txt_cedula.text()
    direccion=txt_direccion.toPlainText()
    celular=txt_celular.text()
    estado_civil=combo_box_estado_civil.currentText()
    fila=tabla.rowCount()
    tabla.insertRow(fila)
    tabla.setItem(fila, 0, QTableWidgetItem(nombre))
    tabla.setItem(fila, 1, QTableWidgetItem(apellido))
    tabla.setItem(fila, 2, QTableWidgetItem(cedula))
    tabla.setItem(fila, 3, QTableWidgetItem(direccion))
    tabla.setItem(fila, 4, QTableWidgetItem(celular))
    tabla.setItem(fila, 5, QTableWidgetItem(estado_civil))
    genero=""
    if rb_masculino.isChecked():
        genero="Masculino"
    else:
        genero="Femenino"
    print(genero)
    terminos_condiciones=""
    if checbox_terminos.isChecked():
        terminos_condiciones="Acepto terminos y condiciones"
    else:
        terminos_condiciones="No acepto"
    tabla.setItem(fila, 6, QTableWidgetItem(genero))
    tabla.setItem(fila, 7, QTableWidgetItem(terminos_condiciones))
    QMessageBox.information(ventana,"Información", "Datos guardados correctamente")
    limpiar()

def limpiar():
    txt_nombre.clear()
    txt_apellido.clear()
    txt_cedula.clear()
    txt_direccion.clear()
    txt_celular.clear()
    combo_box_estado_civil.setCurrentIndex(0)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    checbox_terminos.setChecked(False)
    QMessageBox.warning(ventana,"Información", "El usuario borro datos")


btn_guardar.clicked.connect(guardar)
btn_limpiar=QPushButton("LIMPIAR")
btn_limpiar.clicked.connect(limpiar)
forumulario.addRow(QLabel("Nombre: "), txt_nombre)
forumulario.addRow(QLabel("Apellido: "), txt_apellido)
forumulario.addRow(QLabel("Cédula: "), txt_cedula)
forumulario.addRow(QLabel("Celular: "), txt_celular)
forumulario.addRow(QLabel("Dirección: "), txt_direccion)
forumulario.addRow(QLabel("Estado Civil: "), combo_box_estado_civil)
fila_genero.addWidget(rb_masculino)
fila_genero.addWidget(rb_femenino)
forumulario.addRow(QLabel("Género: "), fila_genero)


columna.addLayout(forumulario)
btn_limpiar.clicked.connect(limpiar)
l_horizaontal.addWidget(btn_guardar)
l_horizaontal.addWidget(btn_limpiar)
columna.addWidget(checbox_terminos)
#Si desea agregar la fila a la columna, use addLayout
columna.addLayout(l_horizaontal)
columna.addWidget(tabla)

# ================================================

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())
