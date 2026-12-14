from PySide6 import QtWidgets
from PySide6.QtGui import QPixmap
from interfaces import ui_quadro
import os

class Quadro_Sistema(ui_quadro.Ui_quadro):
    def __init__(self,window):
        self.setupUi(window)

        caminho = os.path.join(
            os.path.dirname(__file__),
            "..",
            "imagens",
            "img_quadro.png"
        )

        moldura = QPixmap(caminho)
        self.lbl_imagem.setPixmap(moldura)
        self.lbl_imagem.setScaledContents(True)
        self.lbl_imagem.raise_()

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Quadro = QtWidgets.QWidget()

    main_class = Quadro_Sistema(Quadro)
    Quadro.show()
    sys.exit(app.exec())