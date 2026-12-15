# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'listaZYiCVz.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QListWidget, QListWidgetItem,
    QSizePolicy, QTabWidget, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(240, 460)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(Form.sizePolicy().hasHeightForWidth())
        Form.setSizePolicy(sizePolicy)
        Form.setMinimumSize(QSize(240, 460))
        Form.setMaximumSize(QSize(240, 460))
        Form.setStyleSheet(u"background-color: transparent;\n"
"border: none;")
        self.tabWidget = QTabWidget(Form)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tabWidget.setGeometry(QRect(0, 0, 220, 420))
        sizePolicy.setHeightForWidth(self.tabWidget.sizePolicy().hasHeightForWidth())
        self.tabWidget.setSizePolicy(sizePolicy)
        self.tabWidget.setMinimumSize(QSize(2, 420))
        self.tabWidget.setMaximumSize(QSize(220, 420))
        self.tabWidget.setStyleSheet(u"background-color: transparent;\n"
"border: none;")
        self.Bem_Vindo = QWidget()
        self.Bem_Vindo.setObjectName(u"Bem_Vindo")
        self.Bem_Vindo.setMinimumSize(QSize(220, 420))
        self.Bem_Vindo.setMaximumSize(QSize(220, 420))
        self.Bem_Vindo.setStyleSheet(u"background-color: transparent;\n"
"border: none;")
        self.tabWidget.addTab(self.Bem_Vindo, "")
        self.bugou = QWidget()
        self.bugou.setObjectName(u"bugou")
        self.bugou.setMinimumSize(QSize(220, 420))
        self.bugou.setMaximumSize(QSize(220, 420))
        self.bugou.setStyleSheet(u"background-color: transparent;\n"
"border: none;")
        self.tabWidget.addTab(self.bugou, "")
        self.componentes = QWidget()
        self.componentes.setObjectName(u"componentes")
        self.componentes.setMinimumSize(QSize(220, 420))
        self.componentes.setMaximumSize(QSize(220, 420))
        self.componentes.setStyleSheet(u"background-color: transparent;\n"
"border: none;")
        self.lista_componentes = QListWidget(self.componentes)
        self.lista_componentes.setObjectName(u"lista_componentes")
        self.lista_componentes.setGeometry(QRect(10, 0, 220, 420))
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.lista_componentes.sizePolicy().hasHeightForWidth())
        self.lista_componentes.setSizePolicy(sizePolicy1)
        self.lista_componentes.setMinimumSize(QSize(220, 420))
        self.lista_componentes.setMaximumSize(QSize(220, 420))
        self.lista_componentes.setStyleSheet(u"QListWidget {\n"
"	background-color: rgba(8, 11, 10, 190);\n"
"    border: 1px solid rgba(57, 255, 20, 120);\n"
"    color: #A5B5A7;\n"
"    border-radius: 5px;\n"
"    font-family: 'Iceland';\n"
"    font-size: 18px;\n"
"    outline: none;\n"
"}\n"
"\n"
"QListWidget::item {\n"
"    background-color: #101410;\n"
"    color: #A5B5A7;\n"
"    padding: 8px;\n"
"    border-bottom: 1px solid #174D17;\n"
"}\n"
"\n"
"QListWidget::item:hover {\n"
"    background-color: #1A241A;\n"
"    color: #39FF14;\n"
"}\n"
"\n"
"QListWidget::item:selected {\n"
"    background-color: #39FF14;\n"
"    color: #101410;\n"
"}")
        self.lista_componentes.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tabWidget.addTab(self.componentes, "")
        self.imagens = QWidget()
        self.imagens.setObjectName(u"imagens")
        self.imagens.setMinimumSize(QSize(220, 420))
        self.imagens.setMaximumSize(QSize(220, 420))
        self.imagens.setStyleSheet(u"background-color: transparent;\n"
"border: none;")
        self.lista_imagens = QListWidget(self.imagens)
        self.lista_imagens.setObjectName(u"lista_imagens")
        self.lista_imagens.setGeometry(QRect(0, 0, 220, 420))
        sizePolicy.setHeightForWidth(self.lista_imagens.sizePolicy().hasHeightForWidth())
        self.lista_imagens.setSizePolicy(sizePolicy)
        self.lista_imagens.setMinimumSize(QSize(220, 420))
        self.lista_imagens.setMaximumSize(QSize(220, 420))
        self.lista_imagens.setStyleSheet(u"QListWidget {\n"
"	background-color: rgba(8, 11, 10, 190);\n"
"    border: 1px solid rgba(57, 255, 20, 120);\n"
"    color: #A5B5A7;\n"
"    border-radius: 5px;\n"
"    font-family: 'Iceland';\n"
"    font-size: 18px;\n"
"    outline: none;\n"
"}\n"
"\n"
"QListWidget::item {\n"
"    background-color: #101410;\n"
"    color: #A5B5A7;\n"
"    padding: 8px;\n"
"    border-bottom: 1px solid #174D17;\n"
"}\n"
"\n"
"QListWidget::item:hover {\n"
"    background-color: #1A241A;\n"
"    color: #39FF14;\n"
"}\n"
"\n"
"QListWidget::item:selected {\n"
"    background-color: #39FF14;\n"
"    color: #101410;\n"
"}")
        self.lista_imagens.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tabWidget.addTab(self.imagens, "")
        self.utilitarios = QWidget()
        self.utilitarios.setObjectName(u"utilitarios")
        self.utilitarios.setMinimumSize(QSize(220, 420))
        self.utilitarios.setMaximumSize(QSize(220, 420))
        self.utilitarios.setStyleSheet(u"background-color: transparent;\n"
"border: none;")
        self.lista_utilitarios = QListWidget(self.utilitarios)
        self.lista_utilitarios.setObjectName(u"lista_utilitarios")
        self.lista_utilitarios.setGeometry(QRect(0, 0, 220, 420))
        sizePolicy.setHeightForWidth(self.lista_utilitarios.sizePolicy().hasHeightForWidth())
        self.lista_utilitarios.setSizePolicy(sizePolicy)
        self.lista_utilitarios.setMinimumSize(QSize(220, 420))
        self.lista_utilitarios.setMaximumSize(QSize(220, 420))
        self.lista_utilitarios.setStyleSheet(u"QListWidget {\n"
"	background-color: rgba(8, 11, 10, 190);\n"
"    border: 1px solid rgba(57, 255, 20, 120);\n"
"    color: #A5B5A7;\n"
"    border-radius: 5px;\n"
"    font-family: 'Iceland';\n"
"    font-size: 18px;\n"
"    outline: none;\n"
"}\n"
"\n"
"QListWidget::item {\n"
"    background-color: #101410;\n"
"    color: #A5B5A7;\n"
"    padding: 8px;\n"
"    border-bottom: 1px solid #174D17;\n"
"}\n"
"\n"
"QListWidget::item:hover {\n"
"    background-color: #1A241A;\n"
"    color: #39FF14;\n"
"}\n"
"\n"
"QListWidget::item:selected {\n"
"    background-color: #39FF14;\n"
"    color: #101410;\n"
"}")
        self.lista_utilitarios.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tabWidget.addTab(self.utilitarios, "")

        self.retranslateUi(Form)

        self.tabWidget.setCurrentIndex(4)


        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.Bem_Vindo), QCoreApplication.translate("Form", u"Tab 1", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.bugou), QCoreApplication.translate("Form", u"Tab 2", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.componentes), QCoreApplication.translate("Form", u"P\u00e1gina", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.imagens), QCoreApplication.translate("Form", u"P\u00e1gina", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.utilitarios), QCoreApplication.translate("Form", u"P\u00e1gina", None))
    # retranslateUi

