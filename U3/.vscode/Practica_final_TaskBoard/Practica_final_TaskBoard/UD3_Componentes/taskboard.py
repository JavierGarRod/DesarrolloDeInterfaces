import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QScrollArea
)
from componentes.tarjeta_tarea import TarjetaTarea


# (título, descripción, estado inicial)
TAREAS = [
    ("Preparar la reunión semanal",
     "Redactar el orden del día y enviarlo al equipo.",
     "Completada"),
    ("Revisar el informe de ventas",
     "Comprobar las cifras del último trimestre.",
     "En progreso"),
    ("Actualizar la web corporativa",
     "Cambiar el banner de la página de inicio.",
     "Pendiente"),
    ("Responder a los clientes",
     "Contestar los correos pendientes de soporte.",
     "Pendiente"),
    ("Hacer copia de seguridad",
     "Copiar los proyectos del servidor al disco externo.",
     "Pendiente"),
    ("Planificar las vacaciones",
     "Coordinar los turnos de agosto con el equipo.",
     "Pendiente"),
]


class TaskBoard(QWidget):
    """
    Ventana principal de TaskBoard.

    Muestra una lista desplazable de tarjetas TarjetaTarea, un
    contador de tareas completadas y el título de la última
    tarea completada.
    """

    def __init__(self, tareas=TAREAS):
        """
        Args:
            tareas (list): Lista de tuplas (titulo, descripcion, estado).
        """
        super().__init__()
        self.setWindowTitle("TaskBoard – Gestor de tareas")
        self.resize(450, 500)

        self.tarjetas = []
        self.completadas = set()   # evita contar una tarea dos veces

        # Cabecera: contador y última tarea completada
        self.lbl_contador = QLabel()
        self.lbl_contador.setObjectName("contador")
        self.lbl_ultima = QLabel("Última tarea completada: —")
        self.lbl_ultima.setObjectName("ultima")

        # Zona desplazable con las tarjetas
        contenedor = QWidget()
        self.layout_tarjetas = QVBoxLayout(contenedor)
        self.layout_tarjetas.setSpacing(10)

        for titulo, descripcion, estado in tareas:
            tarjeta = TarjetaTarea(titulo, descripcion, estado)
            tarjeta.tarea_completada.connect(self.tarea_completada)
            if estado == "Completada":
                self.completadas.add(tarjeta)
            self.tarjetas.append(tarjeta)
            self.layout_tarjetas.addWidget(tarjeta)
        self.layout_tarjetas.addStretch()

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setWidget(contenedor)

        layout = QVBoxLayout(self)
        layout.addWidget(self.lbl_contador)
        layout.addWidget(self.lbl_ultima)
        layout.addWidget(self.scroll)

        self.setStyleSheet("""
            QLabel#contador { font-size: 15px; font-weight: bold; }
            QLabel#ultima { color: #57606a; }
        """)

        self.actualizar_contador()

    def actualizar_contador(self):
        """Actualiza el texto "Tareas completadas: X de N"."""
        self.lbl_contador.setText(
            f"Tareas completadas: {len(self.completadas)} "
            f"de {len(self.tarjetas)}"
        )

    def tarea_completada(self, titulo):
        """
        Slot conectado a la señal tarea_completada de cada tarjeta.

        Args:
            titulo (str): Título de la tarea recién completada.
        """
        tarjeta = self.sender()
        self.completadas.add(tarjeta)
        self.lbl_ultima.setText(f"Última tarea completada: {titulo}")
        self.actualizar_contador()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = TaskBoard()
    ventana.show()
    sys.exit(app.exec())
