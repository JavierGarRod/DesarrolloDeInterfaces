from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget, QLabel, QPushButton, QVBoxLayout
)


class TarjetaTarea(QWidget):

    def __init__(self, titulo, descripcion,
                 estado="Pendiente"):
        super().__init__()

        # Necesario para que el fondo y el borde definidos
        # en QSS se dibujen en un QWidget personalizado
        self.setObjectName("tarjeta")
        self.setAttribute(Qt.WA_StyledBackground, True)

        # Los cuatro widgets del componente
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

        # Apariencia común de todas las tarjetas (QSS)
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
        """)

    # ---- Métodos públicos ----

    def set_titulo(self, titulo):
        self.lbl_titulo.setText(titulo)

    def set_descripcion(self, descripcion):
        self.lbl_descripcion.setText(descripcion)

    def set_estado(self, estado):
        self.lbl_estado.setText(estado)

    def set_texto_boton(self, texto):
        self.btn_completar.setText(texto)
