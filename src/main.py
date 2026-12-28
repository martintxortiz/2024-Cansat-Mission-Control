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
from typing import Any, Dict

from PySide6.QtWidgets import QLabel
from qframelesswindow import FramelessMainWindow

from src.controllers import ConnectionController, WindowController
from src.models import (
    CloudModel,
    ConfigModel,
    ConnectionModel,
    DataModel,
    DebugModel,
    MissionsModel,
    NotificationModel,
    RecordingModel,
    SerialModel,
    TerminalModel,
    ThemeModel,
    VisualizationModel,
    WindowModel,
)
from src.ui import CustomTitleBar, Preference, Ui_MainWindow


# TODO: FIX BUG: add a way to import the google credentials, and detect when they are not there. real time api call for live tlm update in web
# BUG: unplug detect and disconnect not working
class MainWindow(FramelessMainWindow):
    DEBUG = True
    BUILD = False

    def __init__(self, app) -> None:
        super().__init__()

        self.app = app

        ## Set the titleBar.
        self.custom_titleBar = CustomTitleBar(self)
        self.setTitleBar(self.custom_titleBar)

        ## SetUp Ui.
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        ## Models.
        self.debug = DebugModel(self.DEBUG)
        self.config = ConfigModel(self.debug)
        self.notifications = NotificationModel(self)
        self.serialModel = SerialModel(self)
        self.terminal = TerminalModel(self)
        self.cloudModel = CloudModel(self)  ## <-- need maintenance
        self.missionModel = MissionsModel(self)  ## <-- needs to be fucking built
        self.recordingModel = RecordingModel(self)
        self.windowModel = WindowModel(self)
        self.dataModel = DataModel(self)
        self.connectionModel = ConnectionModel(self)
        self.visualizationModel = VisualizationModel(self)
        self.themes = ThemeModel(self)

        ## Controllers.
        self.windowController = WindowController(self)
        self.connectionController = ConnectionController(self)

        self.setup_signals()
        self.setup_setting_widgets()

        ## Raise titlebar, show the window.
        self.titleBar.raise_()
        self.show()
        # self.showMaximized()
        self.windowModel.ani_main()

    def setup_signals(self) -> None:
        self.dataModel.setup_signals()
        self.windowController.setup_signals()
        self.connectionController.setup_signals()

        self.ui.btn_clearTerminal.clicked.connect(self.terminal.clear)
        self.ui.btn_toggleAutoScroll.clicked.connect(self.terminal.toggle_autoscroll)
        self.ui.terminal_input.returnPressed.connect(self.connectionModel.send_data)

        self.ui.btn_toggleRecordings.clicked.connect(
            self.recordingModel.toggle_recordings
        )
        self.ui.btn_toggleCloudBackup.clicked.connect(
            self.recordingModel.toggle_cloud_backup
        )
        self.ui.btn_toggleNotifications.clicked.connect(
            self.notifications.toggle_notification_list
        )

    def setup_setting_widgets(self) -> None:
        preferences_data: Dict[str, Dict[str, Any]] = self.config.get("SETTINGS", 1)
        for category, items in preferences_data.items():
            ## Create a category label.
            category_label = QLabel(f"// {category.upper()}")
            self.ui.layout_preferences.addWidget(category_label)

            ## Create a setting widget.
            for name, setting_data in items.items():
                setting_name = f"{category}.{name}"
                need_restart = bool(setting_data.get("restart"))
                type_name = setting_data.get(
                    "type", type(setting_data.get("value")).__name__
                )

                ## Create a preference widget.
                setting_widget = Preference(
                    self,
                    key=setting_name,
                    name=setting_data.get("name"),
                    description=setting_data.get("description"),
                    type_name=type_name,
                    data=setting_data,
                    need_restart=need_restart,
                )
                self.ui.layout_preferences.addWidget(setting_widget)


# ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠀⠀⠀⠀⠀⠀⡀⠀⠀⠀⠀⡀⠀⠀⠀⢸⠇⠀⠀⠀⠀⠀⡆⠀⠀
# ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡄⠀⢸⠀⠀⠀⢰⠀⠀⢩⠀⠀⠀⠀⡁⠀⠀⡈⡂⠃⠀⠀⠀⠀⠀⡇⠀⠀
# ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠶⠀⠀⢸⡀⠀⠈⠀⢽⠀⠀⠀⠐⡅⠀⠹⠀⠀⠀⠀⠃⠀⡀⡡⠊⠀⠀⠀⢄⠞⠁⡅⠀⠀
# ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⡄⠀⠀⠁⠃⠀⠀⠔⠀⠀⠐⣒⠄⠀⠀⣸⠀⣈⡄⢀⠀⡀⡊⢠⡢⠖⣁⣀⣤⡕⠊⠁⠀⢸⠀⠀⠀
# ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢫⢇⠀⠀⠁⠈⠦⡀⣎⣠⣵⢿⢾⢐⣞⣯⣵⡾⠾⠷⣗⠖⠛⠋⢛⡟⠛⠉⠁⠉⠀⠀⠀⠀⡅⠀⠀⠀
# ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢁⠩⣄⡄⣀⡊⣮⣚⡗⢫⠉⠁⠁⠁⠈⠆⠀⠀⠀⠀⠀⠀⣀⡮⠠⠀⠂⠀⢆⡠⠀⠀⠀⠃⠀⠀⠀
# ⠀⠀⠀⠀⠀⠀⠀⠀⠩⡀⠀⠀⠀⠀⢙⣯⡅⡏⠍⠉⠀⣐⣅⡀⠠⠑⠀⡀⠈⡂⠀⠀⠀⣀⣼⠁⠀⠐⠀⠄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
# ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠐⠠⢄⣀⣔⡳⢿⢁⠐⢀⢁⣾⣿⣿⡿⠐⠀⡄⠁⡀⡅⠀⢠⡤⡉⠠⠀⢀⠀⠀⠈⠄⠀⠀⠀⠀⠀⠀⠀⠀⠀
# ⠀⠀⠀⠀⠀⠀⠙⠲⡀⣐⣀⣨⢟⠕⠀⠐⡏⠀⠒⠀⠙⠻⠟⠉⢐⢀⠀⡉⣶⢙⡬⠃⠓⠂⠢⡀⠀⠈⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
# ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡤⠋⠂⠀⠀⠀⠐⠯⡁⠐⠋⠀⠆⢁⠄⣠⢒⣌⠂⠀⠄⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
# ⠀⠀⠀⠀⠀⠀⠀⠀⢠⠟⠁⣇⠀⠀⠀⠀⠀⠀⠙⢤⡀⣀⡦⠲⠌⠃⠈⠂⡀⠀⠀⠀⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
# ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠉⠑⢂⠷⠖⡲⠲⠒⠒⠛⠚⠉⡂⠀⠀⠡⢀⠀⠈⠄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
# ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠠⠃⠀⠀⠃⡀⠀⠀⠀⠈⢄⡈⠐⠠⠀⠀⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
# ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠅⠀⠀⠀⠀⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
