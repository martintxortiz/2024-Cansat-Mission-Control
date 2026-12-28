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
from PySide6.QtGui import QColor
from qframelesswindow import StandardTitleBar


class CustomTitleBar(StandardTitleBar):
    def __init__(self, root) -> None:
        super().__init__(root)
        self.closeBtn.setHoverBackgroundColor("#c5504e")
        self.closeBtn.setPressedBackgroundColor("#8a3837")

        self.titleLabel.setStyleSheet(
            "QLabel{color: transparent;background: transparent;}"
        )

        ## for other time (
        """
        self.label = QPushButton(
            text="NO WEATHER ALERTS",
        )
        self.label.setCursor(Qt.ArrowCursor)
        self.label.setFixedHeight(20)
        self.label.setStyleSheet(
            ""margin-left: 4px; padding: 0px 15px 0px 15px; background-color: #badc58; border:2px solid #6ab04c; font: 63 8pt "Video SemBd"; color: black;""
        )
        self.hBoxLayout.insertWidget(2, self.label, 1, Qt.AlignLeft)
        """
        # )

    def update_theme(self, text: str) -> None:
        btns = [self.minBtn, self.maxBtn]
        text_color = QColor(f"#{text}")
        for btn in btns:
            btn.setNormalColor(text_color)
            btn.setHoverColor(text_color)
            btn.setPressedColor(text_color)
            btn.setHoverBackgroundColor(QColor(f"#1A{text}"))
            btn.setPressedBackgroundColor(QColor(f"#33{text}"))

        self.closeBtn.setNormalColor(text_color)
