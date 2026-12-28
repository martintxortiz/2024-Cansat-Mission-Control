#######################################################################################
#######################################################################################
###                                                                                                             
###   ██╗    ██╗ █████╗ ██╗   ██╗███████╗███████╗
###   ██║    ██║██╔══██╗██║   ██║██╔════╝██╔════╝
###   ██║ █╗ ██║███████║██║   ██║█████╗  ███████╗
###   ██║███╗██║██╔══██║╚██╗ ██╔╝██╔══╝  ╚════██║
###   ╚███╔███╔╝██║  ██║ ╚████╔╝ ███████╗███████║
###   ╚══╝╚══╝ ╚═╝  ╚═╝  ╚═══╝  ╚══════╝╚══════╝                                                                                                                             
### 
### ★ Tecnoclub Software - WAVES GROUND STATION ★
### Widget-based Analytics and Visualization Environment for Space-systems
###
### By Martin Ortiz
### Version 1.0.0-alpha
### Date 12.2.2023
###
#######################################################################################
#######################################################################################
# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'missions.ui'
##
## Created by: Qt User Interface Compiler version 6.4.2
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
    QSpacerItem, QVBoxLayout, QWidget)
from ..generated import src_rc

class Ui_MissionForm(object):
    def setupUi(self, MissionForm):
        if not MissionForm.objectName():
            MissionForm.setObjectName(u"MissionForm")
        MissionForm.resize(472, 50)
        MissionForm.setMinimumSize(QSize(0, 50))
        MissionForm.setMaximumSize(QSize(16777215, 50))
        MissionForm.setStyleSheet(u"  selection-color: #ffffff;\n"
"  selection-background-color: #6357a3;")
        self.verticalLayout_2 = QVBoxLayout(MissionForm)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.frame = QFrame(MissionForm)
        self.frame.setObjectName(u"frame")
        self.frame.setMinimumSize(QSize(0, 50))
        self.frame.setMaximumSize(QSize(16777215, 50))
        self.frame.setStyleSheet(u"QFrame{\n"
"    font: 500 9.5pt \"Video Med\";\n"
"    border-radius: 4px;\n"
"    background-color: rgba(58, 59, 63, 0.2);\n"
"}\n"
"\n"
"QFrame:hover{\n"
"     background-color: rgba(68, 69, 73, 0.3);\n"
"}\n"
"\n"
"QLabel {\n"
"	background-color: none;\n"
"	border: none;\n"
"	margin-right: 10px;\n"
"}\n"
"\n"
"QLabel:hover {\n"
"	background-color: none;\n"
"	border: none;\n"
"	margin-right: 10px;\n"
"}")
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.verticalLayout = QVBoxLayout(self.frame)
        self.verticalLayout.setSpacing(4)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(4, 4, 4, 4)
        self.titleLabel = QLabel(self.frame)
        self.titleLabel.setObjectName(u"titleLabel")
        self.titleLabel.setStyleSheet(u"QLabel{\n"
"	\n"
"	\n"
"	font: 300 11pt \"Video Light\";\n"
"	color: rgba(255, 255, 255, 0.4);\n"
"	border:0;\n"
"	background: rgba(0,0,0,0);\n"
"}")

        self.verticalLayout.addWidget(self.titleLabel)

        self.descripTionLabel = QLabel(self.frame)
        self.descripTionLabel.setObjectName(u"descripTionLabel")
        self.descripTionLabel.setStyleSheet(u"QLabel{\n"
"	\n"
"	\n"
"	font: 300 8.5pt \"Video Light\";\n"
"	color: rgba(255, 255, 255, 0.4);\n"
"	border:0;\n"
"	background: rgba(0,0,0,0);\n"
"}")

        self.verticalLayout.addWidget(self.descripTionLabel)

        self.verticalSpacer = QSpacerItem(20, 2, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.verticalLayout_2.addWidget(self.frame)


        self.retranslateUi(MissionForm)

        QMetaObject.connectSlotsByName(MissionForm)
    # setupUi

    def retranslateUi(self, MissionForm):
        MissionForm.setWindowTitle(QCoreApplication.translate("MissionForm", u"Form", None))
        self.titleLabel.setText(QCoreApplication.translate("MissionForm", u"TextLabel", None))
        self.descripTionLabel.setText(QCoreApplication.translate("MissionForm", u"TextLabel", None))
    # retranslateUi

