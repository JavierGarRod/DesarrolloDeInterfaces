import sys
from PySide6.QtWidgets import (QApplication, QWidget, QVBoxLayout,
                               QHBoxLayout, QLabel)
from componentes.tarjeta_producto import TarjetaProducto


class MiniTienda(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MiniTienda")
        self.total = 0

        titulo = QLabel("MiniTienda")
        titulo.setStyleSheet("font-size: 24px; font-weight: bold;")

        productos = [
            ("Teclado", "Teclado mecánico retroiluminado con cable USB.", 59.99, 5),
            ("Ratón", "Ratón inalámbrico ergonómico de 1600 DPI.", 24.99, 3),
            ("Monitor", "Monitor de 24 pulgadas Full HD con panel IPS.", 149.50, 2),
            ("Auriculares", "Auriculares con micrófono y cancelación de ruido.", 39.90, 0),
        ]
        fila = QHBoxLayout()
        for nombre, desc, precio, stock in productos:
            tarjeta = TarjetaProducto(nombre, desc, precio, stock)
            tarjeta.producto_anadido.connect(self.actualizar_resumen)
            fila.addWidget(tarjeta)

        self.lbl_total = QLabel("Productos añadidos: 0")
        self.lbl_ultimo = QLabel("Último producto añadido: Ninguno")

        layout = QVBoxLayout(self)
        layout.addWidget(titulo)
        layout.addLayout(fila)
        layout.addWidget(QLabel("Resumen del carrito"))
        layout.addWidget(self.lbl_total)
        layout.addWidget(self.lbl_ultimo)

    def actualizar_resumen(self, nombre):
        self.total += 1
        self.lbl_total.setText(f"Productos añadidos: {self.total}")
        self.lbl_ultimo.setText(f"Último producto añadido: {nombre}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = MiniTienda()
    ventana.show()
    sys.exit(app.exec())
