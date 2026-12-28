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
from typing import List, Optional

from PySide6.QtCore import QTimer

BAUDS_OPTIONS = {
    "1200": 1200,
    "2400": 2400,
    "4800": 4800,
    "9600": 9600,
    "19200": 19200,
    "38400": 38400,
    "57600": 57600,
    "115200": 115200,
}


class ConnectionModel:
    def __init__(self, root) -> None:
        self.root = root
        self.serialModel = self.root.serialModel
        self.dataModel = self.root.dataModel

        self.last_ports = List[str]
        self.current_port = None
        self.reconnect_port = None
        self.reconnect_enabled = self.root.config.get("HIDDEN.reconnect", 1)

        self.root.ui.cb_bauds.addItems(BAUDS_OPTIONS.keys())
        self.root.ui.cb_bauds.setCurrentText(
            self.root.config.get("HIDDEN.last_bauds", 1)
        )

        if self.reconnect_enabled:
            self.root.ui.btn_toggleAutoReconnection.setChecked(True)

        self.new_port_detect_timer = QTimer()
        self.new_port_detect_timer.timeout.connect(self.port_detection)
        self.new_port_detect_timer.start(200)

        ## initial port update.
        self.port_update()

    ## Update Ports

    def port_detection(self) -> None:
        if len(self.serialModel.port_list) == 0:
            if self.root.ui.btn_connectBtn.isEnabled:
                self.root.ui.btn_connectBtn.setEnabled(False)

        else:
            if not self.root.ui.btn_connectBtn.isEnabled():
                self.root.ui.btn_connectBtn.setEnabled(True)

        if self.serialModel.port_list != self.last_ports:
            self.last_ports = self.serialModel.port_list
            self.port_update()

            if (
                self.reconnect_enabled
                and self.reconnect_port in self.serialModel.port_list
            ):
                index = self.serialModel.port_list.index(self.reconnect_port)
                self.root.ui.cb_ports.setCurrentIndex(index)
                self.conn_switch()

        else:
            self.serialModel.update_ports()

    def port_update(self) -> None:
        self.serialModel.update_ports()
        self.root.ui.cb_ports.clear()

        if self.serialModel.port_list:
            # Add available ports to the combobox
            self.root.ui.cb_ports.addItems(self.serialModel.port_list)
            last_port = self.root.config.get("HIDDEN.last_port", 1)

            if last_port in self.serialModel.port_list:
                index = self.serialModel.port_list.index(last_port)

                # Set index to the last used port
                self.root.ui.cb_ports.setCurrentIndex(index)

            else:
                # Set index to the first port
                self.root.ui.cb_ports.setCurrentIndex(0)

    ## Connect & Disconnect

    def conn_switch(self) -> None:
        if self.serialModel.is_connected:
            self.close_conn()

        else:
            self.current_port = self.root.ui.cb_ports.currentText()
            self.open_conn()

    def open_conn(self) -> None:
        ## Set serial settings.
        self.serialModel.ser.port = self.current_port
        self.serialModel.ser.baudrate = int(self.root.ui.cb_bauds.currentText())

        ## Open the serial port.
        (
            success,
            message,
        ) = self.serialModel.open_serial()

        if success:
            if self.reconnect_enabled:
                self.reconnect_port = self.current_port

            # start threads & timers
            self.dataModel.start_reader_thread()
            self.new_port_detect_timer.stop()
            self.root.terminal.terminal_clearer.start()

            # update ui and visualization
            self.root.ui.btn_connectBtn.setChecked(True)
            self.root.visualizationModel.to_connected()
            self.root.ui.btn_connectBtn.setText(f"CONNECTED: [ {self.current_port} ]")
            self.root.terminal.write(
                f"<b style='color:#8cb854;'>[ CONNECTED TO: {self.current_port} ]</b>"
            )

        else:
            self.handle_connection_error(message)

    def close_conn(self) -> None:
        self.dataModel.stop_reader_thread()
        self.new_port_detect_timer.start()
        self.root.terminal.terminal_clearer.stop()

        self.serialModel.close_serial()

        self.root.visualizationModel.to_disconnected()
        self.root.ui.btn_connectBtn.setChecked(False)
        self.root.ui.btn_connectBtn.setText("CONNECT")
        self.root.terminal.write("<b style='color:#a8002a;'>[ DISCONNECTED ]</b>")

    def handle_connection_error(self, message: Optional[str] = None) -> None:
        self.port_update()  # Update ports list in UI
        # self.root.window_controller.set_default_look()

        if message:
            self.root.notifications.new(
                msg=f"Error Connecting: '{message}'",
                duration="long",
                level="error",
            )
        else:
            self.root.notifications.new(
                msg=f"Unknown Error Connecting",
                duration="long",
                level="error",
            )

    def send_data(self, data: Optional[str] = "") -> None:
        if data == None:
            data = self.root.ui.terminal_input.text()
            self.root.ui.terminal_input.setText("")

        if self.root.serialModel.is_connected:
            if len(str(data)) > 0:
                self.serialModel.send(data)
                self.root.terminal.write(
                    f"<ins style='color:#8cb854';>[ Sended -> ]:</ins> '{data}'"
                )

        else:
            self.root.notifications.new(
                level="E", duration="S", message="Not Connected", timestamp=False
            )

    ## Signals

    def on_bauds_changed(self) -> None:
        new_bauds = self.root.ui.cb_bauds.currentText()
        self.root.config.update("HIDDEN.last_bauds", new_bauds, 1)

    def on_port_changed(self) -> None:
        new_port = self.root.ui.cb_ports.currentText()
        self.root.config.update("HIDDEN.last_port", str(new_port), 1)
