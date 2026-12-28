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
from typing import List

import pyqtgraph as pg
from PySide6.QtCore import QDateTime, QObject
from PySide6.QtWidgets import QLayout

from src.models import DashboardModel, InfoUpdateModel


class VisualizationModel(QObject):
    def __init__(self, root) -> None:
        super().__init__(root)

        self.logger = root.debug.setup_logger("visualization")

        self.root = root
        self.ui = root.ui

        self.text_color = "F0F0F0"
        self.state_color = "323232"
        self.graph_layout = None
        self.setup_pyqtgraph()

        self.dashboards = DashboardModel(self)
        self.info_update = InfoUpdateModel(self)

    def set_state(self, name: str, color: str) -> None:
        self.ui.label_state.setStyleSheet(
            f"""
                background-color: #4D{color};
                border: 1.5px solid #{color};
                color: #{self.text_color};"""
        )

        self.ui.label_state.setText(name)

    def setup_pyqtgraph(self) -> None:
        antialias = self.get_antialias()

        pg.setConfigOptions(
            background="#151515",
            foreground="#A1A1A1",
            segmentedLineMode="on",
            exitCleanup=True,
            antialias=antialias,
            useOpenGL=self.root.config.get_setting("advanced.opengl_enabled"),
            useCupy=True,
            useNumba=True,
        )

        main_layout = pg.GraphicsLayoutWidget()
        if antialias:
            main_layout.setAntialiasing(True)

        self.logger.debug(f"{antialias} - {type(antialias)}")

        self.graph_layout: pg.GraphicsLayout = main_layout.addLayout(
            colspan=1, rowspan=1, border=(0, 0, 0, 0)
        )
        self.graph_layout.setContentsMargins(0, 0, 0, 0)
        self.graph_layout.setSpacing(0)
        self.ui.layout_graphContainer.addWidget(main_layout)

    def get_antialias(self):
        return self.root.config.get_setting("advanced.graphs_antialias")

    def update_theme(self, text: str, bg: str, state: str) -> None:
        # TODO: everything
        self.text_color = text
        self.state_color = state
        self.set_state("N/A", state)

    def to_connected(self) -> None:
        self.info_update.widget_update_timer.start()
        self.info_update.data_stale_timer.start()
        self.last_update_time = QDateTime.currentDateTime()

    def to_disconnected(self) -> None:
        self.info_update.widget_update_timer.stop()
        self.info_update.data_stale_timer.stop()

        self.info_update.last_state = 80085
        self.info_update.default_data_flag = False
        self.last_value_chain: List[float | str] = []

        self.set_state("N/A", self.state_color)
        self.info_update.clear_labels()
        self.info_update.clear_graphs()
        self.info_update.clear_time_label()
        self.info_update.value_chain = ["default"]
