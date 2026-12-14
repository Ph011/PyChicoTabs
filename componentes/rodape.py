from PySide6 import QtWidgets
from interfaces import ui_rodape
from PySide6.QtCore import QTimer
from utilitarios import data
from PySide6.QtGui import QPixmap
import os

class Rodape_Sistema(ui_rodape.Ui_frame_rodape):
    def __init__(self,window):
        self.setupUi(window)

        caminho = os.path.join(
            os.path.dirname(__file__),
            "..",
            "imagens",
            "img_rodape.png"
        )

        moldura = QPixmap(caminho)
        self.lbl_moldura.setPixmap(moldura)
        self.lbl_moldura.setScaledContents(True)
        self.lbl_moldura.raise_()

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