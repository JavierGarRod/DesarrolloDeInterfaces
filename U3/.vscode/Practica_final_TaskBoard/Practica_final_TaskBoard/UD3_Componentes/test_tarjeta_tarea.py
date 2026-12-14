from componentes.tarjeta_tarea import TarjetaTarea
from taskboard import TaskBoard


# ---------- Pruebas del componente (apartado 4) ----------

def test_titulo_inicial(qtbot):
    tarjeta = TarjetaTarea(
        "Estudiar Python",
        "Repasar las clases y los objetos"
    )

    qtbot.addWidget(tarjeta)

    assert tarjeta.lbl_titulo.text() == "Estudiar Python"


def test_estado_por_defecto(qtbot):
    tarjeta = TarjetaTarea(
        "Preparar examen",
        "Resolver los ejercicios de repaso"
    )

    qtbot.addWidget(tarjeta)

    assert tarjeta.lbl_estado.text() == "Pendiente"
    assert tarjeta.btn_completar.isEnabled()


def test_cambiar_estado(qtbot):
    tarjeta = TarjetaTarea(
        "Preparar presentación",
        "Crear las diapositivas"
    )

    qtbot.addWidget(tarjeta)

    tarjeta.set_estado("Completada")

    assert tarjeta.lbl_estado.text() == "Completada"
    assert not tarjeta.btn_completar.isEnabled()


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


def test_cambiar_titulo(qtbot):
    tarjeta = TarjetaTarea("Título original", "Descripción de prueba")
    qtbot.addWidget(tarjeta)

    tarjeta.set_titulo("Título nuevo")

    assert tarjeta.lbl_titulo.text() == "Título nuevo"


def test_boton_desactivado(qtbot):
    tarjeta = TarjetaTarea(
        "Entregar práctica",
        "Subir el proyecto al aula virtual",
        "Completada"
    )

    qtbot.addWidget(tarjeta)

    assert tarjeta.lbl_estado.text() == "Completada"
    assert not tarjeta.btn_completar.isEnabled()


# ---------- Pruebas nuevas (práctica final TaskBoard) ----------

def test_iniciar_tarea(qtbot):
    """Al pulsar «Iniciar tarea» el estado pasa a «En progreso»."""
    tarjeta = TarjetaTarea("Estudiar Python", "Repasar las clases")
    qtbot.addWidget(tarjeta)

    assert tarjeta.lbl_estado.text() == "Pendiente"

    tarjeta.btn_iniciar.click()

    assert tarjeta.lbl_estado.text() == "En progreso"
    assert not tarjeta.btn_iniciar.isEnabled()
    assert tarjeta.btn_completar.isEnabled()


def test_completada_desactiva_ambos_botones(qtbot):
    tarjeta = TarjetaTarea("Estudiar Python", "Repasar las clases")
    qtbot.addWidget(tarjeta)

    tarjeta.btn_completar.click()

    assert tarjeta.lbl_estado.text() == "Completada"
    assert not tarjeta.btn_iniciar.isEnabled()
    assert not tarjeta.btn_completar.isEnabled()


def test_taskboard_contador_y_ultima_tarea(qtbot):
    """El contador sube al completar y no cuenta dos veces."""
    ventana = TaskBoard([
        ("Tarea A", "Descripción A", "Pendiente"),
        ("Tarea B", "Descripción B", "Pendiente"),
        ("Tarea C", "Descripción C", "Completada"),
    ])
    qtbot.addWidget(ventana)

    assert ventana.lbl_contador.text() == "Tareas completadas: 1 de 3"

    ventana.tarjetas[0].btn_completar.click()
    assert ventana.lbl_contador.text() == "Tareas completadas: 2 de 3"
    assert ventana.lbl_ultima.text() == "Última tarea completada: Tarea A"

    # El botón ya está desactivado: un segundo clic no cuenta de nuevo
    ventana.tarjetas[0].btn_completar.click()
    assert ventana.lbl_contador.text() == "Tareas completadas: 2 de 3"
