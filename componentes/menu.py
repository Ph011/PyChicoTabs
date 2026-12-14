from PySide6 import QtWidgets, QtCore
from componentes import quadro

class Menu_sistema:
    def __init__(self, window):
        self.window = window
        self.menu = quadro.Quadro_Sistema(window)
        self.botoes = []

        self.CriaBotao("Componentes","Imagens","Utilitarios")

    def CriaBotao(self, *nomes):
        grupo = QtWidgets.QButtonGroup(self.window)
        grupo.setExclusive(True)
        for i,nome in enumerate(nomes):
            botao = QtWidgets.QPushButton(nome.upper(), self.window)
            botao.setCheckable(True)
            botao.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)
            grupo.addButton(botao)
            x = 67
            y = 60 + (i * 55)
            botao.setGeometry(x, y, 130, 40)
            botao.setStyleSheet("""
     QPushButton {
        background-color: #101410;
        color: #A5B5A7;
        border-top: 2px solid #75FF75;
        border-left: 2px solid #75FF75;
        border-right: 3px solid #174D17;
        border-bottom: 3px solid #174D17;
        border-radius: 6px;
        font-family: 'Iceland';
        font-size: 18px;
    }
    QPushButton:hover {
    border: 1px solid #A5FF8A;
    background-color: #1A241A;
    color: #39FF14;
}
    QPushButton:pressed {
        background-color: #39FF14;
        color: #101410;
        border-top: 3px solid #174D17;
        border-left: 3px solid #174D17;
        border-right: 2px solid #75FF75;
        border-bottom: 2px solid #75FF75;
        padding-top: 3px;
        padding-left: 3px;
    }
QPushButton:checked {
    background-color: #39FF14;
    color: #101410;
    border-top: 3px solid #174D17;
    border-left: 3px solid #174D17;
    border-right: 2px solid #75FF75;
    border-bottom: 2px solid #75FF75;
    padding-top: 3px;
    padding-left: 3px;
}
QPushButton:focus {
    outline: none;
    border: 2px solid #A5FF8A;
}
QPushButton:disabled {
    background-color: #181B18;
    color: #555D55;
    border: 1px solid #303830;
}
""")
            botao.show()
            self.botoes.append(botao)


if __name__ == "__main__":
    import sys

    app = QtWidgets.QApplication(sys.argv)
    Menu = QtWidgets.QWidget()

    main_class = Menu_sistema(Menu)

    Menu.show()
    sys.exit(app.exec())