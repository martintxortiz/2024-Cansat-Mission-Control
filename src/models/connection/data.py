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
from PySide6.QtCore import QDateTime, QObject, QThread, Signal


class DataModel(QObject):
    update_value_chain = Signal(list)
    write_terminal = Signal(str)

    def __init__(self, root) -> None:
        super().__init__(root)

        self.root = root
        self.logger = root.debug.setup_logger("data")
        self.serialModel = root.serialModel

        ## Retrieve settings.
        self.packet_header = str(
            self.root.config.get_setting("packet.signature_header")
        )
        self.message_header = str(
            self.root.config.get_setting("packet.msg_signature_header")
        )
        self.packet_split_char = str(self.root.config.get_setting("packet.split_char"))
        self.write_raw = self.root.config.get_setting("dashboard.terminal_write_mode")

        ## Initialize attributes related to communication mode.
        self.mode = 0  # Serial (Temporal)

        self.unknown_header_flag = False
        self.handling_flag = False

    def start_reader_thread(self) -> None:
        if self.mode == 0:
            self.reader_thread = SerialReaderThread(self)

            self.reader_thread.error.connect(self.root.notifications.new)
            self.reader_thread.message.connect(self.root.notifications.msg)

            self.reader_thread.start()

        self.logger.debug(f"reader thread started ({self.mode}) mode")

    def stop_reader_thread(self) -> None:
        self.reader_thread.terminate()
        self.logger.debug(f"reader thread stopped")

    def handle_thread_stop(self) -> None:
        self.root.connectionModel.close_conn()
        self.logger.warning(f"unplug detected")

    ## Misc

    def setup_signals(self) -> None:
        self.write_terminal.connect(self.root.terminal.write)
        self.update_value_chain.connect(
            self.root.visualizationModel.info_update.update_value_chain
        )


## Threads


class SerialReaderThread(QThread):
    unplugged = Signal()
    error = Signal(str, str, str)
    message = Signal(str, str)

    def __init__(self, root) -> None:
        super().__init__(root)

        self.root = root

        self.unplugged_flag = False
        self.unknown_header_flag = False

        self.unplugged.connect(self.root.handle_thread_stop)

    def run(self) -> None:
        ## while connected flag.
        while self.root.serialModel.is_connected:
            ## if the serial is actually openned.
            if self.root.serialModel.ser.isOpen():
                ## try and read.
                data = self.root.serialModel.read()

                ## serial exception, most likely and Unplug so close the connection.

                ## process the data.
                if data == "DecodeError":
                    self.error.emit("Skipping Corrupted Packet.", "E", "M")
                    self.root.logger.warning(f"Corrupted Data: {data}")
                    continue

                elif data == "UnPlugged":
                    self.root.serialModel.ser.close()

                else:
                    self.process_data(data)

            ## if serial has been closed but flag think is connected.
            else:
                if not self.unplugged_flag:
                    self.unplugged_flag = True
                    self.unplugged.emit()
                    self.wait()

    def process_data(self, data: str) -> None:
        now = QDateTime.currentDateTime().toString("dd.MM.yyyy,hh.mm.ss.zz")

        if len(data) > 2:
            ## Detect Telemetry Packet.
            if data.startswith(self.root.packet_header):
                if self.unknown_header_flag:
                    self.unknown_header_flag = False

                ## Remove packet header and split the data.
                formatted_data = data.replace(self.root.packet_header, "")
                value_chain = formatted_data.strip().split(
                    f"{self.root.packet_split_char}"
                )

                ## Emit signal to update value chain.
                self.root.update_value_chain.emit(value_chain)

                ## Write to terminal based on the write_raw flag.
                if self.root.write_raw:
                    self.root.write_terminal.emit(data)
                else:
                    self.root.write_terminal.emit(str(value_chain))

                ## Write recording if enabled.
                self.root.root.recordingModel.write_recording(now, value_chain)

            ## Detect Message Header.
            elif data.startswith(self.root.message_header):
                ## Emit signal for message notification.
                data = (
                    data.replace(self.root.message_header, "")
                    .replace("\n", "")
                    .replace("\r", "")
                )
                self.message.emit(data, self.root.serialModel.ser.port)
                self.root.root.recordingModel.write_recording(now, ["EVENT", f"{data}"])

            ## Unknown header case.
            else:
                if not self.unknown_header_flag:
                    self.unknown_header_flag = True
                    header_preview = data[:20] + "..." if len(data) > 20 else data

                    ## Emit error signal for unknown packet signature header.
                    self.error.emit(
                        f"Unknown Packet Signature Header: '{header_preview}'", "E", "M"
                    )

            ## Write to blackbox regardless of data content.
            self.root.root.recordingModel.write_blackbox(now, data)


# TODO: add Room reader
