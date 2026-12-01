import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QScrollArea
)

from tarjeta_tarea import TarjetaTarea

app = QApplication(sys.argv)

# Ventana principal con tamaño inicial de 420 x 450
ventana = QWidget()
ventana.setWindowTitle("Lista de tareas")
ventana.resize(420, 450)

# Contenedor que tendrá dentro todas las tarjetas
contenedor = QWidget()
layout_tarjetas = QVBoxLayout()
contenedor.setLayout(layout_tarjetas)

# Ocho tarjetas con distintos títulos, descripciones y estados
# (si no se indica el estado, es "Pendiente")
tarea1 = TarjetaTarea(
    "Preparar examen",
    "Repasar señales y slots en PySide6."
)
tarea2 = TarjetaTarea(
    "Entregar práctica",
    "Subir el proyecto UD3_Componentes.",
    "En curso"
)
tarea3 = TarjetaTarea(
    "Revisar apuntes",
    "Leer de nuevo el apartado de QSS."
)
tarea4 = TarjetaTarea(
    "Preparar la presentación",
    "Montar las diapositivas del proyecto.",
    "En curso"
)
tarea5 = TarjetaTarea(
    "Hacer la compra",
    "Fruta, pan y leche para la semana.",
    "Completada"
)
tarea6 = TarjetaTarea(
    "Ir al gimnasio",
    "Entrenamiento de piernas a las 19:00."
)
tarea7 = TarjetaTarea(
    "Llamar al dentista",
    "Pedir cita para la revisión anual.",
    "Completada"
)
tarea8 = TarjetaTarea(
    "Ordenar el escritorio",
    "Recoger cables y papeles."
)

# Cambios mediante métodos públicos
tarea1.set_titulo("Preparar el examen de la UD3")   # título
tarea2.set_estado("Completada")                     # estado
tarea3.set_texto_boton("Empezar a leer")            # texto del botón

# Añadimos las tarjetas al diseño del contenedor.
# Importante: el diseño debe estar completo ANTES de usar setWidget()
for tarjeta in (tarea1, tarea2, tarea3, tarea4,
                tarea5, tarea6, tarea7, tarea8):
    layout_tarjetas.addWidget(tarjeta)

# Evita que las tarjetas se estiren si sobra espacio
layout_tarjetas.addStretch()

# Área con desplazamiento vertical
scroll = QScrollArea()
scroll.setWidgetResizable(True)
scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
scroll.setWidget(contenedor)

# La ventana solo contiene el área de desplazamiento
layout_ventana = QVBoxLayout()
layout_ventana.addWidget(scroll)
ventana.setLayout(layout_ventana)

ventana.show()
sys.exit(app.exec())
