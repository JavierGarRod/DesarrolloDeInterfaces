"""Componente visual TarjetaProducto."""
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton


class TarjetaProducto(QWidget):
    """Tarjeta que muestra un producto y permite añadirlo a un carrito.

    Parámetros:
        nombre (str): nombre del producto.
        descripcion (str): texto breve con sus características.
        precio (float): precio en euros (se muestra como ``24,99 €``).
        stock (int): unidades disponibles. Por defecto 1.
        parent (QWidget | None): widget padre opcional.

    Señales:
        producto_anadido(str): se emite tras añadir correctamente una
        unidad al carrito y envía el nombre del producto.

    Métodos públicos:
        set_precio(precio): cambia el precio mostrado.
        set_stock(stock): actualiza stock, disponibilidad y botón.
        anadir_al_carrito(): resta una unidad y emite la señal; si el
        producto está agotado no hace nada.
    """

    producto_anadido = Signal(str)

    def __init__(self, nombre, descripcion, precio, stock=1, parent=None):
        super().__init__(parent)
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

        self.setObjectName("tarjeta")
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setFixedWidth(230)

        self.lbl_nombre = QLabel(nombre)
        self.lbl_nombre.setObjectName("nombre")

        self.lbl_descripcion = QLabel(descripcion)
        self.lbl_descripcion.setObjectName("descripcion")
        self.lbl_descripcion.setWordWrap(True)

        self.lbl_precio = QLabel()
        self.lbl_precio.setObjectName("precio")

        self.lbl_stock = QLabel()
        self.lbl_stock.setObjectName("stock")

        self.lbl_disponibilidad = QLabel()
        self.lbl_disponibilidad.setObjectName("disponibilidad")

        self.btn_anadir = QPushButton("Añadir al carrito")
        self.btn_anadir.setObjectName("btn_anadir")
        self.btn_anadir.clicked.connect(self.anadir_al_carrito)

        layout = QVBoxLayout(self)
        for w in (self.lbl_nombre, self.lbl_descripcion, self.lbl_precio,
                  self.lbl_stock, self.lbl_disponibilidad, self.btn_anadir):
            layout.addWidget(w)

        self.setStyleSheet("""
            #tarjeta { background-color: #ffffff; border: 2px solid #3f51b5;
                       border-radius: 10px; }
            #nombre { font-size: 16px; font-weight: bold; color: #1a237e; }
            #descripcion { color: #616161; font-style: italic; }
            #precio { color: #2e7d32; font-size: 15px; font-weight: bold; }
            #btn_anadir { background-color: #3f51b5; color: white;
                          border-radius: 6px; padding: 6px; }
            #btn_anadir:hover { background-color: #303f9f; }
            #btn_anadir:disabled { background-color: #bdbdbd; color: #757575; }
        """)

        self.set_precio(precio)
        self.set_stock(stock)

    def set_precio(self, precio):
        """Modifica el precio mostrado en la tarjeta."""
        self.precio = precio
        texto = f"{precio:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        self.lbl_precio.setText(f"{texto} €")

    def set_stock(self, stock):
        """Actualiza el stock, la disponibilidad y el estado del botón."""
        self.stock = max(0, stock)
        self.lbl_stock.setText(f"Stock: {self.stock}")
        disponible = self.stock > 0
        self.lbl_disponibilidad.setText("Disponible" if disponible else "Agotado")
        self.btn_anadir.setEnabled(disponible)

    def anadir_al_carrito(self):
        """Añade una unidad al carrito y emite ``producto_anadido``.

        Si el stock es 0 no reduce nada ni emite la señal.
        """
        if self.stock <= 0:
            return
        self.set_stock(self.stock - 1)
        self.producto_anadido.emit(self.nombre)
