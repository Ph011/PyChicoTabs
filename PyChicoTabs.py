from PySide6 import QtWidgets , QtCore
from PySide6.QtGui import QPixmap
from interfaces import ui_PyChicoTabs
from componentes import rodape , quadro, menu, lista
import os 


class PyChicoTabs_Sistema(ui_PyChicoTabs.Ui_fundao):
    def __init__(self,window):
        self.setupUi(window)
        print([item for item in dir(self) if "quadro" in item.lower()])
        self.fundao = window
        self.quadro1 = quadro.Quadro_Sistema(self.frame_logo)
        self.rodape = rodape.Rodape_Sistema(self.frame_rodape)
        self.menu = menu.Menu_sistema(self.frame_menu)
        self.menu.CriaBotao("Componentes","Imagens","Utilitarios")

        self.lista = lista.Lista_Sistema(self.frame_lista)

        self.lista.lista_componentes.itemClicked.connect(
            lambda item: self.tabWidget.setCurrentIndex(2)
        )

        self.lista.lista_imagens.itemClicked.connect(
            lambda item: self.tabWidget.setCurrentIndex(3)
        )

        self.lista.lista_utilitarios.itemClicked.connect(
            lambda item: self.tabWidget.setCurrentIndex(4)
        )

        self.fundao.setStyleSheet("""
            QWidget#fundao {
                border-image: url("imagens/img_fundo.png") 0 0 0 0 stretch stretch;
            }
        """)

        caminho_logo = os.path.join(
            os.path.dirname(__file__),
            "imagens",
            "img_logo"
        )

        moldura_logo = QPixmap(caminho_logo)

        self.quadro = quadro.Quadro_Sistema(self.frame_logo)

        imagem = QPixmap(caminho_logo).scaled(
            240, 240,
            QtCore.Qt.AspectRatioMode.KeepAspectRatio,
            QtCore.Qt.TransformationMode.SmoothTransformation
        )
        self.lbl_logo.setGeometry(31, 30, 250, 250)
        self.lbl_logo.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.lbl_logo.setPixmap(imagem)
        self.lbl_logo.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.lbl_logo.raise_()

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    PyChicoTabs = QtWidgets.QWidget()

    main_class = PyChicoTabs_Sistema(PyChicoTabs)
    PyChicoTabs.show()
    sys.exit(app.exec())
