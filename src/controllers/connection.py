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
from PySide6.QtCore import QObject

# TODO: move whole controller to model


class ConnectionController(QObject):
    def __init__(self, root) -> None:
        super().__init__(root)

        self.root = root

        # Models.
        self.connectionModel = self.root.connectionModel

    def toggle_auto_reconnect(self) -> None:
        if self.connectionModel.reconnect_enabled:
            self.root.ui.btn_toggleAutoReconnection.setChecked(False)
            self.root.config.update("HIDDEN.reconnect", False, 1)
            self.connectionModel.reconnect_port = None
            self.connectionModel.reconnect_enabled = False
        else:
            self.root.ui.btn_toggleAutoReconnection.setChecked(True)
            self.root.config.update("HIDDEN.reconnect", True, 1)
            self.connectionModel.reconnect_port = self.root.ui.cb_ports.currentText()
            self.connectionModel.reconnect_enabled = True

    def setup_signals(self) -> None:
        self.root.ui.cb_bauds.currentIndexChanged.connect(
            self.connectionModel.on_bauds_changed
        )
        self.root.ui.cb_ports.currentIndexChanged.connect(
            self.connectionModel.on_port_changed
        )

        self.root.ui.btn_toggleAutoReconnection.clicked.connect(
            self.toggle_auto_reconnect
        )

        self.root.ui.btn_connectBtn.clicked.connect(self.connectionModel.conn_switch)
