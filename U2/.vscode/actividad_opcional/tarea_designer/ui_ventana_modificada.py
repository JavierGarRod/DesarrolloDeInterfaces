from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QFormLayout, QLabel,
    QLineEdit, QMainWindow, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(480, 320)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.lblInstrucciones = QLabel(self.centralwidget)
        self.lblInstrucciones.setObjectName(u"lblInstrucciones")

        self.verticalLayout.addWidget(self.lblInstrucciones)

        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.lblNombre = QLabel(self.centralwidget)
        self.lblNombre.setObjectName(u"lblNombre")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lblNombre)

        self.txtNombre = QLineEdit(self.centralwidget)
        self.txtNombre.setObjectName(u"txtNombre")
        self.txtNombre.setMaxLength(40)

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.txtNombre)

        self.lblCategoria = QLabel(self.centralwidget)
        self.lblCategoria.setObjectName(u"lblCategoria")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.lblCategoria)

        self.cmbCategoria = QComboBox(self.centralwidget)
        self.cmbCategoria.addItem("")
        self.cmbCategoria.addItem("")
        self.cmbCategoria.addItem("")
        self.cmbCategoria.setObjectName(u"cmbCategoria")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.cmbCategoria)


        self.verticalLayout.addLayout(self.formLayout)

        self.lblResultado = QLabel(self.centralwidget)
        self.lblResultado.setObjectName(u"lblResultado")
        self.lblResultado.setWordWrap(True)

        self.verticalLayout.addWidget(self.lblResultado)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)

        self.btnRevisar = QPushButton(self.centralwidget)
        self.btnRevisar.setObjectName(u"btnRevisar")

        self.verticalLayout.addWidget(self.btnRevisar)

        MainWindow.setCentralWidget(self.centralwidget)
#if QT_CONFIG(shortcut)
        self.lblNombre.setBuddy(self.txtNombre)
        self.lblCategoria.setBuddy(self.cmbCategoria)
#endif // QT_CONFIG(shortcut)
        QWidget.setTabOrder(self.txtNombre, self.cmbCategoria)
        QWidget.setTabOrder(self.cmbCategoria, self.btnRevisar)

        self.retranslateUi(MainWindow)

        # Modificaciones manuales del código generado
        self.txtNombre.setClearButtonEnabled(True)

        self.lblResultado.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"AulaPlan - Gesti\u00f3n de proyectos", None))
        self.lblInstrucciones.setText(QCoreApplication.translate("MainWindow", u"Escribe el nombre de tu proyecto", None))
        self.lblNombre.setText(QCoreApplication.translate("MainWindow", u"&Nombre", None))
        self.txtNombre.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Ej.: Biblioteca DAM", None))
        self.lblCategoria.setText(QCoreApplication.translate("MainWindow", u"&Categor\u00eda", None))
        self.cmbCategoria.setItemText(0, QCoreApplication.translate("MainWindow", u"Gesti\u00f3n", None))
        self.cmbCategoria.setItemText(1, QCoreApplication.translate("MainWindow", u"Educaci\u00f3n", None))
        self.cmbCategoria.setItemText(2, QCoreApplication.translate("MainWindow", u"Ocio", None))

        self.lblResultado.setText(QCoreApplication.translate("MainWindow", u"Introduce los datos del proyecto", None))
        self.btnRevisar.setText(QCoreApplication.translate("MainWindow", u"Comprobar proyecto", None))
    # retranslateUi

