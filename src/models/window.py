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
from PySide6.QtCore import QEasingCurve, QObject, QPropertyAnimation
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QGraphicsOpacityEffect, QMessageBox


class WindowModel(QObject):
    def __init__(self, root) -> None:
        super().__init__(root)

        self.root = root

        self.logger = root.debug.setup_logger("window")
        self.initial_setup()

    def initial_setup(self) -> None:
        ## Fetch app properties.
        name = self.root.config.get("name")
        version = self.root.config.get("version")
        dev_phase = self.root.config.get("dev_phase")
        author = self.root.config.get("author")
        icon_path = self.root.config.get("icon")

        ## Set window properties.
        self.root.setWindowIcon(QIcon(icon_path))
        self.root.setWindowTitle(name.upper())

        ## Update status bar with version and development phase information.
        self.root.ui.label_statusBar.setText(f"v{version}-{dev_phase}")

        ## Update the long version label with version, author, and link to documentation.
        self.root.ui.label_longVersion.setText(
            f'// v{version}-{dev_phase}  -  By: {author}  -  <a style="color: #45aaf2" href="https://github.com/martintxortiz/2024-Cansat-Mission-Control">HELP & DOCS</a>'
        )
        self.root.ui.label_longVersion.setOpenExternalLinks(True)

        ## Adjust the size of the splitter in the UI.
        self.root.ui.splitter.setSizes([6000, 100])

    ## Utils

    def runtime_error(self, title: str, error_message: str) -> None:
        self.msg = QMessageBox()
        self.msg.setWindowTitle(f"Waves - Runtime Error: {title}")
        self.msg.setText(f"Runtime Error: '{error_message}'")
        self.msg.setIcon(QMessageBox.Icon.Critical)

        close_btn = self.msg.addButton("Close", QMessageBox.ButtonRole.AcceptRole)
        self.msg.setWindowIcon(QIcon("./src/ui/assets/app.ico"))

        self.msg.setDefaultButton(close_btn)

        self.msg.exec_()

    ## Animations

    def ani_sidebar(self) -> None:
        self.show_animation([self.root.ui.SidebarTlmPage])

    def ani_msn(self) -> None:
        self.show_animation([self.root.ui.SideBarMissionsPage])

    def ani_dash(self) -> None:
        self.show_animation([self.root.ui.frame_dashboardGraph])

    def ani_settings(self) -> None:
        self.show_animation([self.root.ui.page_preferences])

    def ani_main(self) -> None:
        self.ani_sidebar()
        self.ani_dash()

    def show_animation(self, containers: list, duration: int = 200) -> None:
        ## Make each container visible initially.
        for container in containers:
            container.setVisible(True)

        ## Create opacity effects for each container.
        opacity_effects = [
            QGraphicsOpacityEffect(container) for container in containers
        ]

        ## Create animations for each container's opacity effect.
        animations = [
            QPropertyAnimation(effect, b"opacity", parent=container)
            for effect, container in zip(opacity_effects, containers)
        ]

        ## Apply the opacity effects to the containers.
        for container, effect in zip(containers, opacity_effects):
            container.setGraphicsEffect(effect)

        ## Configure and start the opacity animations.
        for animation in animations:
            animation.setStartValue(0.0)
            animation.setEndValue(1.0)
            animation.setDuration(duration)
            animation.start()

    def dropdown_ani(self, layout, duration: int, height: int) -> QPropertyAnimation:
        animation = QPropertyAnimation(layout, b"maximumHeight")
        animation.setDuration(duration)
        animation.setStartValue(0)
        animation.setEndValue(height)
        animation.setEasingCurve(QEasingCurve.Type.InOutQuart)

        return animation
