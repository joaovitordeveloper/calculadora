from PySide6.QtWidgets import QLineEdit
from variables import BIG_FONT_SIZE, TEXT_MARGIN, MINIMUM_WIDTH, MEDIUM_FONT_SIZE, SMALL_FONT_SIZE
from PySide6.QtCore import Qt

class Display(QLineEdit):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.configStyle()

    def configStyle(self):
        # abaixo temos a definição de margens simplificada que da o
        # mesmo que o código a segir
        # [TEXT_MARGIN, TEXT_MARGIN, TEXT_MARGIN, TEXT_MARGIN]
        margins = [TEXT_MARGIN for _ in range(4)]
        self.setStyleSheet(f'font-size: {SMALL_FONT_SIZE}px;')
        #define o tamanho maximo da janela
        self.setMinimumHeight(MEDIUM_FONT_SIZE)
        self.setMinimumWidth(MINIMUM_WIDTH)
        # alinha o texto a direita
        self.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.setTextMargins(*margins)