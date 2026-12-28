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

from PySide6.QtCore import QFile, QIODevice, QTextStream
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QPushButton

BUTTONS_WITH_ICONS = [
    "btn_smallModeTogle",
    "btn_settingsToggle",
    "btn_connectionDropdown",
    "btn_toggleAutoReconnection",
    "btn_clearTerminal",
    "btn_toggleAutoScroll",
    "btn_toggleNotifications",
]


class ThemeModel:
    def __init__(self, root) -> None:
        self.root = root

        self.logger = root.debug.setup_logger("theme-model")

        self.update_theme()

    def update_theme(self) -> None:
        current_theme = self.root.config.get_setting("theme.app_theme")

        qss = self.root.config.get(f"THEMES.{current_theme}.file", 4)
        qss = os.path.join("./src/ui/assets/themes/", qss)

        icons = self.root.config.get(f"THEMES.{current_theme}.icons", 4)
        icons = os.path.join("./src/ui/assets/icons/", icons)

        text = self.root.config.get(f"THEMES.{current_theme}.text", 4)
        bg = self.root.config.get(f"THEMES.{current_theme}.bg", 4)
        secondary = self.root.config.get(f"THEMES.{current_theme}.secondary", 4)
        state = self.root.config.get(f"THEMES.{current_theme}.state", 4)

        self.root.terminal.update_theme(text)
        self.root.titleBar.update_theme(text)
        self.root.visualizationModel.update_theme(text, bg, state)

        # Load QSS file
        _file = QFile(qss)
        _file.open(QIODevice.OpenModeFlag.ReadOnly | QIODevice.OpenModeFlag.Text)
        stream = QTextStream(_file)

        self.root.app.setStyleSheet(stream.readAll())
        _file.close()

        # update button theme if needed
        for button in BUTTONS_WITH_ICONS:
            icon = QIcon(f"{icons}/{button}.png")

            button = getattr(self.root.ui, button)
            assert isinstance(
                button, QPushButton
            )  # Inform MyPy about the type of button
            button.setIcon(icon)
