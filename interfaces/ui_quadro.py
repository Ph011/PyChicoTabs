# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'quadroLMNZmL.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QLabel, QSizePolicy,
    QWidget)

class Ui_quadro(object):
    def setupUi(self, quadro):
        if not quadro.objectName():
            quadro.setObjectName(u"quadro")
        quadro.resize(250, 250)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(quadro.sizePolicy().hasHeightForWidth())
        quadro.setSizePolicy(sizePolicy)
        quadro.setMinimumSize(QSize(250, 250))
        quadro.setMaximumSize(QSize(250, 250))
        quadro.setStyleSheet(u"background-color: transparent;\n"
"border: none;")
        self.frame_quadro = QFrame(quadro)
        self.frame_quadro.setObjectName(u"frame_quadro")
        self.frame_quadro.setGeometry(QRect(30, 30, 200, 200))
        sizePolicy.setHeightForWidth(self.frame_quadro.sizePolicy().hasHeightForWidth())
        self.frame_quadro.setSizePolicy(sizePolicy)
        self.frame_quadro.setMinimumSize(QSize(200, 200))
        self.frame_quadro.setMaximumSize(QSize(200, 200))
        self.frame_quadro.setStyleSheet(u" background-color: rgba(8, 11, 10, 190);\n"
"    border: 1px solid rgba(57, 255, 20, 120);\n"
"    border-radius: 8px;")
        self.frame_quadro.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_quadro.setFrameShadow(QFrame.Shadow.Raised)
        self.lbl_imagem = QLabel(quadro)
        self.lbl_imagem.setObjectName(u"lbl_imagem")
        self.lbl_imagem.setGeometry(QRect(20, 20, 221, 221))

        self.retranslateUi(quadro)

        QMetaObject.connectSlotsByName(quadro)
    # setupUi

    def retranslateUi(self, quadro):
        quadro.setWindowTitle(QCoreApplication.translate("quadro", u"Form", None))
        self.lbl_imagem.setText(QCoreApplication.translate("quadro", u"TextLabel", None))
    # retranslateUi

