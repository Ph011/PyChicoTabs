# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'rodapeVVHhLa.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QLabel, QPushButton,
    QSizePolicy, QWidget)

class Ui_frame_rodape(object):
    def setupUi(self, frame_rodape):
        if not frame_rodape.objectName():
            frame_rodape.setObjectName(u"frame_rodape")
        frame_rodape.setEnabled(True)
        frame_rodape.resize(884, 170)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(frame_rodape.sizePolicy().hasHeightForWidth())
        frame_rodape.setSizePolicy(sizePolicy)
        frame_rodape.setMinimumSize(QSize(860, 130))
        frame_rodape.setMaximumSize(QSize(900, 170))
        frame_rodape.setStyleSheet(u"\n"
"background-color: transparent;\n"
"border: none;\n"
"")
        self.frame = QFrame(frame_rodape)
        self.frame.setObjectName(u"frame")
        self.frame.setEnabled(False)
        self.frame.setGeometry(QRect(35, 30, 830, 105))
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.frame.sizePolicy().hasHeightForWidth())
        self.frame.setSizePolicy(sizePolicy1)
        self.frame.setMinimumSize(QSize(830, 105))
        self.frame.setMaximumSize(QSize(830, 105))
        self.frame.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.frame.setStyleSheet(u"QFrame#frame {\n"
"    background-color: #101410;\n"
"    border: 2px solid #00FF00;\n"
"    border-radius: 10px;\n"
"}")
        self.frame.setFrameShape(QFrame.Shape.NoFrame)
        self.frame.setFrameShadow(QFrame.Shadow.Sunken)
        self.frame.setLineWidth(0)
        self.frame.setMidLineWidth(0)
        self.lbl_status = QLabel(self.frame)
        self.lbl_status.setObjectName(u"lbl_status")
        self.lbl_status.setGeometry(QRect(70, 30, 101, 41))
        self.lbl_status.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.lbl_status.setStyleSheet(u"QLabel {\n"
"    color: #36C95B;\n"
"    font-family: \"Silkscreen\";\n"
"    font-size: 33px;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_status.setAlignment(Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lbl_dia = QLabel(self.frame)
        self.lbl_dia.setObjectName(u"lbl_dia")
        self.lbl_dia.setGeometry(QRect(510, 30, 191, 51))
        self.lbl_dia.setStyleSheet(u"QLabel {\n"
"    color: #A5B5A7;\n"
"    font-family: \"Iceland\";\n"
"    font-size: 23px;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_dia.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignVCenter)
        self.lbl_relogio = QLabel(self.frame)
        self.lbl_relogio.setObjectName(u"lbl_relogio")
        self.lbl_relogio.setGeometry(QRect(700, 30, 121, 51))
        self.lbl_relogio.setMinimumSize(QSize(100, 0))
        self.lbl_relogio.setStyleSheet(u"QLabel {\n"
"    color: #69D982;\n"
"    font-family: \"Iceland\";\n"
"    font-size: 33px;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_relogio.setTextFormat(Qt.TextFormat.AutoText)
        self.lbl_relogio.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignVCenter)
        self.lbl_relogio.setMargin(10)
        self.lbl_relogio.setIndent(10)
        self.pushButton = QPushButton(self.frame)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setGeometry(QRect(30, 40, 22, 22))
        self.pushButton.setMinimumSize(QSize(22, 22))
        self.pushButton.setMaximumSize(QSize(22, 22))
        self.pushButton.setStyleSheet(u"QPushButton {\n"
"    background-color: #36C95B;\n"
"    border: none;\n"
"    border-radius: 10px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #69D982;\n"
"}")
        self.label = QLabel(self.frame)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(140, -10, 121, 61))
        self.label.setStyleSheet(u"QLabel {\n"
"    color: #A5B5A7;\n"
"    font-family: \"Iceland\";\n"
"    font-size: 13px;\n"
"    font-weight: bold;\n"
"}")
        self.lbl_moldura = QLabel(frame_rodape)
        self.lbl_moldura.setObjectName(u"lbl_moldura")
        self.lbl_moldura.setGeometry(QRect(20, 21, 861, 124))
        self.lbl_moldura.setStyleSheet(u"background-color: transparent;\n"
"border: none;")

        self.retranslateUi(frame_rodape)

        QMetaObject.connectSlotsByName(frame_rodape)
    # setupUi

    def retranslateUi(self, frame_rodape):
        frame_rodape.setWindowTitle(QCoreApplication.translate("frame_rodape", u"Form", None))
        self.lbl_status.setText(QCoreApplication.translate("frame_rodape", u"ON", None))
        self.lbl_dia.setText(QCoreApplication.translate("frame_rodape", u"DOM 13 DEZ 2026", None))
        self.lbl_relogio.setText(QCoreApplication.translate("frame_rodape", u"09:16", None))
        self.pushButton.setText("")
        self.label.setText(QCoreApplication.translate("frame_rodape", u"Chico Bento Emo\u2122", None))
        self.lbl_moldura.setText(QCoreApplication.translate("frame_rodape", u"TextLabel", None))
    # retranslateUi

