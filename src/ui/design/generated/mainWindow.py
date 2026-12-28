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
## Form generated from reading UI file 'mainWindow.ui'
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
from PySide6.QtWidgets import (QAbstractScrollArea, QApplication, QComboBox, QFrame,
    QGridLayout, QHBoxLayout, QLabel, QLayout,
    QLineEdit, QMainWindow, QPushButton, QScrollArea,
    QSizePolicy, QSpacerItem, QSplitter, QStackedWidget,
    QTextBrowser, QTextEdit, QVBoxLayout, QWidget)
from ..generated import src_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.setWindowModality(Qt.ApplicationModal)
        MainWindow.resize(1082, 550)
        MainWindow.setMinimumSize(QSize(750, 550))
        MainWindow.setAutoFillBackground(False)
        MainWindow.setStyleSheet(u"")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(4, 0, 4, 0)
        self.topbarseparator = QFrame(self.centralwidget)
        self.topbarseparator.setObjectName(u"topbarseparator")
        self.topbarseparator.setMinimumSize(QSize(0, 30))
        self.topbarseparator.setMaximumSize(QSize(16777215, 34))
        self.topbarseparator.setFrameShape(QFrame.NoFrame)
        self.topbarseparator.setFrameShadow(QFrame.Plain)

        self.verticalLayout.addWidget(self.topbarseparator)

        self.centralFrame = QFrame(self.centralwidget)
        self.centralFrame.setObjectName(u"centralFrame")
        self.centralFrame.setFrameShape(QFrame.NoFrame)
        self.centralFrame.setFrameShadow(QFrame.Plain)
        self.centralFrame.setLineWidth(0)
        self.verticalLayout_2 = QVBoxLayout(self.centralFrame)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(4, 0, 4, 0)
        self.stackedWidget_central = QStackedWidget(self.centralFrame)
        self.stackedWidget_central.setObjectName(u"stackedWidget_central")
        self.stackedWidget_central.setLineWidth(0)
        self.page_preferences = QWidget()
        self.page_preferences.setObjectName(u"page_preferences")
        self.horizontalLayout_8 = QHBoxLayout(self.page_preferences)
        self.horizontalLayout_8.setSpacing(4)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.frame_preferencesSideBar = QFrame(self.page_preferences)
        self.frame_preferencesSideBar.setObjectName(u"frame_preferencesSideBar")
        self.frame_preferencesSideBar.setMinimumSize(QSize(258, 0))
        self.frame_preferencesSideBar.setMaximumSize(QSize(258, 16777215))
        self.frame_preferencesSideBar.setStyleSheet(u"")
        self.frame_preferencesSideBar.setFrameShape(QFrame.NoFrame)
        self.frame_preferencesSideBar.setFrameShadow(QFrame.Raised)
        self.verticalLayout_16 = QVBoxLayout(self.frame_preferencesSideBar)
        self.verticalLayout_16.setSpacing(4)
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.verticalLayout_16.setContentsMargins(1, 1, 1, 4)
        self.btn_goBackHome = QPushButton(self.frame_preferencesSideBar)
        self.btn_goBackHome.setObjectName(u"btn_goBackHome")
        self.btn_goBackHome.setMinimumSize(QSize(0, 32))
        self.btn_goBackHome.setMaximumSize(QSize(258, 32))
        self.btn_goBackHome.setCursor(QCursor(Qt.PointingHandCursor))

        self.verticalLayout_16.addWidget(self.btn_goBackHome)

        self.verticalSpacer_4 = QSpacerItem(20, 438, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_16.addItem(self.verticalSpacer_4)

        self.frame_settings_bottom_buttons = QFrame(self.frame_preferencesSideBar)
        self.frame_settings_bottom_buttons.setObjectName(u"frame_settings_bottom_buttons")
        self.frame_settings_bottom_buttons.setFrameShape(QFrame.StyledPanel)
        self.frame_settings_bottom_buttons.setFrameShadow(QFrame.Raised)
        self.verticalLayout_27 = QVBoxLayout(self.frame_settings_bottom_buttons)
        self.verticalLayout_27.setSpacing(4)
        self.verticalLayout_27.setObjectName(u"verticalLayout_27")
        self.verticalLayout_27.setContentsMargins(0, 0, 0, 0)
        self.frameSharedRoomPanel = QFrame(self.frame_settings_bottom_buttons)
        self.frameSharedRoomPanel.setObjectName(u"frameSharedRoomPanel")
        self.frameSharedRoomPanel.setMinimumSize(QSize(0, 0))
        self.frameSharedRoomPanel.setMaximumSize(QSize(16777215, 79))
        self.frameSharedRoomPanel.setFrameShape(QFrame.NoFrame)
        self.frameSharedRoomPanel.setFrameShadow(QFrame.Raised)
        self.verticalLayout_26 = QVBoxLayout(self.frameSharedRoomPanel)
        self.verticalLayout_26.setSpacing(5)
        self.verticalLayout_26.setObjectName(u"verticalLayout_26")
        self.verticalLayout_26.setContentsMargins(1, 1, 1, 1)
        self.line_10 = QFrame(self.frameSharedRoomPanel)
        self.line_10.setObjectName(u"line_10")
        self.line_10.setMinimumSize(QSize(0, 1))
        self.line_10.setMaximumSize(QSize(16777215, 1))
        self.line_10.setFrameShape(QFrame.HLine)
        self.line_10.setFrameShadow(QFrame.Sunken)

        self.verticalLayout_26.addWidget(self.line_10)

        self.joinRoomFrame = QFrame(self.frameSharedRoomPanel)
        self.joinRoomFrame.setObjectName(u"joinRoomFrame")
        self.joinRoomFrame.setFrameShape(QFrame.StyledPanel)
        self.joinRoomFrame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_12 = QHBoxLayout(self.joinRoomFrame)
        self.horizontalLayout_12.setSpacing(4)
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.horizontalLayout_12.setContentsMargins(1, 1, 1, 1)
        self.lineEdit_roomCode = QLineEdit(self.joinRoomFrame)
        self.lineEdit_roomCode.setObjectName(u"lineEdit_roomCode")
        self.lineEdit_roomCode.setMinimumSize(QSize(0, 32))
        self.lineEdit_roomCode.setMaximumSize(QSize(16777215, 32))

        self.horizontalLayout_12.addWidget(self.lineEdit_roomCode)


        self.verticalLayout_26.addWidget(self.joinRoomFrame)

        self.frame_room_btn = QFrame(self.frameSharedRoomPanel)
        self.frame_room_btn.setObjectName(u"frame_room_btn")
        self.frame_room_btn.setFrameShape(QFrame.NoFrame)
        self.frame_room_btn.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_13 = QHBoxLayout(self.frame_room_btn)
        self.horizontalLayout_13.setSpacing(4)
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.horizontalLayout_13.setContentsMargins(0, 0, 0, 0)
        self.btn_openRoom = QPushButton(self.frame_room_btn)
        self.btn_openRoom.setObjectName(u"btn_openRoom")
        self.btn_openRoom.setMinimumSize(QSize(0, 32))
        self.btn_openRoom.setMaximumSize(QSize(16777215, 32))
        self.btn_openRoom.setCursor(QCursor(Qt.PointingHandCursor))

        self.horizontalLayout_13.addWidget(self.btn_openRoom)

        self.btn_joinRoom = QPushButton(self.frame_room_btn)
        self.btn_joinRoom.setObjectName(u"btn_joinRoom")
        self.btn_joinRoom.setMinimumSize(QSize(0, 32))
        self.btn_joinRoom.setMaximumSize(QSize(16777215, 32))
        self.btn_joinRoom.setCursor(QCursor(Qt.PointingHandCursor))

        self.horizontalLayout_13.addWidget(self.btn_joinRoom)


        self.verticalLayout_26.addWidget(self.frame_room_btn)


        self.verticalLayout_27.addWidget(self.frameSharedRoomPanel)

        self.line_6 = QFrame(self.frame_settings_bottom_buttons)
        self.line_6.setObjectName(u"line_6")
        self.line_6.setMinimumSize(QSize(0, 1))
        self.line_6.setMaximumSize(QSize(16777215, 1))
        self.line_6.setFrameShape(QFrame.HLine)
        self.line_6.setFrameShadow(QFrame.Sunken)

        self.verticalLayout_27.addWidget(self.line_6)

        self.framebottombutton = QFrame(self.frame_settings_bottom_buttons)
        self.framebottombutton.setObjectName(u"framebottombutton")
        self.framebottombutton.setFrameShape(QFrame.NoFrame)
        self.framebottombutton.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_7 = QHBoxLayout(self.framebottombutton)
        self.horizontalLayout_7.setSpacing(4)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.btn_sharedRoom = QPushButton(self.framebottombutton)
        self.btn_sharedRoom.setObjectName(u"btn_sharedRoom")
        self.btn_sharedRoom.setEnabled(True)
        self.btn_sharedRoom.setMinimumSize(QSize(0, 32))
        self.btn_sharedRoom.setMaximumSize(QSize(16777215, 32))
        self.btn_sharedRoom.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_sharedRoom.setCheckable(True)
        self.btn_sharedRoom.setChecked(False)

        self.horizontalLayout_7.addWidget(self.btn_sharedRoom)

        self.btn_reloadWIndow = QPushButton(self.framebottombutton)
        self.btn_reloadWIndow.setObjectName(u"btn_reloadWIndow")
        self.btn_reloadWIndow.setMinimumSize(QSize(0, 32))
        self.btn_reloadWIndow.setMaximumSize(QSize(16777215, 32))
        self.btn_reloadWIndow.setCursor(QCursor(Qt.PointingHandCursor))

        self.horizontalLayout_7.addWidget(self.btn_reloadWIndow)


        self.verticalLayout_27.addWidget(self.framebottombutton)


        self.verticalLayout_16.addWidget(self.frame_settings_bottom_buttons)


        self.horizontalLayout_8.addWidget(self.frame_preferencesSideBar)

        self.line_8 = QFrame(self.page_preferences)
        self.line_8.setObjectName(u"line_8")
        self.line_8.setMinimumSize(QSize(1, 0))
        self.line_8.setMaximumSize(QSize(1, 16777215))
        self.line_8.setFrameShape(QFrame.VLine)
        self.line_8.setFrameShadow(QFrame.Sunken)

        self.horizontalLayout_8.addWidget(self.line_8)

        self.frame_preferencesContainer = QFrame(self.page_preferences)
        self.frame_preferencesContainer.setObjectName(u"frame_preferencesContainer")
        self.frame_preferencesContainer.setFrameShape(QFrame.NoFrame)
        self.frame_preferencesContainer.setFrameShadow(QFrame.Raised)
        self.verticalLayout_17 = QVBoxLayout(self.frame_preferencesContainer)
        self.verticalLayout_17.setSpacing(4)
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")
        self.verticalLayout_17.setContentsMargins(4, 3, 85, 4)
        self.label_longVersion = QLabel(self.frame_preferencesContainer)
        self.label_longVersion.setObjectName(u"label_longVersion")
        self.label_longVersion.setMinimumSize(QSize(0, 32))
        self.label_longVersion.setMaximumSize(QSize(16777215, 32))
        self.label_longVersion.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignVCenter)

        self.verticalLayout_17.addWidget(self.label_longVersion)

        self.line_7 = QFrame(self.frame_preferencesContainer)
        self.line_7.setObjectName(u"line_7")
        self.line_7.setMinimumSize(QSize(0, 1))
        self.line_7.setMaximumSize(QSize(116888, 1))
        self.line_7.setFrameShape(QFrame.HLine)
        self.line_7.setFrameShadow(QFrame.Sunken)

        self.verticalLayout_17.addWidget(self.line_7)

        self.scrollArea_SettingContainer = QScrollArea(self.frame_preferencesContainer)
        self.scrollArea_SettingContainer.setObjectName(u"scrollArea_SettingContainer")
        self.scrollArea_SettingContainer.setFrameShape(QFrame.NoFrame)
        self.scrollArea_SettingContainer.setLineWidth(0)
        self.scrollArea_SettingContainer.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scrollArea_SettingContainer.setSizeAdjustPolicy(QAbstractScrollArea.AdjustIgnored)
        self.scrollArea_SettingContainer.setWidgetResizable(True)
        self.scrollArea_SettingContainer.setAlignment(Qt.AlignHCenter|Qt.AlignTop)
        self.scrollAreaWidgetContents_settings = QWidget()
        self.scrollAreaWidgetContents_settings.setObjectName(u"scrollAreaWidgetContents_settings")
        self.scrollAreaWidgetContents_settings.setGeometry(QRect(0, 0, 710, 450))
        self.verticalLayout_21 = QVBoxLayout(self.scrollAreaWidgetContents_settings)
        self.verticalLayout_21.setSpacing(0)
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")
        self.verticalLayout_21.setContentsMargins(0, 0, 0, 0)
        self.frame_preferencesLAyoutContainer = QFrame(self.scrollAreaWidgetContents_settings)
        self.frame_preferencesLAyoutContainer.setObjectName(u"frame_preferencesLAyoutContainer")
        self.frame_preferencesLAyoutContainer.setFrameShape(QFrame.NoFrame)
        self.frame_preferencesLAyoutContainer.setFrameShadow(QFrame.Raised)
        self.verticalLayout_22 = QVBoxLayout(self.frame_preferencesLAyoutContainer)
        self.verticalLayout_22.setSpacing(0)
        self.verticalLayout_22.setObjectName(u"verticalLayout_22")
        self.verticalLayout_22.setContentsMargins(0, 0, 0, 0)
        self.layout_preferences = QVBoxLayout()
        self.layout_preferences.setSpacing(7)
        self.layout_preferences.setObjectName(u"layout_preferences")
        self.layout_preferences.setSizeConstraint(QLayout.SetDefaultConstraint)
        self.verticalSpacer_5 = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.layout_preferences.addItem(self.verticalSpacer_5)


        self.verticalLayout_22.addLayout(self.layout_preferences)


        self.verticalLayout_21.addWidget(self.frame_preferencesLAyoutContainer)

        self.scrollArea_SettingContainer.setWidget(self.scrollAreaWidgetContents_settings)

        self.verticalLayout_17.addWidget(self.scrollArea_SettingContainer)


        self.horizontalLayout_8.addWidget(self.frame_preferencesContainer)

        self.stackedWidget_central.addWidget(self.page_preferences)
        self.page_centralDashboard = QWidget()
        self.page_centralDashboard.setObjectName(u"page_centralDashboard")
        self.horizontalLayout_2 = QHBoxLayout(self.page_centralDashboard)
        self.horizontalLayout_2.setSpacing(4)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(1, 1, 1, 1)
        self.StackedWidget_mainSidebar = QStackedWidget(self.page_centralDashboard)
        self.StackedWidget_mainSidebar.setObjectName(u"StackedWidget_mainSidebar")
        self.StackedWidget_mainSidebar.setMinimumSize(QSize(258, 0))
        self.StackedWidget_mainSidebar.setMaximumSize(QSize(258, 16777215))
        self.SidebarTlmPage = QWidget()
        self.SidebarTlmPage.setObjectName(u"SidebarTlmPage")
        self.SidebarTlmPage.setMinimumSize(QSize(258, 0))
        self.SidebarTlmPage.setMaximumSize(QSize(258, 16777215))
        self.verticalLayout_14 = QVBoxLayout(self.SidebarTlmPage)
        self.verticalLayout_14.setSpacing(0)
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.verticalLayout_14.setContentsMargins(0, 0, 0, 0)
        self.frame_LeftSideBar = QFrame(self.SidebarTlmPage)
        self.frame_LeftSideBar.setObjectName(u"frame_LeftSideBar")
        self.frame_LeftSideBar.setMinimumSize(QSize(260, 0))
        self.frame_LeftSideBar.setMaximumSize(QSize(260, 16777215))
        self.frame_LeftSideBar.setFrameShape(QFrame.NoFrame)
        self.frame_LeftSideBar.setFrameShadow(QFrame.Raised)
        self.frame_LeftSideBar.setLineWidth(1)
        self.verticalLayout_3 = QVBoxLayout(self.frame_LeftSideBar)
        self.verticalLayout_3.setSpacing(4)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 4, 0)
        self.frame_topSideBarButtons = QFrame(self.frame_LeftSideBar)
        self.frame_topSideBarButtons.setObjectName(u"frame_topSideBarButtons")
        self.frame_topSideBarButtons.setFrameShape(QFrame.NoFrame)
        self.frame_topSideBarButtons.setFrameShadow(QFrame.Raised)
        self.verticalLayout_12 = QVBoxLayout(self.frame_topSideBarButtons)
        self.verticalLayout_12.setSpacing(4)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.verticalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.btn_missionDisplay = QPushButton(self.frame_topSideBarButtons)
        self.btn_missionDisplay.setObjectName(u"btn_missionDisplay")
        self.btn_missionDisplay.setMinimumSize(QSize(0, 32))
        self.btn_missionDisplay.setMaximumSize(QSize(16777215, 32))
        self.btn_missionDisplay.setCursor(QCursor(Qt.PointingHandCursor))

        self.verticalLayout_12.addWidget(self.btn_missionDisplay)

        self.frame_recordingButtons = QFrame(self.frame_topSideBarButtons)
        self.frame_recordingButtons.setObjectName(u"frame_recordingButtons")
        self.frame_recordingButtons.setFrameShape(QFrame.NoFrame)
        self.frame_recordingButtons.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_5 = QHBoxLayout(self.frame_recordingButtons)
        self.horizontalLayout_5.setSpacing(4)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(1, 0, 1, 0)
        self.btn_toggleRecordings = QPushButton(self.frame_recordingButtons)
        self.btn_toggleRecordings.setObjectName(u"btn_toggleRecordings")
        self.btn_toggleRecordings.setMinimumSize(QSize(11, 32))
        self.btn_toggleRecordings.setMaximumSize(QSize(16777215, 32))
        self.btn_toggleRecordings.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_toggleRecordings.setCheckable(True)
        self.btn_toggleRecordings.setChecked(False)

        self.horizontalLayout_5.addWidget(self.btn_toggleRecordings)

        self.btn_toggleCloudBackup = QPushButton(self.frame_recordingButtons)
        self.btn_toggleCloudBackup.setObjectName(u"btn_toggleCloudBackup")
        self.btn_toggleCloudBackup.setEnabled(False)
        self.btn_toggleCloudBackup.setMinimumSize(QSize(0, 32))
        self.btn_toggleCloudBackup.setMaximumSize(QSize(16777215, 32))
        self.btn_toggleCloudBackup.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_toggleCloudBackup.setCheckable(True)

        self.horizontalLayout_5.addWidget(self.btn_toggleCloudBackup)


        self.verticalLayout_12.addWidget(self.frame_recordingButtons)


        self.verticalLayout_3.addWidget(self.frame_topSideBarButtons)

        self.line_5 = QFrame(self.frame_LeftSideBar)
        self.line_5.setObjectName(u"line_5")
        self.line_5.setMinimumSize(QSize(0, 1))
        self.line_5.setMaximumSize(QSize(16777215, 1))
        self.line_5.setFrameShadow(QFrame.Plain)
        self.line_5.setFrameShape(QFrame.HLine)

        self.verticalLayout_3.addWidget(self.line_5)

        self.frame_StateAndCountdownContainer = QFrame(self.frame_LeftSideBar)
        self.frame_StateAndCountdownContainer.setObjectName(u"frame_StateAndCountdownContainer")
        self.frame_StateAndCountdownContainer.setFrameShape(QFrame.NoFrame)
        self.frame_StateAndCountdownContainer.setFrameShadow(QFrame.Raised)
        self.verticalLayout_11 = QVBoxLayout(self.frame_StateAndCountdownContainer)
        self.verticalLayout_11.setSpacing(4)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.verticalLayout_11.setContentsMargins(0, 0, 0, 0)
        self.label_state = QLabel(self.frame_StateAndCountdownContainer)
        self.label_state.setObjectName(u"label_state")
        self.label_state.setMinimumSize(QSize(256, 39))
        self.label_state.setMaximumSize(QSize(256, 39))
        self.label_state.setAlignment(Qt.AlignCenter)

        self.verticalLayout_11.addWidget(self.label_state)

        self.label_countdown = QLabel(self.frame_StateAndCountdownContainer)
        self.label_countdown.setObjectName(u"label_countdown")
        self.label_countdown.setMinimumSize(QSize(256, 27))
        self.label_countdown.setMaximumSize(QSize(256, 27))
        self.label_countdown.setAlignment(Qt.AlignCenter)

        self.verticalLayout_11.addWidget(self.label_countdown)


        self.verticalLayout_3.addWidget(self.frame_StateAndCountdownContainer)

        self.line_4 = QFrame(self.frame_LeftSideBar)
        self.line_4.setObjectName(u"line_4")
        self.line_4.setMinimumSize(QSize(0, 1))
        self.line_4.setMaximumSize(QSize(16777215, 1))
        self.line_4.setFrameShadow(QFrame.Plain)
        self.line_4.setFrameShape(QFrame.HLine)

        self.verticalLayout_3.addWidget(self.line_4)

        self.frame_mainTlmLabels = QFrame(self.frame_LeftSideBar)
        self.frame_mainTlmLabels.setObjectName(u"frame_mainTlmLabels")
        self.frame_mainTlmLabels.setFrameShape(QFrame.NoFrame)
        self.frame_mainTlmLabels.setFrameShadow(QFrame.Raised)
        self.verticalLayout_8 = QVBoxLayout(self.frame_mainTlmLabels)
        self.verticalLayout_8.setSpacing(4)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.frame_BigTlmLabels = QFrame(self.frame_mainTlmLabels)
        self.frame_BigTlmLabels.setObjectName(u"frame_BigTlmLabels")
        self.frame_BigTlmLabels.setMinimumSize(QSize(240, 0))
        self.frame_BigTlmLabels.setMaximumSize(QSize(256, 16777215))
        self.frame_BigTlmLabels.setFrameShape(QFrame.NoFrame)
        self.frame_BigTlmLabels.setFrameShadow(QFrame.Raised)
        self.verticalLayout_10 = QVBoxLayout(self.frame_BigTlmLabels)
        self.verticalLayout_10.setSpacing(0)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.verticalLayout_10.setContentsMargins(4, 4, 4, 4)
        self.layout_BigTlmLabels = QGridLayout()
        self.layout_BigTlmLabels.setObjectName(u"layout_BigTlmLabels")
        self.layout_BigTlmLabels.setHorizontalSpacing(4)
        self.layout_BigTlmLabels.setVerticalSpacing(1)

        self.verticalLayout_10.addLayout(self.layout_BigTlmLabels)


        self.verticalLayout_8.addWidget(self.frame_BigTlmLabels)

        self.frame_PrimaryTlmLabels = QFrame(self.frame_mainTlmLabels)
        self.frame_PrimaryTlmLabels.setObjectName(u"frame_PrimaryTlmLabels")
        self.frame_PrimaryTlmLabels.setMinimumSize(QSize(240, 0))
        self.frame_PrimaryTlmLabels.setMaximumSize(QSize(256, 16777215))
        self.frame_PrimaryTlmLabels.setFrameShape(QFrame.NoFrame)
        self.frame_PrimaryTlmLabels.setFrameShadow(QFrame.Raised)
        self.verticalLayout_9 = QVBoxLayout(self.frame_PrimaryTlmLabels)
        self.verticalLayout_9.setSpacing(0)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalLayout_9.setContentsMargins(4, 4, 4, 4)
        self.layout_PrimaryTlmLabel = QGridLayout()
        self.layout_PrimaryTlmLabel.setObjectName(u"layout_PrimaryTlmLabel")
        self.layout_PrimaryTlmLabel.setHorizontalSpacing(4)
        self.layout_PrimaryTlmLabel.setVerticalSpacing(1)

        self.verticalLayout_9.addLayout(self.layout_PrimaryTlmLabel)


        self.verticalLayout_8.addWidget(self.frame_PrimaryTlmLabels)


        self.verticalLayout_3.addWidget(self.frame_mainTlmLabels)

        self.line_3 = QFrame(self.frame_LeftSideBar)
        self.line_3.setObjectName(u"line_3")
        self.line_3.setMinimumSize(QSize(0, 1))
        self.line_3.setMaximumSize(QSize(16777215, 1))
        self.line_3.setFrameShadow(QFrame.Plain)
        self.line_3.setFrameShape(QFrame.HLine)

        self.verticalLayout_3.addWidget(self.line_3)

        self.scrollArea_SideBar = QScrollArea(self.frame_LeftSideBar)
        self.scrollArea_SideBar.setObjectName(u"scrollArea_SideBar")
        self.scrollArea_SideBar.setFrameShape(QFrame.NoFrame)
        self.scrollArea_SideBar.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scrollArea_SideBar.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 256, 189))
        self.verticalLayout_7 = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_7.setSpacing(4)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.frame_secondaryAndButtonContainer = QFrame(self.scrollAreaWidgetContents)
        self.frame_secondaryAndButtonContainer.setObjectName(u"frame_secondaryAndButtonContainer")
        self.frame_secondaryAndButtonContainer.setFrameShape(QFrame.NoFrame)
        self.frame_secondaryAndButtonContainer.setFrameShadow(QFrame.Raised)
        self.verticalLayout_18 = QVBoxLayout(self.frame_secondaryAndButtonContainer)
        self.verticalLayout_18.setSpacing(4)
        self.verticalLayout_18.setObjectName(u"verticalLayout_18")
        self.verticalLayout_18.setContentsMargins(0, 0, 0, 0)
        self.frame_SecondaryTlmLabel = QFrame(self.frame_secondaryAndButtonContainer)
        self.frame_SecondaryTlmLabel.setObjectName(u"frame_SecondaryTlmLabel")
        self.frame_SecondaryTlmLabel.setMinimumSize(QSize(240, 0))
        self.frame_SecondaryTlmLabel.setMaximumSize(QSize(256, 16777215))
        self.frame_SecondaryTlmLabel.setFrameShape(QFrame.NoFrame)
        self.frame_SecondaryTlmLabel.setFrameShadow(QFrame.Raised)
        self.verticalLayout_5 = QVBoxLayout(self.frame_SecondaryTlmLabel)
        self.verticalLayout_5.setSpacing(0)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(4, 4, 4, 4)
        self.layout_SecondaryTlmLabelContainer = QGridLayout()
        self.layout_SecondaryTlmLabelContainer.setObjectName(u"layout_SecondaryTlmLabelContainer")
        self.layout_SecondaryTlmLabelContainer.setHorizontalSpacing(4)
        self.layout_SecondaryTlmLabelContainer.setVerticalSpacing(1)

        self.verticalLayout_5.addLayout(self.layout_SecondaryTlmLabelContainer)


        self.verticalLayout_18.addWidget(self.frame_SecondaryTlmLabel)

        self.frame_CommandButton = QFrame(self.frame_secondaryAndButtonContainer)
        self.frame_CommandButton.setObjectName(u"frame_CommandButton")
        self.frame_CommandButton.setMinimumSize(QSize(240, 0))
        self.frame_CommandButton.setMaximumSize(QSize(256, 16777215))
        self.frame_CommandButton.setFrameShape(QFrame.NoFrame)
        self.frame_CommandButton.setFrameShadow(QFrame.Raised)
        self.verticalLayout_6 = QVBoxLayout(self.frame_CommandButton)
        self.verticalLayout_6.setSpacing(0)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(4, 4, 4, 4)
        self.layout_buttonContainer = QGridLayout()
        self.layout_buttonContainer.setSpacing(4)
        self.layout_buttonContainer.setObjectName(u"layout_buttonContainer")

        self.verticalLayout_6.addLayout(self.layout_buttonContainer)


        self.verticalLayout_18.addWidget(self.frame_CommandButton)


        self.verticalLayout_7.addWidget(self.frame_secondaryAndButtonContainer)

        self.verticalSpacer_2 = QSpacerItem(20, 152, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_7.addItem(self.verticalSpacer_2)

        self.scrollArea_SideBar.setWidget(self.scrollAreaWidgetContents)

        self.verticalLayout_3.addWidget(self.scrollArea_SideBar)

        self.frame_connectionDropDown = QFrame(self.frame_LeftSideBar)
        self.frame_connectionDropDown.setObjectName(u"frame_connectionDropDown")
        self.frame_connectionDropDown.setMaximumSize(QSize(16777215, 67))
        self.frame_connectionDropDown.setFrameShape(QFrame.NoFrame)
        self.frame_connectionDropDown.setFrameShadow(QFrame.Raised)
        self.frame_connectionDropDown.setLineWidth(0)
        self.verticalLayout_4 = QVBoxLayout(self.frame_connectionDropDown)
        self.verticalLayout_4.setSpacing(4)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.line_2 = QFrame(self.frame_connectionDropDown)
        self.line_2.setObjectName(u"line_2")
        self.line_2.setMinimumSize(QSize(0, 1))
        self.line_2.setMaximumSize(QSize(16777215, 1))
        self.line_2.setFrameShadow(QFrame.Plain)
        self.line_2.setFrameShape(QFrame.HLine)

        self.verticalLayout_4.addWidget(self.line_2)

        self.frame_connectionOptions = QFrame(self.frame_connectionDropDown)
        self.frame_connectionOptions.setObjectName(u"frame_connectionOptions")
        self.frame_connectionOptions.setFrameShape(QFrame.NoFrame)
        self.frame_connectionOptions.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_4 = QHBoxLayout(self.frame_connectionOptions)
        self.horizontalLayout_4.setSpacing(4)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.cb_bauds = QComboBox(self.frame_connectionOptions)
        self.cb_bauds.setObjectName(u"cb_bauds")
        self.cb_bauds.setMinimumSize(QSize(72, 27))
        self.cb_bauds.setMaximumSize(QSize(1000, 27))
        self.cb_bauds.setCursor(QCursor(Qt.PointingHandCursor))

        self.horizontalLayout_4.addWidget(self.cb_bauds)

        self.cb_ports = QComboBox(self.frame_connectionOptions)
        self.cb_ports.setObjectName(u"cb_ports")
        self.cb_ports.setMinimumSize(QSize(72, 27))
        self.cb_ports.setMaximumSize(QSize(1000, 27))
        self.cb_ports.setCursor(QCursor(Qt.PointingHandCursor))

        self.horizontalLayout_4.addWidget(self.cb_ports)

        self.btn_toggleAutoReconnection = QPushButton(self.frame_connectionOptions)
        self.btn_toggleAutoReconnection.setObjectName(u"btn_toggleAutoReconnection")
        self.btn_toggleAutoReconnection.setMinimumSize(QSize(47, 27))
        self.btn_toggleAutoReconnection.setMaximumSize(QSize(47, 27))
        self.btn_toggleAutoReconnection.setCursor(QCursor(Qt.PointingHandCursor))
        icon = QIcon()
        icon.addFile(u":/icons/icons/plug_volt.png", QSize(), QIcon.Normal, QIcon.Off)
        self.btn_toggleAutoReconnection.setIcon(icon)
        self.btn_toggleAutoReconnection.setIconSize(QSize(14, 14))
        self.btn_toggleAutoReconnection.setCheckable(True)
        self.btn_toggleAutoReconnection.setChecked(False)

        self.horizontalLayout_4.addWidget(self.btn_toggleAutoReconnection)


        self.verticalLayout_4.addWidget(self.frame_connectionOptions)

        self.btn_connectBtn = QPushButton(self.frame_connectionDropDown)
        self.btn_connectBtn.setObjectName(u"btn_connectBtn")
        self.btn_connectBtn.setMinimumSize(QSize(0, 32))
        self.btn_connectBtn.setMaximumSize(QSize(16777215, 32))
        self.btn_connectBtn.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_connectBtn.setCheckable(True)

        self.verticalLayout_4.addWidget(self.btn_connectBtn)

        self.verticalSpacer_6 = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_4.addItem(self.verticalSpacer_6)


        self.verticalLayout_3.addWidget(self.frame_connectionDropDown)

        self.line = QFrame(self.frame_LeftSideBar)
        self.line.setObjectName(u"line")
        self.line.setMinimumSize(QSize(0, 1))
        self.line.setMaximumSize(QSize(16777215, 1))
        self.line.setFrameShadow(QFrame.Plain)
        self.line.setLineWidth(0)
        self.line.setFrameShape(QFrame.HLine)

        self.verticalLayout_3.addWidget(self.line)

        self.frame_mainControls = QFrame(self.frame_LeftSideBar)
        self.frame_mainControls.setObjectName(u"frame_mainControls")
        self.frame_mainControls.setMinimumSize(QSize(0, 38))
        self.frame_mainControls.setMaximumSize(QSize(16777215, 38))
        self.frame_mainControls.setFrameShape(QFrame.NoFrame)
        self.frame_mainControls.setFrameShadow(QFrame.Raised)
        self.frame_mainControls.setLineWidth(0)
        self.horizontalLayout_3 = QHBoxLayout(self.frame_mainControls)
        self.horizontalLayout_3.setSpacing(4)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.btn_smallModeTogle = QPushButton(self.frame_mainControls)
        self.btn_smallModeTogle.setObjectName(u"btn_smallModeTogle")
        self.btn_smallModeTogle.setMinimumSize(QSize(58, 38))
        self.btn_smallModeTogle.setMaximumSize(QSize(16777215, 38))
        self.btn_smallModeTogle.setCursor(QCursor(Qt.PointingHandCursor))
        icon1 = QIcon()
        icon1.addFile(u":/icons/icons/arrow_left.png", QSize(), QIcon.Normal, QIcon.Off)
        self.btn_smallModeTogle.setIcon(icon1)
        self.btn_smallModeTogle.setCheckable(True)

        self.horizontalLayout_3.addWidget(self.btn_smallModeTogle)

        self.btn_settingsToggle = QPushButton(self.frame_mainControls)
        self.btn_settingsToggle.setObjectName(u"btn_settingsToggle")
        self.btn_settingsToggle.setMinimumSize(QSize(58, 38))
        self.btn_settingsToggle.setMaximumSize(QSize(16777215, 38))
        self.btn_settingsToggle.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_settingsToggle.setStyleSheet(u"")
        icon2 = QIcon()
        icon2.addFile(u":/icons/icons/preferences.png", QSize(), QIcon.Normal, QIcon.Off)
        self.btn_settingsToggle.setIcon(icon2)
        self.btn_settingsToggle.setCheckable(False)

        self.horizontalLayout_3.addWidget(self.btn_settingsToggle)

        self.btn_connectionDropdown = QPushButton(self.frame_mainControls)
        self.btn_connectionDropdown.setObjectName(u"btn_connectionDropdown")
        self.btn_connectionDropdown.setMinimumSize(QSize(58, 38))
        self.btn_connectionDropdown.setMaximumSize(QSize(16777215, 38))
        self.btn_connectionDropdown.setCursor(QCursor(Qt.PointingHandCursor))
        icon3 = QIcon()
        icon3.addFile(u":/icons/icons/plug.png", QSize(), QIcon.Normal, QIcon.Off)
        self.btn_connectionDropdown.setIcon(icon3)
        self.btn_connectionDropdown.setCheckable(True)
        self.btn_connectionDropdown.setChecked(True)

        self.horizontalLayout_3.addWidget(self.btn_connectionDropdown)


        self.verticalLayout_3.addWidget(self.frame_mainControls)


        self.verticalLayout_14.addWidget(self.frame_LeftSideBar)

        self.StackedWidget_mainSidebar.addWidget(self.SidebarTlmPage)
        self.SideBarMissionsPage = QWidget()
        self.SideBarMissionsPage.setObjectName(u"SideBarMissionsPage")
        self.verticalLayout_24 = QVBoxLayout(self.SideBarMissionsPage)
        self.verticalLayout_24.setSpacing(4)
        self.verticalLayout_24.setObjectName(u"verticalLayout_24")
        self.verticalLayout_24.setContentsMargins(0, 0, 0, 0)
        self.frame_missionPage_topButtons = QFrame(self.SideBarMissionsPage)
        self.frame_missionPage_topButtons.setObjectName(u"frame_missionPage_topButtons")
        self.frame_missionPage_topButtons.setFrameShape(QFrame.NoFrame)
        self.frame_missionPage_topButtons.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_10 = QHBoxLayout(self.frame_missionPage_topButtons)
        self.horizontalLayout_10.setSpacing(4)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.horizontalLayout_10.setContentsMargins(0, 0, 0, 0)
        self.btn_GoBack = QPushButton(self.frame_missionPage_topButtons)
        self.btn_GoBack.setObjectName(u"btn_GoBack")
        self.btn_GoBack.setEnabled(True)
        self.btn_GoBack.setMinimumSize(QSize(0, 32))
        self.btn_GoBack.setMaximumSize(QSize(16777215, 32))
        self.btn_GoBack.setCursor(QCursor(Qt.PointingHandCursor))

        self.horizontalLayout_10.addWidget(self.btn_GoBack)

        self.btn_createMission = QPushButton(self.frame_missionPage_topButtons)
        self.btn_createMission.setObjectName(u"btn_createMission")
        self.btn_createMission.setEnabled(True)
        self.btn_createMission.setMinimumSize(QSize(34, 32))
        self.btn_createMission.setMaximumSize(QSize(34, 32))
        self.btn_createMission.setCursor(QCursor(Qt.PointingHandCursor))

        self.horizontalLayout_10.addWidget(self.btn_createMission)


        self.verticalLayout_24.addWidget(self.frame_missionPage_topButtons)

        self.line_9 = QFrame(self.SideBarMissionsPage)
        self.line_9.setObjectName(u"line_9")
        self.line_9.setMinimumSize(QSize(0, 1))
        self.line_9.setMaximumSize(QSize(16777215, 1))
        self.line_9.setFrameShape(QFrame.HLine)
        self.line_9.setFrameShadow(QFrame.Sunken)

        self.verticalLayout_24.addWidget(self.line_9)

        self.scrollArea_missions = QScrollArea(self.SideBarMissionsPage)
        self.scrollArea_missions.setObjectName(u"scrollArea_missions")
        self.scrollArea_missions.setFrameShape(QFrame.NoFrame)
        self.scrollArea_missions.setWidgetResizable(True)
        self.scrollAreaWidgetContents_Missions = QWidget()
        self.scrollAreaWidgetContents_Missions.setObjectName(u"scrollAreaWidgetContents_Missions")
        self.scrollAreaWidgetContents_Missions.setGeometry(QRect(0, 0, 100, 30))
        self.verticalLayout_25 = QVBoxLayout(self.scrollAreaWidgetContents_Missions)
        self.verticalLayout_25.setSpacing(4)
        self.verticalLayout_25.setObjectName(u"verticalLayout_25")
        self.verticalLayout_25.setContentsMargins(0, 0, 0, 0)
        self.layout_missionContainer = QGridLayout()
        self.layout_missionContainer.setObjectName(u"layout_missionContainer")

        self.verticalLayout_25.addLayout(self.layout_missionContainer)

        self.verticalSpacer = QSpacerItem(20, 519, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_25.addItem(self.verticalSpacer)

        self.scrollArea_missions.setWidget(self.scrollAreaWidgetContents_Missions)

        self.verticalLayout_24.addWidget(self.scrollArea_missions)

        self.StackedWidget_mainSidebar.addWidget(self.SideBarMissionsPage)

        self.horizontalLayout_2.addWidget(self.StackedWidget_mainSidebar)

        self.frame_dashboardGraph = QFrame(self.page_centralDashboard)
        self.frame_dashboardGraph.setObjectName(u"frame_dashboardGraph")
        self.frame_dashboardGraph.setFrameShape(QFrame.NoFrame)
        self.frame_dashboardGraph.setFrameShadow(QFrame.Raised)
        self.frame_dashboardGraph.setLineWidth(0)
        self.verticalLayout_15 = QVBoxLayout(self.frame_dashboardGraph)
        self.verticalLayout_15.setSpacing(0)
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.verticalLayout_15.setContentsMargins(0, 0, 0, 0)
        self.splitter = QSplitter(self.frame_dashboardGraph)
        self.splitter.setObjectName(u"splitter")
        self.splitter.setOrientation(Qt.Vertical)
        self.splitter.setOpaqueResize(False)
        self.splitter.setHandleWidth(0)
        self.verticalLayoutWidget_2 = QWidget(self.splitter)
        self.verticalLayoutWidget_2.setObjectName(u"verticalLayoutWidget_2")
        self.layout_Graphs = QVBoxLayout(self.verticalLayoutWidget_2)
        self.layout_Graphs.setSpacing(4)
        self.layout_Graphs.setObjectName(u"layout_Graphs")
        self.layout_Graphs.setContentsMargins(0, 0, 0, 1)
        self.frame_graphContainer = QFrame(self.verticalLayoutWidget_2)
        self.frame_graphContainer.setObjectName(u"frame_graphContainer")
        self.frame_graphContainer.setMinimumSize(QSize(0, 350))
        self.frame_graphContainer.setFrameShape(QFrame.NoFrame)
        self.frame_graphContainer.setFrameShadow(QFrame.Raised)
        self.verticalLayout_19 = QVBoxLayout(self.frame_graphContainer)
        self.verticalLayout_19.setSpacing(0)
        self.verticalLayout_19.setObjectName(u"verticalLayout_19")
        self.verticalLayout_19.setContentsMargins(2, 2, 2, 2)
        self.layout_graphContainer = QGridLayout()
        self.layout_graphContainer.setSpacing(0)
        self.layout_graphContainer.setObjectName(u"layout_graphContainer")

        self.verticalLayout_19.addLayout(self.layout_graphContainer)


        self.layout_Graphs.addWidget(self.frame_graphContainer)

        self.splitter.addWidget(self.verticalLayoutWidget_2)
        self.verticalLayoutWidget = QWidget(self.splitter)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.layout_terminalContainer = QVBoxLayout(self.verticalLayoutWidget)
        self.layout_terminalContainer.setSpacing(0)
        self.layout_terminalContainer.setObjectName(u"layout_terminalContainer")
        self.layout_terminalContainer.setContentsMargins(0, 1, 0, 0)
        self.frame_terminalContainer = QFrame(self.verticalLayoutWidget)
        self.frame_terminalContainer.setObjectName(u"frame_terminalContainer")
        self.frame_terminalContainer.setMinimumSize(QSize(0, 100))
        self.frame_terminalContainer.setFrameShape(QFrame.NoFrame)
        self.frame_terminalContainer.setFrameShadow(QFrame.Raised)
        self.verticalLayout_13 = QVBoxLayout(self.frame_terminalContainer)
        self.verticalLayout_13.setSpacing(4)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.verticalLayout_13.setContentsMargins(4, 4, 4, 4)
        self.frame_terminalTextBrowserContainer = QFrame(self.frame_terminalContainer)
        self.frame_terminalTextBrowserContainer.setObjectName(u"frame_terminalTextBrowserContainer")
        self.frame_terminalTextBrowserContainer.setFrameShape(QFrame.Box)
        self.frame_terminalTextBrowserContainer.setFrameShadow(QFrame.Raised)
        self.verticalLayout_20 = QVBoxLayout(self.frame_terminalTextBrowserContainer)
        self.verticalLayout_20.setSpacing(0)
        self.verticalLayout_20.setObjectName(u"verticalLayout_20")
        self.verticalLayout_20.setContentsMargins(1, 1, 3, 1)
        self.textBrowser_terminal = QTextBrowser(self.frame_terminalTextBrowserContainer)
        self.textBrowser_terminal.setObjectName(u"textBrowser_terminal")
        self.textBrowser_terminal.viewport().setProperty("cursor", QCursor(Qt.IBeamCursor))
        self.textBrowser_terminal.setFrameShape(QFrame.Box)
        self.textBrowser_terminal.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.textBrowser_terminal.setAutoFormatting(QTextEdit.AutoNone)
        self.textBrowser_terminal.setOpenExternalLinks(True)

        self.verticalLayout_20.addWidget(self.textBrowser_terminal)


        self.verticalLayout_13.addWidget(self.frame_terminalTextBrowserContainer)

        self.frame_MessageSender = QFrame(self.frame_terminalContainer)
        self.frame_MessageSender.setObjectName(u"frame_MessageSender")
        self.frame_MessageSender.setMinimumSize(QSize(0, 35))
        self.frame_MessageSender.setMaximumSize(QSize(16777215, 35))
        self.frame_MessageSender.setFrameShape(QFrame.NoFrame)
        self.frame_MessageSender.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_6 = QHBoxLayout(self.frame_MessageSender)
        self.horizontalLayout_6.setSpacing(2)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(3, 0, 3, 0)
        self.btn_toggleAutoScroll = QPushButton(self.frame_MessageSender)
        self.btn_toggleAutoScroll.setObjectName(u"btn_toggleAutoScroll")
        self.btn_toggleAutoScroll.setMinimumSize(QSize(40, 27))
        self.btn_toggleAutoScroll.setMaximumSize(QSize(40, 27))
        self.btn_toggleAutoScroll.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_toggleAutoScroll.setCheckable(True)
        self.btn_toggleAutoScroll.setChecked(True)

        self.horizontalLayout_6.addWidget(self.btn_toggleAutoScroll)

        self.btn_clearTerminal = QPushButton(self.frame_MessageSender)
        self.btn_clearTerminal.setObjectName(u"btn_clearTerminal")
        self.btn_clearTerminal.setMinimumSize(QSize(40, 27))
        self.btn_clearTerminal.setMaximumSize(QSize(40, 27))
        self.btn_clearTerminal.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_clearTerminal.setStyleSheet(u"")
        icon4 = QIcon()
        icon4.addFile(u":/icons/icons/bin.png", QSize(), QIcon.Normal, QIcon.Off)
        self.btn_clearTerminal.setIcon(icon4)
        self.btn_clearTerminal.setIconSize(QSize(12, 12))

        self.horizontalLayout_6.addWidget(self.btn_clearTerminal)

        self.terminal_input = QLineEdit(self.frame_MessageSender)
        self.terminal_input.setObjectName(u"terminal_input")
        self.terminal_input.setMinimumSize(QSize(0, 35))
        self.terminal_input.setMaximumSize(QSize(16777215, 35))

        self.horizontalLayout_6.addWidget(self.terminal_input)

        self.btn_toggleNotifications = QPushButton(self.frame_MessageSender)
        self.btn_toggleNotifications.setObjectName(u"btn_toggleNotifications")
        self.btn_toggleNotifications.setMinimumSize(QSize(40, 27))
        self.btn_toggleNotifications.setMaximumSize(QSize(40, 27))
        self.btn_toggleNotifications.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_toggleNotifications.setCheckable(True)

        self.horizontalLayout_6.addWidget(self.btn_toggleNotifications)


        self.verticalLayout_13.addWidget(self.frame_MessageSender)


        self.layout_terminalContainer.addWidget(self.frame_terminalContainer)

        self.splitter.addWidget(self.verticalLayoutWidget)

        self.verticalLayout_15.addWidget(self.splitter)


        self.horizontalLayout_2.addWidget(self.frame_dashboardGraph)

        self.stackedWidget_central.addWidget(self.page_centralDashboard)

        self.verticalLayout_2.addWidget(self.stackedWidget_central)

        self.statusBarFrame = QFrame(self.centralFrame)
        self.statusBarFrame.setObjectName(u"statusBarFrame")
        self.statusBarFrame.setMinimumSize(QSize(0, 22))
        self.statusBarFrame.setMaximumSize(QSize(16777215, 22))
        self.statusBarFrame.setFrameShape(QFrame.NoFrame)
        self.statusBarFrame.setFrameShadow(QFrame.Raised)
        self.statusBarFrame.setLineWidth(0)
        self.horizontalLayout = QHBoxLayout(self.statusBarFrame)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.label_statusBar = QLabel(self.statusBarFrame)
        self.label_statusBar.setObjectName(u"label_statusBar")

        self.horizontalLayout.addWidget(self.label_statusBar)

        self.horizontalSpacer = QSpacerItem(933, 13, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)


        self.verticalLayout_2.addWidget(self.statusBarFrame)


        self.verticalLayout.addWidget(self.centralFrame)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        self.stackedWidget_central.setCurrentIndex(1)
        self.StackedWidget_mainSidebar.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
#if QT_CONFIG(tooltip)
        self.btn_goBackHome.setToolTip(QCoreApplication.translate("MainWindow", u"Go Back Home", None))
#endif // QT_CONFIG(tooltip)
        self.btn_goBackHome.setText(QCoreApplication.translate("MainWindow", u"GO BACK", None))
        self.lineEdit_roomCode.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Insert Room Code", None))
#if QT_CONFIG(tooltip)
        self.btn_openRoom.setToolTip(QCoreApplication.translate("MainWindow", u"Open Shared Room", None))
#endif // QT_CONFIG(tooltip)
        self.btn_openRoom.setText(QCoreApplication.translate("MainWindow", u"OPEN", None))
#if QT_CONFIG(tooltip)
        self.btn_joinRoom.setToolTip(QCoreApplication.translate("MainWindow", u"Join Shared Room", None))
#endif // QT_CONFIG(tooltip)
        self.btn_joinRoom.setText(QCoreApplication.translate("MainWindow", u"JOIN", None))
#if QT_CONFIG(tooltip)
        self.btn_sharedRoom.setToolTip(QCoreApplication.translate("MainWindow", u"Toggle Shared Rooms Menu", None))
#endif // QT_CONFIG(tooltip)
        self.btn_sharedRoom.setText(QCoreApplication.translate("MainWindow", u"SHARED ROOM", None))
#if QT_CONFIG(tooltip)
        self.btn_reloadWIndow.setToolTip(QCoreApplication.translate("MainWindow", u"Realod The Window", None))
#endif // QT_CONFIG(tooltip)
        self.btn_reloadWIndow.setText(QCoreApplication.translate("MainWindow", u"RELOAD WINDOW", None))
        self.label_longVersion.setText(QCoreApplication.translate("MainWindow", u"VERSION: COSMOS-v1.0.0-ALPHA", None))
#if QT_CONFIG(tooltip)
        self.btn_missionDisplay.setToolTip(QCoreApplication.translate("MainWindow", u"Select Mission", None))
#endif // QT_CONFIG(tooltip)
        self.btn_missionDisplay.setText(QCoreApplication.translate("MainWindow", u"NO MISSION ACTIVE", None))
#if QT_CONFIG(tooltip)
        self.btn_toggleRecordings.setToolTip(QCoreApplication.translate("MainWindow", u"Toggle Recording", None))
#endif // QT_CONFIG(tooltip)
        self.btn_toggleRecordings.setText(QCoreApplication.translate("MainWindow", u" RECORDING", None))
#if QT_CONFIG(tooltip)
        self.btn_toggleCloudBackup.setToolTip(QCoreApplication.translate("MainWindow", u"Toggle Cloud Backup", None))
#endif // QT_CONFIG(tooltip)
        self.btn_toggleCloudBackup.setText(QCoreApplication.translate("MainWindow", u"  CLOUD BACKUP", None))
        self.label_state.setText(QCoreApplication.translate("MainWindow", u"N/A", None))
        self.label_countdown.setText(QCoreApplication.translate("MainWindow", u"T- 00:00:00.0", None))
#if QT_CONFIG(tooltip)
        self.cb_bauds.setToolTip(QCoreApplication.translate("MainWindow", u"Baud Speed Option", None))
#endif // QT_CONFIG(tooltip)
        self.cb_bauds.setPlaceholderText(QCoreApplication.translate("MainWindow", u"N/A", None))
#if QT_CONFIG(tooltip)
        self.cb_ports.setToolTip(QCoreApplication.translate("MainWindow", u"Port Options", None))
#endif // QT_CONFIG(tooltip)
        self.cb_ports.setPlaceholderText(QCoreApplication.translate("MainWindow", u"N/A", None))
#if QT_CONFIG(tooltip)
        self.btn_toggleAutoReconnection.setToolTip(QCoreApplication.translate("MainWindow", u"Toggle Auto Reconnection", None))
#endif // QT_CONFIG(tooltip)
        self.btn_toggleAutoReconnection.setText("")
#if QT_CONFIG(tooltip)
        self.btn_connectBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Serial Connection", None))
#endif // QT_CONFIG(tooltip)
        self.btn_connectBtn.setText(QCoreApplication.translate("MainWindow", u"CONNECT", None))
#if QT_CONFIG(tooltip)
        self.btn_smallModeTogle.setToolTip(QCoreApplication.translate("MainWindow", u"Toggle Small Mode", None))
#endif // QT_CONFIG(tooltip)
        self.btn_smallModeTogle.setText("")
#if QT_CONFIG(tooltip)
        self.btn_settingsToggle.setToolTip(QCoreApplication.translate("MainWindow", u"Go To Preferences", None))
#endif // QT_CONFIG(tooltip)
        self.btn_settingsToggle.setText("")
#if QT_CONFIG(tooltip)
        self.btn_connectionDropdown.setToolTip(QCoreApplication.translate("MainWindow", u"Toggle Connection Menu", None))
#endif // QT_CONFIG(tooltip)
        self.btn_connectionDropdown.setText("")
#if QT_CONFIG(tooltip)
        self.btn_GoBack.setToolTip(QCoreApplication.translate("MainWindow", u"Go Back To Home", None))
#endif // QT_CONFIG(tooltip)
        self.btn_GoBack.setText(QCoreApplication.translate("MainWindow", u"GO BACK", None))
#if QT_CONFIG(tooltip)
        self.btn_createMission.setToolTip(QCoreApplication.translate("MainWindow", u"Create New Mission", None))
#endif // QT_CONFIG(tooltip)
        self.btn_createMission.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.textBrowser_terminal.setHtml(QCoreApplication.translate("MainWindow", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"</style></head><body style=\" font-family:'MS Shell Dlg 2'; font-size:8.25pt; font-weight:400; font-style:normal;\">\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Video Med'; font-size:10pt; font-weight:504;\"><br /></p></body></html>", None))
#if QT_CONFIG(tooltip)
        self.btn_toggleAutoScroll.setToolTip(QCoreApplication.translate("MainWindow", u"Toggle AutoScroll", None))
#endif // QT_CONFIG(tooltip)
        self.btn_toggleAutoScroll.setText("")
#if QT_CONFIG(tooltip)
        self.btn_clearTerminal.setToolTip(QCoreApplication.translate("MainWindow", u"Clear Terminal", None))
#endif // QT_CONFIG(tooltip)
        self.btn_clearTerminal.setText("")
        self.terminal_input.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Type here a message to send to the serial port", None))
#if QT_CONFIG(tooltip)
        self.btn_toggleNotifications.setToolTip(QCoreApplication.translate("MainWindow", u"Show Recent Notifications", None))
#endif // QT_CONFIG(tooltip)
        self.btn_toggleNotifications.setText("")
        self.label_statusBar.setText(QCoreApplication.translate("MainWindow", u"Version", None))
    # retranslateUi

