import sys

from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout

from tarjeta_tarea import TarjetaTarea


class VentanaPrincipal(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mis tareas")

        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        tarjeta1 = TarjetaTarea(
            "Estudiar QSS",
            "Repasar selectores por tipo, nombre y estado.",
            "Pendiente",
        )
        tarjeta2 = TarjetaTarea(
            "Practicar PySide6",
            "Terminar la actividad de componentes personalizados.",
            "En curso",
        )
        tarjeta3 = TarjetaTarea(
            "Entregar la práctica",
            "Subir el proyecto al repositorio.",
            "Pendiente",
        )
        tarjeta3.set_texto_boton("Marcar como hecha")

        layout.addWidget(tarjeta1)
        layout.addWidget(tarjeta2)
        layout.addWidget(tarjeta3)

        self.setLayout(layout)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())
