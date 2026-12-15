from PySide6 import QtWidgets
from PySide6.QtGui import QPixmap
from interfaces import ui_lista
import os

class Lista_Sistema(ui_lista.Ui_Form):
    def __init__(self,window):
        self.setupUi(window)
        self.tabWidget.tabBar().hide()
        caminho = os.path.join(
            os.path.dirname(__file__),
            "..",
            "imagens",
            "img_lista"
        )

       #moldura = QPixmap(caminho)
        #self.lbl_moldura.setPixmap(moldura)
        #self.lbl_moldura.setScaledContents(True)
        #self.lbl_moldura.raise_()

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Lista = QtWidgets.QWidget()

    main_class = Lista_Sistema(Lista)
    Lista.show()
    sys.exit(app.exec())