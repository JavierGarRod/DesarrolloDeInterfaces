import sys

from PySide6.QtCore import Slot
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel
)

from tarjeta_tarea import TarjetaTarea

# Requisito 1: contador de tareas completadas
total_completadas = 0


@Slot(str)
def mostrar_tarea_completada(titulo):
    global total_completadas

    # Requisito 3: incrementar el contador en cada señal
    total_completadas += 1

    # Requisito 4: actualizar las etiquetas de la ventana
    lbl_contador.setText(
        f"Tareas completadas: {total_completadas}"
    )
    lbl_mensaje.setText(
        f"Última tarea completada: {titulo}"
    )


app = QApplication(sys.argv)

ventana = QWidget()
ventana.setWindowTitle("Mis tareas")

layout = QVBoxLayout()
ventana.setLayout(layout)

# Todas las tarjetas empiezan como pendientes
# (no se indica el estado al crearlas)
tarea1 = TarjetaTarea(
    "Preparar examen",
    "Repasar señales y slots en PySide6."
)
tarea2 = TarjetaTarea(
    "Entregar práctica",
    "Subir el proyecto UD3_Componentes."
)
tarea3 = TarjetaTarea(
    "Revisar apuntes",
    "Leer de nuevo el apartado de QSS."
)

layout.addWidget(tarea1)
layout.addWidget(tarea2)
layout.addWidget(tarea3)

# Requisito 2: etiqueta del contador
lbl_contador = QLabel("Tareas completadas: 0")
layout.addWidget(lbl_contador)

lbl_mensaje = QLabel("Todavía no se ha completado ninguna tarea")
layout.addWidget(lbl_mensaje)

# Conectamos la señal de cada tarjeta con el slot
tarea1.tarea_completada.connect(mostrar_tarea_completada)
tarea2.tarea_completada.connect(mostrar_tarea_completada)
tarea3.tarea_completada.connect(mostrar_tarea_completada)

ventana.show()
sys.exit(app.exec())
