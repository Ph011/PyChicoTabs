from PySide6 import QtWidgets
from interfaces import ui_rodape
from PySide6.QtCore import QTimer
from utilitarios import data
from PySide6.QtGui import QPixmap

from pathlib import Path

class Rodape_Sistema(ui_rodape.Ui_frame_rodape):
    def __init__(self,window):
        self.setupUi(window)
        print(self.__dict__.keys())
        moldura = QPixmap("../imagens/img_rodape.png")
        self.lbl_moldura.setPixmap(moldura)
        self.lbl_moldura.setScaledContents(True)
        self.lbl_moldura.raise_()
        print("Imagem:",moldura.size())
        print("Label:",self.lbl_moldura.size())

        self.relogio = QTimer()
        self.relogio.timeout.connect(self.AtualizarHora)
        self.relogio.start(1000)

    def AtualizarHora(self):
        try:
            self.lbl_relogio.setText(data.DiaHorario.horario())
            self.lbl_dia.setText(data.DiaHorario.dia())
        except (AttributeError, TypeError, RuntimeError, OSError):
            self.lbl_relogio.setText("อีโม")
            self.lbl_dia.setText("ชิโก้ เบนโตะ")

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Rodape = QtWidgets.QWidget()

    main_class = Rodape_Sistema(Rodape)
    Rodape.show()
    sys.exit(app.exec())