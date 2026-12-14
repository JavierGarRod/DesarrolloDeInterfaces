from tarjeta_tarea import TarjetaTarea


# Prueba 1: datos iniciales
def test_titulo_inicial(qtbot):
    tarjeta = TarjetaTarea(
        "Estudiar Python",
        "Repasar las clases y los objetos"
    )

    qtbot.addWidget(tarjeta)

    assert tarjeta.lbl_titulo.text() == "Estudiar Python"


# Prueba 2: estado por defecto
def test_estado_por_defecto(qtbot):
    tarjeta = TarjetaTarea(
        "Preparar examen",
        "Resolver los ejercicios de repaso"
    )

    qtbot.addWidget(tarjeta)

    assert tarjeta.lbl_estado.text() == "Pendiente"
    assert tarjeta.btn_completar.isEnabled()


# Prueba 3: método público set_estado()
def test_cambiar_estado(qtbot):
    tarjeta = TarjetaTarea(
        "Preparar presentación",
        "Crear las diapositivas"
    )

    qtbot.addWidget(tarjeta)

    tarjeta.set_estado("Completada")

    assert tarjeta.lbl_estado.text() == "Completada"
    assert not tarjeta.btn_completar.isEnabled()


# Prueba 4: señal personalizada tarea_completada
def test_senal_tarea_completada(qtbot):
    tarjeta = TarjetaTarea(
        "Estudiar Python",
        "Repasar las clases"
    )

    qtbot.addWidget(tarjeta)

    with qtbot.waitSignal(
        tarjeta.tarea_completada,
        timeout=1000
    ) as senal:
        tarjeta.btn_completar.click()

    assert senal.args == ["Estudiar Python"]
    assert tarjeta.lbl_estado.text() == "Completada"


# Prueba 5 (integradora): set_titulo()
def test_cambiar_titulo(qtbot):
    tarjeta = TarjetaTarea(
        "Título original",
        "Descripción de prueba"
    )

    qtbot.addWidget(tarjeta)

    tarjeta.set_titulo("Título nuevo")

    assert tarjeta.lbl_titulo.text() == "Título nuevo"


# Prueba 6 (integradora): tarjeta creada como "Completada"
def test_boton_desactivado(qtbot):
    tarjeta = TarjetaTarea(
        "Entregar práctica",
        "Subir el proyecto al aula virtual",
        "Completada"
    )

    qtbot.addWidget(tarjeta)

    assert tarjeta.lbl_estado.text() == "Completada"
    assert not tarjeta.btn_completar.isEnabled()
