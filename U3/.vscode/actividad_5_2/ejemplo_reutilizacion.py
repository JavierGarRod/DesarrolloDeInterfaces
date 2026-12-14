import sys
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout
from componentes.tarjeta_tarea import TarjetaTarea

app = QApplication(sys.argv)

ventana = QWidget()
ventana.setWindowTitle("Plan de estudio")

layout = QVBoxLayout(ventana)

tarea1 = TarjetaTarea(
    "Estudiar Python",
    "Repasar clases y objetos"
)

tarea2 = TarjetaTarea(
    "Practicar PySide6",
    "Crear una interfaz con widgets"
)

# Actividad 5.2: tercera tarjeta con el texto del botón personalizado
tarea3 = TarjetaTarea(
    "Preparar el examen de Interfaces",
    "Repasar señales, QSS y pruebas con pytest-qt"
)
tarea3.set_texto_boton("¡Hecho!")

layout.addWidget(tarea1)
layout.addWidget(tarea2)
layout.addWidget(tarea3)

ventana.resize(420, 420)
ventana.show()

sys.exit(app.exec())
