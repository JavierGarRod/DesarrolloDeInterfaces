from componentes.tarjeta_producto import TarjetaProducto


def crear(qtbot, **kw):
    datos = dict(nombre="Teclado", descripcion="Mecánico", precio=24.99)
    datos.update(kw)
    t = TarjetaProducto(**datos)
    qtbot.addWidget(t)
    return t


def test_datos_iniciales(qtbot):
    t = crear(qtbot)
    assert t.lbl_nombre.text() == "Teclado"
    assert t.lbl_precio.text() == "24,99 €"


def test_stock_por_defecto(qtbot):
    assert crear(qtbot).stock == 1


def test_cambio_precio(qtbot):
    t = crear(qtbot)
    t.set_precio(10)
    assert t.lbl_precio.text() == "10,00 €"


def test_cambio_stock_agotado(qtbot):
    t = crear(qtbot, stock=3)
    t.set_stock(0)
    assert t.lbl_disponibilidad.text() == "Agotado"
    assert not t.btn_anadir.isEnabled()


def test_boton_reduce_stock(qtbot):
    t = crear(qtbot, stock=3)
    t.btn_anadir.click()
    assert t.stock == 2


def test_senal_producto_anadido(qtbot):
    t = crear(qtbot, stock=2)
    with qtbot.waitSignal(t.producto_anadido) as bloqueo:
        t.btn_anadir.click()
    assert bloqueo.args == ["Teclado"]


def test_producto_agotado(qtbot):
    t = crear(qtbot, stock=0)
    with qtbot.assertNotEmitted(t.producto_anadido):
        t.anadir_al_carrito()
    assert t.stock == 0
