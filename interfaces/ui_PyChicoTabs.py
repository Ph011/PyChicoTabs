# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'PyChicoTabsPQzAjN.ui'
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

class Ui_fundao(object):
    def setupUi(self, fundao):
        if not fundao.objectName():
            fundao.setObjectName(u"fundao")
        fundao.resize(1200, 700)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(fundao.sizePolicy().hasHeightForWidth())
        fundao.setSizePolicy(sizePolicy)
        fundao.setMinimumSize(QSize(1200, 700))
        fundao.setMaximumSize(QSize(1200, 700))
        fundao.setStyleSheet(u"")
        self.frame_rodape = QFrame(fundao)
        self.frame_rodape.setObjectName(u"frame_rodape")
        self.frame_rodape.setGeometry(QRect(150, 490, 884, 170))
        sizePolicy.setHeightForWidth(self.frame_rodape.sizePolicy().hasHeightForWidth())
        self.frame_rodape.setSizePolicy(sizePolicy)
        self.frame_rodape.setMinimumSize(QSize(884, 170))
        self.frame_rodape.setMaximumSize(QSize(884, 170))
        self.frame_rodape.setStyleSheet(u"background-color: transparent;\n"
"border: none;\n"
"")
        self.frame_rodape.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_rodape.setFrameShadow(QFrame.Shadow.Sunken)
        self.frame_logo = QFrame(fundao)
        self.frame_logo.setObjectName(u"frame_logo")
        self.frame_logo.setGeometry(QRect(150, 40, 200, 200))
        sizePolicy.setHeightForWidth(self.frame_logo.sizePolicy().hasHeightForWidth())
        self.frame_logo.setSizePolicy(sizePolicy)
        self.frame_logo.setMinimumSize(QSize(200, 200))
        self.frame_logo.setMaximumSize(QSize(200, 200))
        self.frame_logo.setStyleSheet(u"background-color: transparent;\n"
"border: none;")
        self.frame_logo.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_logo.setFrameShadow(QFrame.Shadow.Raised)
        self.lbl_logo = QLabel(self.frame_logo)
        self.lbl_logo.setObjectName(u"lbl_logo")
        self.lbl_logo.setGeometry(QRect(0, 0, 200, 200))
        sizePolicy.setHeightForWidth(self.lbl_logo.sizePolicy().hasHeightForWidth())
        self.lbl_logo.setSizePolicy(sizePolicy)
        self.lbl_logo.setMinimumSize(QSize(200, 200))
        self.lbl_logo.setMaximumSize(QSize(200, 200))
        self.lbl_logo.setStyleSheet(u"QLabel#lbl_logo {\n"
"    background-color: transparent;\n"
"    border: none;\n"
"}")
        self.frame_menu = QFrame(fundao)
        self.frame_menu.setObjectName(u"frame_menu")
        self.frame_menu.setGeometry(QRect(150, 260, 200, 200))
        sizePolicy.setHeightForWidth(self.frame_menu.sizePolicy().hasHeightForWidth())
        self.frame_menu.setSizePolicy(sizePolicy)
        self.frame_menu.setMinimumSize(QSize(200, 200))
        self.frame_menu.setMaximumSize(QSize(200, 200))
        self.frame_menu.setStyleSheet(u"background-color: transparent;\n"
"border: none;")
        self.frame_menu.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_menu.setFrameShadow(QFrame.Shadow.Raised)
        self.frame_lista = QFrame(fundao)
        self.frame_lista.setObjectName(u"frame_lista")
        self.frame_lista.setGeometry(QRect(811, 40, 220, 420))
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.frame_lista.sizePolicy().hasHeightForWidth())
        self.frame_lista.setSizePolicy(sizePolicy1)
        self.frame_lista.setMinimumSize(QSize(220, 420))
        self.frame_lista.setMaximumSize(QSize(220, 420))
        self.frame_lista.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_lista.setFrameShadow(QFrame.Shadow.Raised)

        self.retranslateUi(fundao)

        QMetaObject.connectSlotsByName(fundao)
    # setupUi

    def retranslateUi(self, fundao):
        fundao.setWindowTitle(QCoreApplication.translate("fundao", u"Form", None))
        self.lbl_logo.setText(QCoreApplication.translate("fundao", u"TextLabel", None))
    # retranslateUi

