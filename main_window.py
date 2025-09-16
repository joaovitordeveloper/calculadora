from PySide6.QtWidgets import (QMainWindow, QVBoxLayout, QWidget)

class MainWindow(QMainWindow):
    def __init__(self, parent: QWidget | None = None, *args, **kwargs) -> None:
        super().__init__(parent, *args, **kwargs)

        # configuração do layout basico
        self.cw = QWidget()
        self.vlayout = QVBoxLayout()
        self.cw.setLayout(self.vlayout)
        self.setCentralWidget(self.cw)


    def createNameWindow(self):
        # título da janela
        self.setWindowTitle('Calculadora do João')

    def adjustFixedSize(self):

        # ultima coisa a ser feita na execução
        self.adjustSize()
        self.setFixedSize(self.width(), self.height())

    def addToVLayout(self, widget: QWidget):
        self.vlayout.addWidget(widget)