from PySide6.QtCore import Qt
from PySide6.QtWidgets import QWidget, QLabel, QPushButton, QVBoxLayout


class TarjetaTarea(QWidget):
    """Componente que muestra una tarea: título, descripción, estado y botón."""

    def __init__(self, titulo, descripcion, estado="Pendiente", parent=None):
        super().__init__(parent)

        # --- Widgets ---
        self.lbl_titulo = QLabel(titulo)
        self.lbl_descripcion = QLabel(descripcion)
        self.lbl_estado = QLabel(f"Estado: {estado}")
        self.btn_completar = QPushButton("Completar")

        # --- Nombres de objeto (para los selectores QSS) ---
        self.setObjectName("tarjetaTarea")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.lbl_titulo.setObjectName("titulo")
        self.lbl_descripcion.setObjectName("descripcion")
        self.lbl_estado.setObjectName("estado")
        self.btn_completar.setObjectName("botonCompletar")

        # --- Diseño ---
        layout_principal = QVBoxLayout()
        # Actividad 2.5 (punto 4): márgenes interiores de 20 píxeles
        layout_principal.setContentsMargins(20, 20, 20, 20)
        layout_principal.setSpacing(10)

        layout_principal.addWidget(self.lbl_titulo)
        layout_principal.addWidget(self.lbl_descripcion)
        layout_principal.addWidget(self.lbl_estado)
        layout_principal.addWidget(self.btn_completar)

        self.setLayout(layout_principal)

        # --- Estilos QSS del componente ---
        self.setStyleSheet("""
            QWidget#tarjetaTarea {
                background-color: white;
                border: 1px solid #cccccc;
                border-radius: 15px;          /* Actividad 2.5 (punto 3): antes 10px */
            }

            QLabel#titulo {
                font-size: 18px;              /* Actividad 2.5 (punto 2): antes 16px */
                font-weight: bold;
                color: #222222;
            }

            QLabel#descripcion {
                font-size: 13px;
                color: #555555;
            }

            QLabel#estado {
                font-size: 12px;
                color: #b45309;
            }

            QPushButton#botonCompletar {
                background-color: #16a34a;    /* Actividad 2.5 (punto 1): verde */
                color: white;
                padding: 8px;
                border: none;
                border-radius: 5px;
            }

            QPushButton#botonCompletar:hover {
                background-color: #15803d;    /* Actividad 2.5 (punto 5): verde más oscuro */
            }

            QPushButton#botonCompletar:disabled {
                background-color: #cccccc;
                color: #666666;
            }
        """)

    # --- Métodos públicos ---
    def set_texto_boton(self, texto):
        """Cambia el texto del botón de la tarjeta."""
        self.btn_completar.setText(texto)
