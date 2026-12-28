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
## Form generated from reading UI file 'settings.ui'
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
from PySide6.QtWidgets import (QAbstractSpinBox, QApplication, QComboBox, QFrame,
    QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QSpacerItem, QSpinBox, QVBoxLayout,
    QWidget)
from ..generated import src_rc

class Ui_SettingsForm(object):
    def setupUi(self, SettingsForm):
        if not SettingsForm.objectName():
            SettingsForm.setObjectName(u"SettingsForm")
        SettingsForm.resize(1225, 70)
        SettingsForm.setMinimumSize(QSize(0, 70))
        SettingsForm.setMaximumSize(QSize(16777215, 70))
        SettingsForm.setStyleSheet(u"  selection-color: #ffffff;\n"
"  selection-background-color: #6357a3;")
        self.verticalLayout_2 = QVBoxLayout(SettingsForm)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.Config_1 = QFrame(SettingsForm)
        self.Config_1.setObjectName(u"Config_1")
        self.Config_1.setMinimumSize(QSize(0, 70))
        self.Config_1.setMaximumSize(QSize(16777215, 70))
        self.Config_1.setStyleSheet(u"QFrame{\n"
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
        self.Config_1.setFrameShape(QFrame.NoFrame)
        self.Config_1.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.Config_1)
        self.horizontalLayout_2.setSpacing(9)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(25, 0, 25, 0)
        self.name_desc = QFrame(self.Config_1)
        self.name_desc.setObjectName(u"name_desc")
        self.name_desc.setStyleSheet(u"border: none;\n"
"background-color: rgba(255, 255, 255, 0);")
        self.name_desc.setFrameShape(QFrame.NoFrame)
        self.name_desc.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_4 = QHBoxLayout(self.name_desc)
        self.horizontalLayout_4.setSpacing(0)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.more_name_desc = QFrame(self.name_desc)
        self.more_name_desc.setObjectName(u"more_name_desc")
        self.more_name_desc.setStyleSheet(u"border: none;\n"
"background-color: rgba(255, 255, 255, 0);")
        self.more_name_desc.setFrameShape(QFrame.StyledPanel)
        self.more_name_desc.setFrameShadow(QFrame.Raised)
        self.verticalLayout = QVBoxLayout(self.more_name_desc)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 9, 0, 9)
        self.profile = QLabel(self.more_name_desc)
        self.profile.setObjectName(u"profile")
        self.profile.setMinimumSize(QSize(65, 55))
        self.profile.setMaximumSize(QSize(65, 55))
        self.profile.setStyleSheet(u"border-radius: 4px;\n"
"color: rgba(255, 255, 255, 0.45);\n"
"border: 1.5px solid rgba(150, 150, 150, 1);\n"
"background-color: rgba(0, 0, 0, 0.2);")
        self.profile.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.profile)


        self.horizontalLayout_4.addWidget(self.more_name_desc)

        self.frame = QFrame(self.name_desc)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.frame)
        self.verticalLayout_3.setSpacing(4)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, -1, 0, -1)
        self.frame_2 = QFrame(self.frame)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setFrameShape(QFrame.NoFrame)
        self.frame_2.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_6 = QHBoxLayout(self.frame_2)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.label_config_name = QLabel(self.frame_2)
        self.label_config_name.setObjectName(u"label_config_name")
        self.label_config_name.setStyleSheet(u"QLabel{\n"
"	font: 600 15pt \"Video SemBd\";\n"
"	color: rgba(255, 255, 255, 0.6);\n"
"	border:0;\n"
"	background: rgba(0,0,0,0);\n"
"}")

        self.horizontalLayout_6.addWidget(self.label_config_name)

        self.restart = QLabel(self.frame_2)
        self.restart.setObjectName(u"restart")
        self.restart.setStyleSheet(u"color: rgb(170, 0, 0);")

        self.horizontalLayout_6.addWidget(self.restart)


        self.verticalLayout_3.addWidget(self.frame_2)

        self.description_label = QLabel(self.frame)
        self.description_label.setObjectName(u"description_label")
        self.description_label.setMinimumSize(QSize(200, 0))
        self.description_label.setMaximumSize(QSize(16777215, 16777215))
        self.description_label.setStyleSheet(u"QLabel{\n"
"	\n"
"	\n"
"	font: 300 11pt \"Video Light\";\n"
"	color: rgba(255, 255, 255, 0.4);\n"
"	border:0;\n"
"	background: rgba(0,0,0,0);\n"
"}")

        self.verticalLayout_3.addWidget(self.description_label)


        self.horizontalLayout_4.addWidget(self.frame)


        self.horizontalLayout_2.addWidget(self.name_desc)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer)

        self.widgetcontainer = QFrame(self.Config_1)
        self.widgetcontainer.setObjectName(u"widgetcontainer")
        self.widgetcontainer.setStyleSheet(u"QFrame{\n"
"	border: none;\n"
"	background-color: none;\n"
"	border-radius: none;}")
        self.widgetcontainer.setFrameShape(QFrame.StyledPanel)
        self.widgetcontainer.setFrameShadow(QFrame.Raised)
        self.horizontalLayout = QHBoxLayout(self.widgetcontainer)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_2)

        self.folder = QPushButton(self.widgetcontainer)
        self.folder.setObjectName(u"folder")
        self.folder.setMinimumSize(QSize(190, 33))
        self.folder.setMaximumSize(QSize(190, 33))
        self.folder.setCursor(QCursor(Qt.PointingHandCursor))
        self.folder.setStyleSheet(u"QPushButton {\n"
"    font: 500 10.5pt \"Video Med\";\n"
"    padding-left: 8px;\n"
"    border-radius: 4px;\n"
"    color: rgba(255, 255, 255, 0.45);\n"
"    border: 1px solid rgba(0, 0, 0, 0.4);\n"
"    background-color: rgba(0, 0, 0, 0.2);\n"
"    text-align: left;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 0, 0, 0.4);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(0, 0, 0, 0.5);\n"
"}")

        self.horizontalLayout.addWidget(self.folder)

        self.string = QLineEdit(self.widgetcontainer)
        self.string.setObjectName(u"string")
        self.string.setMinimumSize(QSize(120, 33))
        self.string.setMaximumSize(QSize(120, 33))
        self.string.setStyleSheet(u"QLineEdit{\n"
"	font: 600 10.5pt \"Video SemBd\";\n"
"	padding-left: 5px;\n"
"	padding-right: 5px;\n"
"	border-radius: 4px;\n"
"	color: rgba(255, 255, 255, 0.45); \n"
"    border: 1px solid rgba(0,0,0,0.4);\n"
"    background-color: rgba(0,0,0,0.2);\n"
"}\n"
"QLineEdit:hover{\n"
"	background-color: rgba(0,0,0,0.4);\n"
"}")
        self.string.setAlignment(Qt.AlignCenter)

        self.horizontalLayout.addWidget(self.string)

        self.misc = QPushButton(self.widgetcontainer)
        self.misc.setObjectName(u"misc")
        self.misc.setMinimumSize(QSize(120, 33))
        self.misc.setMaximumSize(QSize(120, 33))
        self.misc.setCursor(QCursor(Qt.PointingHandCursor))
        self.misc.setStyleSheet(u"QPushButton {\n"
"    font: 500 10.5pt \"Video Med\";\n"
"    padding-left: 8px;\n"
"    border-radius: 4px;\n"
"    color: rgba(255, 255, 255, 0.45);\n"
"    border: 1px solid rgba(0, 0, 0, 0.4);\n"
"    background-color: rgba(0, 0, 0, 0.2);\n"
"    text-align: center;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 0, 0, 0.4);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(0, 0, 0, 0.5);\n"
"}")

        self.horizontalLayout.addWidget(self.misc)

        self.options = QComboBox(self.widgetcontainer)
        self.options.setObjectName(u"options")
        self.options.setMinimumSize(QSize(120, 33))
        self.options.setMaximumSize(QSize(120, 33))
        self.options.setCursor(QCursor(Qt.PointingHandCursor))
        self.options.setStyleSheet(u"QComboBox {\n"
"    font: 500 10.5pt \"Video Med\";\n"
"    padding-left: 8px;\n"
"    border-radius: 4px;\n"
"    color: rgba(255, 255, 255, 0.45);\n"
"    border: 1px solid rgba(0, 0, 0, 0.4);\n"
"    background-color: rgba(0, 0, 0, 0.2);\n"
"    text-align: center;\n"
"}\n"
"\n"
"QComboBox:hover {\n"
"    background-color: rgba(0, 0, 0, 0.4);\n"
"}\n"
"\n"
"QComboBox:drop-down {\n"
"    border: 0px;\n"
"    border-radius: 0px;\n"
"	font: 500 14.5pt \"Video Med\";\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"	\n"
"	image: url(:/light/icons/light/down_arrow.png);\n"
"	width: 10px;\n"
"	height: 10px;\n"
"	margin-right: 10px;\n"
"}\n"
"\n"
"QFrame {\n"
"    color: rgba(255, 255, 255, 0.6);\n"
"    background-color: rgba(52, 73, 94, 0.3);\n"
"    font: 500 14.5pt \"Video Med\";\n"
"	padding: 5px;\n"
"}\n"
"QComboBox QAbstractItem {\n"
"  padding: 4px 8px;\n"
"  border-radius: 4px;\n"
"  selection-background-color: none;\n"
"  border: none;\n"
"	border-bottom: 1px rgba(255,255,255,0.4);\n"
"	font: 500 14.5pt \"Vide"
                        "o Med\";\n"
"}\n"
"QComboBox QAbstractItem::item {\n"
"  padding: 4px 8px;\n"
"  border-radius: 4px;\n"
"font: 500 14.5pt \"Video Med\";\n"
"}\n"
"\n"
"QComboBox QAbstractItemView::item:selected {\n"
"  border: none;\n"
"  background-color: #6357a4;\n"
"font: 500 14.5pt \"Video Med\";\n"
"}\n"
"\n"
"QListView {\n"
"  border-radius: 4px;\n"
"  border: 1px solid #2b2d30;\n"
"  background-color: #12141a;\n"
"font: 500 14.5pt \"Video Med\";\n"
"  outline: none;\n"
"}")
        self.options.setSizeAdjustPolicy(QComboBox.AdjustToContents)

        self.horizontalLayout.addWidget(self.options)

        self.toggle = QFrame(self.widgetcontainer)
        self.toggle.setObjectName(u"toggle")
        self.toggle.setStyleSheet(u"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(0, 0, 0, 0.5);\n"
"}")
        self.toggle.setFrameShape(QFrame.NoFrame)
        self.toggle.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_5 = QHBoxLayout(self.toggle)
        self.horizontalLayout_5.setSpacing(0)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.btn_on = QPushButton(self.toggle)
        self.btn_on.setObjectName(u"btn_on")
        self.btn_on.setMinimumSize(QSize(60, 33))
        self.btn_on.setMaximumSize(QSize(60, 33))
        self.btn_on.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_on.setStyleSheet(u"QPushButton{\n"
"	padding: 1px 15px 1px 15px;\n"
"    font: 500 9.5pt \"Video Med\";\n"
"    border-radius: 4px;\n"
"    color: rgba(255, 255, 255, 0.45);\n"
"    border: 1px solid rgba(0, 0, 0, 0.4);\n"
"    background-color: rgba(0, 0, 0, 0.2);\n"
"\n"
"	border-top-left-radius: 4px;\n"
"	border-bottom-left-radius: 4px;\n"
"	border-top-right-radius: 0px;\n"
"	border-bottom-right-radius: 0px;\n"
"	border-right: 0px;\n"
"	\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 0, 0, 0.4);\n"
"}\n"
"\n"
"QPushButton:checked{\n"
"	color: rgb(255,255,255);\n"
"	background-color: rgba(186, 220, 88,0.5);\n"
"	border: 1px solid  rgba(106, 176, 76,0.8);\n"
"	border-right: 0px;\n"
"	color: rgba(255, 255, 255, 0.65);\n"
"	font: 500 10.5pt \"Video Med\";\n"
"}")
        self.btn_on.setCheckable(True)
        self.btn_on.setChecked(True)

        self.horizontalLayout_5.addWidget(self.btn_on)

        self.btn_off = QPushButton(self.toggle)
        self.btn_off.setObjectName(u"btn_off")
        self.btn_off.setMinimumSize(QSize(60, 33))
        self.btn_off.setMaximumSize(QSize(60, 33))
        self.btn_off.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_off.setStyleSheet(u"QPushButton{\n"
"	padding: 1px 15px 1px 15px;\n"
"    color: rgba(255, 255, 255, 0.8);\n"
" 	font: 500 9.5pt \"Video Med\";\n"
"    border-radius: 4px;\n"
"    color: rgba(255, 255, 255, 0.45);\n"
"    border: 1px solid rgba(0, 0, 0, 0.4);\n"
"    background-color: rgba(0, 0, 0, 0.2);\n"
"\n"
"	border-left: 0px;\n"
"	border-top-left-radius: 0;\n"
"	border-bottom-left-radius: 0;\n"
"	border-top-right-radius: 4px;\n"
"	border-bottom-right-radius: 4px;\n"
"\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 0, 0, 0.4);\n"
"}\n"
"\n"
"QPushButton:checked{\n"
"    border: 1px solid rgba(235, 77, 75,0.8);\n"
"    background-color: rgba(255, 121, 121,0.5);\n"
"	border-left: 0px;\n"
"	color: rgba(255, 255, 255, 0.65);\n"
"	font: 63 10.5pt \"Video SemBd\";\n"
"\n"
"}")
        self.btn_off.setCheckable(True)
        self.btn_off.setChecked(False)

        self.horizontalLayout_5.addWidget(self.btn_off)


        self.horizontalLayout.addWidget(self.toggle)

        self.integer = QFrame(self.widgetcontainer)
        self.integer.setObjectName(u"integer")
        self.integer.setStyleSheet(u"QPushButton {\n"
"	font: 600 11.5pt \"Video SemBd\";\n"
"	padding-left: 5px;\n"
"	padding-right: 5px;\n"
"	color: rgba(255, 255, 255, 0.45); \n"
"    border: 1px solid rgba(0,0,0,0.4);\n"
"   background-color: rgba(0,0,0,0.2);\n"
"}\n"
"QPushButton:hover{\n"
"	background-color: rgba(0,0,0,0.4);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(0, 0, 0, 0.5);\n"
"}")
        self.integer.setFrameShape(QFrame.NoFrame)
        self.integer.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.integer)
        self.horizontalLayout_3.setSpacing(0)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.minus = QPushButton(self.integer)
        self.minus.setObjectName(u"minus")
        self.minus.setMinimumSize(QSize(40, 0))
        self.minus.setMaximumSize(QSize(40, 33))
        self.minus.setCursor(QCursor(Qt.PointingHandCursor))
        self.minus.setStyleSheet(u"border-top-left-radius: 4px;\n"
"border-bottom-left-radius: 4px;\n"
"border-top-right-radius: 0;\n"
"border-bottom-right-radius: 0;")

        self.horizontalLayout_3.addWidget(self.minus)

        self.spinBox = QSpinBox(self.integer)
        self.spinBox.setObjectName(u"spinBox")
        self.spinBox.setMinimumSize(QSize(43, 33))
        self.spinBox.setMaximumSize(QSize(43, 33))
        self.spinBox.setStyleSheet(u"QSpinBox{\n"
"	font: 600 10.5pt \"Video SemBd\";\n"
"	padding-left: 5px;\n"
"	padding-right: 5px;\n"
"	color: rgba(255, 255, 255, 0.45); \n"
"    border: 1px solid rgba(0,0,0,0.4);\n"
"	border-left: 0px;\n"
"	border-right:0px; \n"
"   background-color: rgba(0,0,0,0.2);\n"
"}\n"
"QSpinBox:hover{\n"
"	background-color: rgba(0,0,0,0.4);\n"
"}\n"
"QSpinBox::up-button, QSpinBox::down-button {\n"
"    width: 0;\n"
"    border: none;\n"
"    background: none;\n"
"}\n"
"")
        self.spinBox.setWrapping(False)
        self.spinBox.setAlignment(Qt.AlignCenter)
        self.spinBox.setReadOnly(False)
        self.spinBox.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.spinBox.setAccelerated(True)
        self.spinBox.setCorrectionMode(QAbstractSpinBox.CorrectToPreviousValue)
        self.spinBox.setProperty("showGroupSeparator", True)
        self.spinBox.setMaximum(100000)

        self.horizontalLayout_3.addWidget(self.spinBox)

        self.plus = QPushButton(self.integer)
        self.plus.setObjectName(u"plus")
        self.plus.setMinimumSize(QSize(40, 0))
        self.plus.setMaximumSize(QSize(40, 33))
        self.plus.setCursor(QCursor(Qt.PointingHandCursor))
        self.plus.setStyleSheet(u"border-top-left-radius: 0;\n"
"border-bottom-left-radius: 0;\n"
"border-top-right-radius: 4px;\n"
"border-bottom-right-radius: 4px;")

        self.horizontalLayout_3.addWidget(self.plus)


        self.horizontalLayout.addWidget(self.integer)


        self.horizontalLayout_2.addWidget(self.widgetcontainer)


        self.verticalLayout_2.addWidget(self.Config_1)


        self.retranslateUi(SettingsForm)
        self.plus.clicked.connect(self.spinBox.stepUp)
        self.minus.clicked["bool"].connect(self.spinBox.stepDown)

        QMetaObject.connectSlotsByName(SettingsForm)
    # setupUi

    def retranslateUi(self, SettingsForm):
        SettingsForm.setWindowTitle(QCoreApplication.translate("SettingsForm", u"Form", None))
        self.profile.setText(QCoreApplication.translate("SettingsForm", u"?", None))
        self.label_config_name.setText(QCoreApplication.translate("SettingsForm", u"NAME", None))
        self.restart.setText(QCoreApplication.translate("SettingsForm", u"NEED RESTART TO APLY !!", None))
        self.description_label.setText(QCoreApplication.translate("SettingsForm", u"Description", None))
        self.folder.setText(QCoreApplication.translate("SettingsForm", u"FOLDER", None))
        self.string.setText("")
        self.misc.setText(QCoreApplication.translate("SettingsForm", u"OPEN", None))
        self.btn_on.setText(QCoreApplication.translate("SettingsForm", u"ON", None))
        self.btn_off.setText(QCoreApplication.translate("SettingsForm", u"OFF", None))
        self.minus.setText(QCoreApplication.translate("SettingsForm", u"-", None))
        self.spinBox.setSuffix("")
        self.plus.setText(QCoreApplication.translate("SettingsForm", u"+", None))
    # retranslateUi

