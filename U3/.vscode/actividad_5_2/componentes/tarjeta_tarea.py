from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QWidget, QLabel, QPushButton, QVBoxLayout
)


class TarjetaTarea(QWidget):
    """
    Componente visual para mostrar y gestionar una tarea.

    Muestra un título, una descripción, un estado y un botón
    para marcar la tarea como completada.

    Señales:
        tarea_completada(str): Se emite al completar la tarea
        y envía su título.
    """

    # Señal propia: se emite cuando la tarea se completa
    # y envía el título de la tarea (str).
    tarea_completada = Signal(str)

    def __init__(self, titulo, descripcion,
                 estado="Pendiente"):
        """
        Inicializa una tarjeta con los datos de una tarea.

        Args:
            titulo (str): Título de la tarea.
            descripcion (str): Descripción de la tarea.
            estado (str): Estado inicial. Por defecto, "Pendiente".
        """
        super().__init__()

        self.setObjectName("tarjeta")
        self.setAttribute(Qt.WA_StyledBackground, True)

        # Widgets internos
        self.lbl_titulo = QLabel(titulo)
        self.lbl_titulo.setObjectName("titulo")

        self.lbl_descripcion = QLabel(descripcion)
        self.lbl_descripcion.setObjectName("descripcion")
        self.lbl_descripcion.setWordWrap(True)

        self.lbl_estado = QLabel(estado)
        self.lbl_estado.setObjectName("estado")

        self.btn_completar = QPushButton("Completar tarea")
        self.btn_completar.setObjectName("btn_completar")

        # Diseño
        layout = QVBoxLayout()
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(6)
        layout.addWidget(self.lbl_titulo)
        layout.addWidget(self.lbl_descripcion)
        layout.addWidget(self.lbl_estado)
        layout.addWidget(self.btn_completar)
        self.setLayout(layout)

        # Apariencia (QSS)
        self.setStyleSheet("""
            QWidget#tarjeta {
                background-color: #ffffff;
                border: 1px solid #d0d7de;
                border-radius: 8px;
            }
            QLabel#titulo {
                font-size: 16px;
                font-weight: bold;
                color: #1f2328;
            }
            QLabel#descripcion {
                color: #57606a;
            }
            QLabel#estado {
                color: #0969da;
                font-weight: bold;
            }
            QPushButton#btn_completar {
                background-color: #2da44e;
                color: white;
                border-radius: 6px;
                padding: 6px 12px;
            }
            QPushButton#btn_completar:hover {
                background-color: #2c974b;
            }
            QPushButton#btn_completar:disabled {
                background-color: #94d3a2;
            }
        """)

        # Estado inicial (también activa/desactiva el botón)
        self.set_estado(estado)

        # Evento: al pulsar el botón se ejecuta marcar_completada
        self.btn_completar.clicked.connect(
            self.marcar_completada
        )

    # ---- Métodos públicos ----

    def set_titulo(self, titulo):
        """
        Cambia el título de la tarea.

        Args:
            titulo (str): Nuevo título que se mostrará.
        """
        self.lbl_titulo.setText(titulo)

    def set_descripcion(self, descripcion):
        """
        Cambia la descripción de la tarea.

        Args:
            descripcion (str): Nueva descripción que se mostrará.
        """
        self.lbl_descripcion.setText(descripcion)

    def set_texto_boton(self, texto):
        """
        Modifica el texto del botón "Completar tarea".

        Args:
            texto (str): Nuevo texto del botón.
        """
        self.btn_completar.setText(texto)

    def set_estado(self, estado):
        """
        Actualiza el estado de la tarea.

        El botón se desactiva si el estado es "Completada".

        Args:
            estado (str): Nuevo estado de la tarea.
        """
        self.lbl_estado.setText(estado)

        # El botón solo está activo si la tarea no está completada
        self.btn_completar.setEnabled(
            estado != "Completada"
        )

    def marcar_completada(self):
        """
        Marca la tarea como completada y emite la señal
        tarea_completada con el título de la tarea.
        """
        self.set_estado("Completada")

        # Avisamos a quien use la tarjeta, enviando el título
        self.tarea_completada.emit(
            self.lbl_titulo.text()
        )
