import sys
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout
from componentes.tarjeta_tarea import TarjetaTarea


app = QApplication(sys.argv)

ventana = QWidget()
ventana.setWindowTitle("Tarjetas de tareas")
layout = QVBoxLayout(ventana)

t1 = TarjetaTarea("Estudiar Python", "Repasar las clases y los objetos")
t2 = TarjetaTarea("Entregar práctica", "Subir el proyecto", "Completada")
t1.tarea_completada.connect(lambda titulo: print(f"Completada: {titulo}"))

layout.addWidget(t1)
layout.addWidget(t2)

ventana.show()
sys.exit(app.exec())
