import sys
from PySide6.QtWidgets import QApplication, QWidget, QHBoxLayout
from componentes.tarjeta_producto import TarjetaProducto

app = QApplication(sys.argv)
ventana = QWidget()
ventana.setWindowTitle("Ejemplo de reutilización")
layout = QHBoxLayout(ventana)
layout.addWidget(TarjetaProducto("Libro", "Novela de ciencia ficción.", 14.95, 4))
layout.addWidget(TarjetaProducto("Mochila", "Mochila resistente al agua de 20 L.", 34.00))
ventana.show()
sys.exit(app.exec())
