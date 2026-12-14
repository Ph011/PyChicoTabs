from PySide6 import QtWidgets
from PySide6.QtGui import QPixmap
from interfaces import ui_PyChicoTabs
from componentes import rodape


class PyChicoTabs_Sistema(ui_PyChicoTabs.Ui_fundao):
    def __init__(self,window):
        self.setupUi(window)
        self.fundao = window

        self.rodape = rodape.Rodape_Sistema(self.frame_rodape)

        self.fundao.setStyleSheet("""
            QWidget#fundao {
                border-image: url("imagens/img_fundo.png") 0 0 0 0 stretch stretch;
            }
        """)



if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    PyChicoTabs = QtWidgets.QWidget()

    main_class = PyChicoTabs_Sistema(PyChicoTabs)
    PyChicoTabs.show()
    sys.exit(app.exec())
