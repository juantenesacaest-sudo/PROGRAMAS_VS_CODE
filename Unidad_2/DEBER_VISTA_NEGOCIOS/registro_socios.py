import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                             QLineEdit, QTextEdit, QComboBox, QCheckBox,
                             QRadioButton, QPushButton, QTableWidget,
                             QTableWidgetItem, QMessageBox,
                             QVBoxLayout, QHBoxLayout, QFormLayout)

app = QApplication(sys.argv)
ventana=QMainWindow()
ventana.setWindowTitle("VENTANA DE REGISTRO DE SOCIOS >B)")
ventana.resize(750, 650)

contenedor= QWidget()
columna=QVBoxLayout()
fila=QHBoxLayout()

lbl_titulo=QLabel("REGISTRO DE SOCIOS")
columna.addWidget(lbl_titulo)
formulario=QFormLayout()
txt_cedula=QLineEdit()
txt_cedula.setPlaceholderText("Ingrese su cédula")
txt_nombre=QLineEdit()
txt_nombre.setPlaceholderText("Ingrese su nombre")
txt_direccion=QTextEdit()
txt_direccion.setPlaceholderText("Ingrese su dirección")
txt_celular=QLineEdit()
txt_celular.setPlaceholderText("Ingrese su teléfono")
combo_tipo_socio=QComboBox()
combo_tipo_socio.addItems(["Seleccione una opción", "Ahorros", "Corriente"])
rb_masculino=QRadioButton("Masculino")
rb_femenino=QRadioButton("Femenino")
terminos=QCheckBox("Acepto los términos y condiciones")
btn_guardar=QPushButton("Guardar socio")
btn_limpiar=QPushButton("Limpiar formulario")
tabla=QTableWidget(0, 5)
tabla.setHorizontalHeaderLabels(["Cédula", "Nombre", "Tipo de cuenta", "Género", "Dirección"])


def validar_cedula(cedula):
    if len(cedula) != 10 or not cedula.isdigit():
        QMessageBox.warning(ventana, "Cédula inválida", "La cédula debe tener exactamente 10 dígitos")
        return False
    return True


def validar_textos(texto, campo):
    if not texto.strip():
        QMessageBox.warning(ventana, "Campo obligatorio", f"Ingrese {campo}")
        return False
    return True

def validar_celular(celular):
    if len(celular) != 10 or not celular.isdigit():
        QMessageBox.warning(ventana, "Celular inválido", "El celular debe tener exactamente 10 dígitos")
        return False
    return True

def guardar_socio():
    cedula = txt_cedula.text().strip()
    nombre = txt_nombre.text().strip()
    direccion = txt_direccion.toPlainText().strip()
    celular = txt_celular.text().strip()



    if not validar_cedula(cedula):
        return
    if not validar_textos(nombre, "el nombre"):
        return
    if not validar_celular(celular):
        return
    if not validar_textos(direccion, "la dirección"):
        return
    if combo_tipo_socio.currentIndex() == 0:
        QMessageBox.warning(ventana, "Falta seleccionar", "Seleccione el tipo de cuenta")
        return
    if not rb_masculino.isChecked() and not rb_femenino.isChecked():
        QMessageBox.warning(ventana, "Falta seleccionar", "Seleccione el género")
        return
    if not terminos.isChecked():
        QMessageBox.warning(ventana, "Falta aceptar", "Debe aceptar los términos y condiciones")
        return
    tipo_cuenta = combo_tipo_socio.currentText()
    genero = ""
    if rb_masculino.isChecked(): 
        genero = "Masculino"
    else:
        genero = "Femenino"
    fila = tabla.rowCount()
    tabla.insertRow(fila)
    tabla.setItem(fila, 0, QTableWidgetItem(cedula))
    tabla.setItem(fila, 1, QTableWidgetItem(nombre))
    tabla.setItem(fila, 2, QTableWidgetItem(tipo_cuenta))
    tabla.setItem(fila, 3, QTableWidgetItem(genero))
    tabla.setItem(fila, 4, QTableWidgetItem(direccion))
    QMessageBox.information(ventana, "Información", "Datos guardados correctamente")
    limpiar_formulario()

def limpiar_formulario():
    txt_cedula.clear()
    txt_nombre.clear()
    txt_direccion.clear()
    txt_celular.clear()
    combo_tipo_socio.setCurrentIndex(0)
    rb_masculino.setAutoExclusive(False)
    rb_femenino.setAutoExclusive(False)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    rb_masculino.setAutoExclusive(True)
    rb_femenino.setAutoExclusive(True)
    terminos.setChecked(False)
    QMessageBox.information(ventana, "Limpieza", "Formulario limpiado correctamente")



fila_genero=QHBoxLayout()
l_horizaontal=QHBoxLayout()
btn_guardar.clicked.connect(guardar_socio)
btn_limpiar.clicked.connect(limpiar_formulario)
formulario.addRow(QLabel("Cédula: "), txt_cedula)
formulario.addRow(QLabel("Nombre: "), txt_nombre)
formulario.addRow(QLabel("Dirección: "), txt_direccion)
formulario.addRow(QLabel("Teléfono: "), txt_celular)
formulario.addRow(QLabel("Tipo de cuenta: "), combo_tipo_socio)
fila_genero.addWidget(rb_masculino)
fila_genero.addWidget(rb_femenino)
formulario.addRow(QLabel("Género: "), fila_genero)




columna.addLayout(formulario)
l_horizaontal.addWidget(btn_guardar)
l_horizaontal.addWidget(btn_limpiar)
columna.addWidget(terminos)
#Si desea agregar la fila a la columna, use addLayout
columna.addLayout(l_horizaontal)
columna.addWidget(tabla)


contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())
