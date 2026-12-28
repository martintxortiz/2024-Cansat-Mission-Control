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
from typing import Any

from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QFileDialog, QWidget

from ..design.generated.settings import Ui_SettingsForm

LOGOUT_STYLE = """
QPushButton{
    border-radius: 4px;
    border: 1px solid rgba(235, 77, 75,0.8);
    background-color: rgba(255, 121, 121,0.5);
    border-left: 0px;
    color: rgba(255, 255, 255, 0.65);
    font: 63 10.5pt "Video SemBd";
}"""


class Preference(QWidget):
    def __init__(
        self,
        root,
        key: str,
        name: str,
        data: dict,
        type_name: type,
        description: str,
        need_restart: bool,
    ) -> None:
        super(Preference, self).__init__(root)

        self.root = root
        self.cloud = root.cloudModel

        self.ui = Ui_SettingsForm()
        self.ui.setupUi(self)

        ## set properties.
        self.key = key
        self.name = name
        self.data = data
        self.type_name = type_name
        self.description = description
        self.need_restart = need_restart

        self.widget: QWidget | None = None
        self.last_value: Any = None
        self.initial_value = self.root.config.get_setting(self.key)

        self.ui.label_config_name.setText(name)
        self.ui.description_label.setText(description)

        self.ui.integer.hide()
        self.ui.toggle.hide()
        self.ui.options.hide()
        self.ui.string.hide()
        self.ui.misc.hide()
        self.ui.profile.hide()
        self.ui.folder.hide()
        self.ui.restart.hide()

        self.ui.description_label.setOpenExternalLinks(True)

        ## Select Type

        if self.type_name == "link_google":
            self.default_style = self.ui.misc.styleSheet()  # save the initial style
            self.ui.misc.show()  # show the button

            self.ui.description_label.setText(f"Loading Google Account Data...")
            self.ui.label_config_name.setText(f"Loading Google Account...")
            self.ui.misc.setText("Loading...")

            ## bind this class to the cloud model
            self.cloud.bind(self)

        elif self.type_name == "select_dashboard":
            self.ui.options.show()
            self.ui.misc.show()

            self.ui.misc.setText("Open Editor")

            dashboards = []
            data = self.root.config.get("DASHBOARDS", 2)
            for option in data:
                dashboards.append(option)

            self.ui.options.addItems(dashboards)
            self.ui.options.setCurrentText(str(self.initial_value))

            self.ui.options.currentIndexChanged.connect(self.select_dashboard)
            self.ui.misc.clicked.connect(self.open_dashboard_editor)

        elif self.type_name == "select_theme":
            self.ui.options.show()
            themes = []

            data = self.root.config.get("THEMES", 4)
            for option in data:
                themes.append(option)

            self.ui.options.addItems(themes)
            self.ui.options.setCurrentText(str(self.initial_value))

            self.ui.options.currentIndexChanged.connect(self.select_theme)

        elif self.type_name == "folder":
            self.ui.misc.show()
            self.ui.folder.show()

            self.ui.misc.setText("Open")
            simplified_path = "/".join(
                self.initial_value.split("/")[-2:]
            )  # Get the last two folders

            if len(simplified_path) > 20:
                simplified_path = simplified_path[:18] + "..."

            self.ui.folder.setText(simplified_path)

            self.ui.misc.clicked.connect(self.open_folder)
            self.ui.folder.clicked.connect(self.choose_folder)

        elif self.type_name == "toggle_widget":
            widget_name = data.get("widget")
            widget_name = widget_name if widget_name else ""
            self.widget = getattr(self.root.ui, widget_name, None)
            self.widget = self.widget if isinstance(self.widget, QWidget) else QWidget()

            self.ui.toggle.show()

            if self.initial_value:
                self.ui.btn_off.setChecked(False)
                self.ui.btn_on.setChecked(True)
            else:
                self.ui.btn_off.setChecked(True)
                self.ui.btn_on.setChecked(False)

                if isinstance(self.widget, QWidget):
                    self.widget.hide()

            self.ui.btn_off.clicked.connect(self.bool_widget_function)
            self.ui.btn_on.clicked.connect(self.bool_widget_function)

        elif self.type_name == "int":
            self.ui.integer.show()
            self.ui.spinBox.setValue(self.initial_value)

            self.ui.spinBox.valueChanged.connect(self.int_function)

        elif self.type_name == "str":
            self.ui.string.show()
            self.ui.string.setText(self.initial_value)
            self.ui.string.textEdited.connect(self.str_function)

        elif self.type_name == "bool":
            self.ui.toggle.show()

            if self.initial_value:
                self.ui.btn_off.setChecked(False)
                self.ui.btn_on.setChecked(True)
            else:
                self.ui.btn_off.setChecked(True)
                self.ui.btn_on.setChecked(False)

            self.ui.btn_off.clicked.connect(self.bool_function)
            self.ui.btn_on.clicked.connect(self.bool_function)

    ## Slot Functions

    def str_function(self):
        new_value = self.ui.string.text()
        self.root.config.update_setting(self.key, str(new_value))

        if self.need_restart:
            if new_value == self.initial_value:
                self.ui.restart.hide()
            else:
                self.ui.restart.show()

    def int_function(self):
        new_value = self.ui.spinBox.value()
        self.root.config.update_setting(self.key, int(new_value))

        if self.need_restart:
            if new_value == self.initial_value:
                self.ui.restart.hide()
            else:
                self.ui.restart.show()

    def open_folder(self):
        try:
            folder_path = os.path.abspath(self.root.config.get_setting(self.key))

            if folder_path:
                # Open the folder in the default file explorer
                if os.name == "nt":  # Windows
                    subprocess.run(["explorer", folder_path])
                elif os.name == "posix":  # Linux/Unix
                    subprocess.run(["xdg-open", folder_path])
                else:
                    raise Exception("Unsupported operating system")

                # Save the relative path to the function or configuration (adjust as per your requirement)
                self.folder_path = os.path.relpath(folder_path)
        except Exception as e:
            raise Exception(f"Error: {e}")

    def choose_folder(self):
        dir_ = self.root.config.get_setting(self.key)
        options = QFileDialog.Options()
        new_value = QFileDialog.getExistingDirectory(
            self, "Select Folder", options=options, dir=dir_
        )

        if new_value:
            self.root.config.update_setting(self.key, new_value)

            simplified_path = "/".join(
                new_value.split("/")[-2:]
            )  # Get the last two folders

            if len(simplified_path) > 20:
                simplified_path = simplified_path[:18] + "..."

            self.ui.folder.setText(simplified_path)

        if self.need_restart:
            if new_value == self.initial_value:
                self.ui.restart.hide()
            else:
                self.ui.restart.show()

    def select_theme(self):
        new_value = self.ui.options.currentText()
        self.root.config.update_setting(self.key, str(new_value))

        self.root.themes.update_theme()

    def select_dashboard(self):
        value = self.ui.options.currentText()
        self.root.config.update_setting(self.key, str(value))
        self.root.visualizationModel.dashboards.switch_current()

    def open_dashboard_editor(self):
        print(
            "Not Working Yet, use Waves Manager (look at the documentation for more information)..."
        )

    def bool_widget_function(self, sender) -> None:
        btn = self.sender().objectName()
        current_value = self.root.config.get_setting(self.key)
        new_value = not current_value

        if new_value:
            if not btn == "btn_off":
                self.ui.btn_on.setChecked(True)
                self.ui.btn_off.setChecked(False)

                self.root.config.update_setting(self.key, new_value)
                if isinstance(self.widget, QWidget):
                    self.widget.show()

                if self.need_restart:
                    if self.initial_value == new_value:
                        self.ui.restart.hide()

                    else:
                        self.ui.restart.show()
            else:
                self.ui.btn_off.setChecked(True)

        else:
            if not btn == "btn_on":
                self.ui.btn_on.setChecked(False)
                self.ui.btn_off.setChecked(True)

                if isinstance(self.widget, QWidget):
                    self.widget.hide()

                self.root.config.update_setting(self.key, new_value)

                if self.need_restart:
                    if self.initial_value == new_value:
                        self.ui.restart.hide()

                    else:
                        self.ui.restart.show()
            else:
                self.ui.btn_on.setChecked(True)

    def bool_function(self, sender) -> None:
        btn = self.sender().objectName()
        current_value = self.root.config.get_setting(self.key)
        new_value = not current_value

        if new_value:
            if not btn == "btn_off":
                self.ui.btn_on.setChecked(True)
                self.ui.btn_off.setChecked(False)

                self.root.config.update_setting(self.key, new_value)

                if self.need_restart:
                    if self.initial_value == new_value:
                        self.ui.restart.hide()

                    else:
                        self.ui.restart.show()
            else:
                self.ui.btn_off.setChecked(True)

        else:
            if not btn == "btn_on":
                self.ui.btn_on.setChecked(False)
                self.ui.btn_off.setChecked(True)

                self.root.config.update_setting(self.key, new_value)

                if self.need_restart:
                    if self.initial_value == new_value:
                        self.ui.restart.hide()

                    else:
                        self.ui.restart.show()
            else:
                self.ui.btn_on.setChecked(True)

    ## Cloud Functions

    def logged_state(self, state: bool | str) -> None:
        ## Change Widget Layout Based on the Logged Sate, Logged In, Not Logged In or No Internet Error.

        if state:
            ## No Internet.
            if state == "NO_INTERNET":
                self.ui.misc.setText("Try Again")
                self.ui.label_config_name.setText("Can't Load Account")
                self.ui.description_label.setText(
                    'No internet connection available, connect to the internet and click "TRY AGAIN", waves will still work without internet connection.'
                )

                self.ui.profile.show()
                pixmap = QPixmap("./src/ui/assets/icons/error.jpg")
                pixmap = pixmap.scaled(65, 65)
                self.ui.profile.setPixmap(pixmap)

                self.disconnect_from_misc([self.cloud.login, self.logout])

                self.ui.misc.clicked.connect(self.internet_try_again)

            ## Account Found
            else:
                self.ui.misc.setText("Log Out")

                self.disconnect_from_misc([self.cloud.login, self.internet_try_again])

                self.ui.misc.clicked.connect(self.logout)

                self.ui.misc.setStyleSheet(LOGOUT_STYLE)

        # Iternet And No Account
        else:
            self.ui.misc.setText("Log In")

            self.disconnect_from_misc([self.logout, self.internet_try_again])

            self.ui.misc.clicked.connect(self.cloud.login)

            self.ui.misc.setStyleSheet(self.default_style)

            self.ui.label_config_name.setText(self.name)
            self.ui.description_label.setText(self.description)

    def disconnect_from_misc(self, functions: list) -> None:
        for func in functions:
            try:
                self.ui.misc.clicked.disconnect(func)
            except:
                pass

    def update_data(self, gmail: str) -> None:
        self.ui.description_label.setText(f"Logged in with '{gmail}'")
        self.ui.label_config_name.setText(f"{gmail}")

        pixmap = QPixmap("./src/config/public/cloud/profile.jpg")
        pixmap = pixmap.scaled(65, 65)
        self.ui.profile.setPixmap(pixmap)
        self.ui.profile.show()

    def internet_try_again(self) -> None:
        self.ui.description_label.setText(f"Loading Google Account Data...")
        self.ui.label_config_name.setText(f"Loading Google Account...")
        self.ui.misc.setText("Loading...")

        self.ui.profile.hide()
        self.ui.misc.clicked.disconnect(self.internet_try_again)

        self.root.cloudModel.account_exists()

    def logout(self) -> None:
        self.cloud.logout()
        self.ui.profile.hide()
