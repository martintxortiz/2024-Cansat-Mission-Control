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
from PySide6.QtCore import QTime, QTimer


class TerminalModel:
    def __init__(self, root) -> None:
        self.root = root

        ## Default text color and autoscroll configuration.
        self.text_color = "#a0a1a3"
        self.autoscroll = not root.config.get("HIDDEN.autoscroll", 1)

        ## Maximum number of lines to display in the terminal.
        self.max_lines = 200

        ## Timer to periodically check and clear excessive lines.
        self.terminal_clearer = QTimer()
        self.terminal_clearer.setInterval(30000)
        self.terminal_clearer.timeout.connect(self.check_line_amount)
        self.terminal_clearer.start()

        ## Toggle autoscroll setting.
        self.toggle_autoscroll()

    ## Function to write messages to the terminal.
    def write(self, data: str, custom_prefix: str = "") -> None:
        time_stamp = QTime.currentTime().toString("hh:mm:ss.zzz")
        message_prefix = (
            f"[{time_stamp}]:"
            if custom_prefix == ""
            else f"[{time_stamp} <strong style='color:#B3{self.text_color}';>{custom_prefix}</strong>]:"
        )
        message = (
            f"\t<td>{message_prefix} <ins style='color:#{self.text_color}'>{data}</td>"
        )
        self.root.ui.textBrowser_terminal.append(message)

        # Autoscroll to the latest message
        if self.autoscroll:
            scrollbar = self.root.ui.textBrowser_terminal.verticalScrollBar()
            scrollbar.setValue(scrollbar.maximum())

    ## Update the theme and text color.
    def update_theme(self, text: str) -> None:
        self.text_color = text

    ## Toggle autoscroll option.
    def toggle_autoscroll(self) -> None:
        self.autoscroll = not self.autoscroll
        self.root.ui.btn_toggleAutoScroll.setChecked(self.autoscroll)
        self.root.config.update("HIDDEN.autoscroll", self.autoscroll, 1)

    ## Clear the terminal.
    def clear(self) -> None:
        self.root.ui.textBrowser_terminal.clear()

    ## Check line amount and clear excessive lines if needed.
    def check_line_amount(self) -> None:
        if self.root.ui.textBrowser_terminal.document().blockCount() > self.max_lines:
            self.clear()
