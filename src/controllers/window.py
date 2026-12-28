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
import os
import subprocess
import sys

from PySide6.QtCore import QAbstractAnimation, QSize, Qt
from PySide6.QtGui import QKeySequence, QShortcut


class WindowController:
    def __init__(self, root) -> None:
        self.root = root
        self.model = root.windowModel

        self.logger = root.debug.setup_logger("window-controller")

        self.small_mode_was_toggled = False
        self.missions_page_enabled = False
        self.settings_page_enabled = False
        self.small_mode_toggled = False

        self.dropdown_enabled = False
        self.room_dropdown_enabled = True

        self.dropdown_ani = self.model.dropdown_ani(
            self.root.ui.frame_connectionDropDown, 120, 68
        )
        self.room_dropdown_ani = self.model.dropdown_ani(
            self.root.ui.frameSharedRoomPanel, 120, 79
        )

        ## Turn Off The Room Dropdown.
        self.toggle_room_dropdown()
        self.toggle_dropdown()

    ## Dropdowns

    def toggle_dropdown(self) -> None:
        self.dropdown_enabled = not self.dropdown_enabled
        if self.dropdown_enabled:
            self.dropdown_ani.setDirection(QAbstractAnimation.Direction.Forward)
            self.dropdown_ani.start()

        else:
            self.dropdown_ani.setDirection(QAbstractAnimation.Direction.Backward)
            self.dropdown_ani.start()

    def toggle_room_dropdown(self) -> None:
        self.room_dropdown_enabled = not self.room_dropdown_enabled
        if self.room_dropdown_enabled:
            self.room_dropdown_ani.setDirection(QAbstractAnimation.Direction.Forward)
            self.room_dropdown_ani.start()

        else:
            self.room_dropdown_ani.setDirection(QAbstractAnimation.Direction.Backward)
            self.room_dropdown_ani.start()

    ## Small Mode
    def toggle_small_mode(self) -> None:
        self.small_mode_toggled = not self.small_mode_toggled
        if self.small_mode_toggled:
            self.root.ui.frame_dashboardGraph.hide()

            self.root.setFixedWidth(273)

            h = self.root.height()
            if h < 700 or h > 1000:
                self.root.resize(QSize(273, 600))

            self.root.ui.btn_smallModeTogle.setChecked(True)
        else:
            self.root.ui.frame_dashboardGraph.show()

            self.root.setMinimumWidth(750)
            self.root.setMaximumWidth(16777215)
            self.root.resize(QSize(1150, self.root.height()))

            self.small_mode_was_toggled = False
            self.root.ui.btn_smallModeTogle.setChecked(False)

    ## Pages
    def toggle_settings_page(self) -> None:
        self.settings_page_enabled = not self.settings_page_enabled

        if self.settings_page_enabled:
            self.root.ui.stackedWidget_central.setCurrentIndex(0)
            self.root.windowModel.ani_settings()

            if self.small_mode_toggled:
                self.small_mode_was_toggled = True
                self.toggle_small_mode()

        else:
            self.root.ui.stackedWidget_central.setCurrentIndex(1)
            self.root.windowModel.ani_main()

            if self.small_mode_was_toggled:
                self.toggle_small_mode()

    def toggle_mission_page(self) -> None:
        self.missions_page_enabled = not self.missions_page_enabled

        if self.missions_page_enabled:
            self.root.ui.StackedWidget_mainSidebar.setCurrentIndex(1)
            self.root.windowModel.ani_msn()

        else:
            self.root.ui.StackedWidget_mainSidebar.setCurrentIndex(0)
            self.root.windowModel.ani_sidebar()

    ## Util

    def restart_window(self) -> None:
        # if this fails in dev mode try to recreate the venv
        if not self.root.BUILD:
            if os.name == "posix":
                venv_activate_script = os.path.join(".", ".venv", "bin", "activate")
                activate_command = (
                    f"source {venv_activate_script} && python launcher.py"
                )
            elif os.name == "nt":  # Windows
                venv_activate_script = os.path.join(".", ".venv", "Scripts", "activate")
                activate_command = f"{venv_activate_script} && python launcher.py"
            else:
                raise NotImplementedError(f"Unsupported operating system: {os.name}")
            # Launch the subprocess
            subprocess.Popen(activate_command, shell=True)

        else:
            subprocess.Popen(["waves.exe"])

        sys.exit()

    ## Other
    def toggle_fullscreen(self) -> None:
        if self.root.isFullScreen():
            self.root.showNormal()

            self.root.titleBar.show()
            self.root.ui.topbarseparator.setMaximumHeight(30)
            self.root.ui.topbarseparator.setMinimumHeight(30)

            self.root.ui.btn_smallModeTogle.show()

        else:
            self.root.showFullScreen()
            self.root.titleBar.hide()
            self.root.ui.btn_smallModeTogle.hide()

            self.root.ui.topbarseparator.setMaximumHeight(15)
            self.root.ui.topbarseparator.setMinimumHeight(15)

    def setup_signals(self) -> None:
        self.root.ui.btn_connectionDropdown.clicked.connect(self.toggle_dropdown)
        self.root.ui.btn_smallModeTogle.clicked.connect(self.toggle_small_mode)
        self.root.ui.btn_settingsToggle.clicked.connect(self.toggle_settings_page)
        self.root.ui.btn_goBackHome.clicked.connect(self.toggle_settings_page)
        self.root.ui.btn_missionDisplay.clicked.connect(self.toggle_mission_page)
        self.root.ui.btn_GoBack.clicked.connect(self.toggle_mission_page)
        self.root.ui.btn_reloadWIndow.clicked.connect(self.restart_window)
        self.root.ui.btn_sharedRoom.clicked.connect(self.toggle_room_dropdown)

        full_screen_shortcut = QShortcut(QKeySequence(Qt.Key_F11), self.root)  # type: ignore[attr-defined]
        full_screen_shortcut.activated.connect(self.toggle_fullscreen)
