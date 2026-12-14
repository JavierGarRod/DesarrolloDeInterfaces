from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout
)


class TarjetaTarea(QWidget):
    """
    Componente visual para mostrar y gestionar una tarea.

    Muestra un título, una descripción, un estado y dos botones:
    uno para iniciar la tarea y otro para marcarla como completada.

    Estados posibles: "Pendiente", "En progreso" y "Completada".
    Una tarea completada no puede volver a estados anteriores.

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

        self.btn_iniciar = QPushButton("Iniciar tarea")
        self.btn_iniciar.setObjectName("btn_iniciar")

        self.btn_completar = QPushButton("Completar tarea")
        self.btn_completar.setObjectName("btn_completar")

        # Diseño
        layout_botones = QHBoxLayout()
        layout_botones.setSpacing(8)
        layout_botones.addWidget(self.btn_iniciar)
        layout_botones.addWidget(self.btn_completar)

        layout = QVBoxLayout()
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(6)
        layout.addWidget(self.lbl_titulo)
        layout.addWidget(self.lbl_descripcion)
        layout.addWidget(self.lbl_estado)
        layout.addLayout(layout_botones)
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
            QPushButton {
                color: white;
                border-radius: 6px;
                padding: 6px 12px;
            }
            QPushButton#btn_iniciar {
                background-color: #bf8700;
            }
            QPushButton#btn_iniciar:hover {
                background-color: #9a6700;
            }
            QPushButton#btn_iniciar:disabled {
                background-color: #eac54f;
            }
            QPushButton#btn_completar {
                background-color: #8250df;
            }
            QPushButton#btn_completar:hover {
                background-color: #6639ba;
            }
            QPushButton#btn_completar:disabled {
                background-color: #c297ff;
            }
        """)

        # Estado inicial (también activa/desactiva los botones)
        self.set_estado(estado)

        # Eventos: cada botón ejecuta su método
        self.btn_iniciar.clicked.connect(self.iniciar_tarea)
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
        Actualiza el estado de la tarea y la disponibilidad
        de los botones.

        - "Pendiente": ambos botones activos.
        - "En progreso": solo el botón de completar está activo.
        - "Completada": ambos botones desactivados.

        Args:
            estado (str): Nuevo estado de la tarea.
        """
        self.lbl_estado.setText(estado)

        # Iniciar solo tiene sentido si la tarea está pendiente
        self.btn_iniciar.setEnabled(estado == "Pendiente")

        # Completar solo está activo si la tarea no está completada
        self.btn_completar.setEnabled(estado != "Completada")

    def iniciar_tarea(self):
        """
        Cambia el estado de la tarea a "En progreso".

        Se ejecuta al pulsar el botón "Iniciar tarea".
        """
        self.set_estado("En progreso")

    def marcar_completada(self):
        """
        Marca la tarea como completada y emite la señal
        tarea_completada con el título de la tarea.

        Se ejecuta al pulsar el botón "Completar tarea".
        """
        self.set_estado("Completada")

        # Avisamos a quien use la tarjeta, enviando el título
        self.tarea_completada.emit(
            self.lbl_titulo.text()
        )
