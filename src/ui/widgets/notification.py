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
import re
from typing import Optional

from PySide6.QtCore import (
    QAbstractAnimation,
    QDateTime,
    QEvent,
    QPoint,
    QPropertyAnimation,
    Qt,
    QTimer,
    Signal,
)
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QFrame,
    QGraphicsOpacityEffect,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QProgressBar,
    QSizePolicy,
    QStyle,
    QToolButton,
)


class ProgressNotificationForm(QFrame):
    closed = Signal()
    started = Signal()

    def __init__(
        self,
        root,
        model,
        message: str,
        done_message: str,
    ):
        super().__init__(root)

        self.root = root
        self.done_message = done_message
        self.model = model

        self.right_margin = 10
        self.timer_interval = 5
        self.progress_flag = False

        ## Setup frame.
        self.parentRect = root.window().rect()
        self.setup_frame_and_animation()

        ## SetUp Notification information.
        self.setup_notification_properties(message)

        ## Raise the widget and adjust its size to the minimum.
        self.adjust_geo()

    ## Setups.

    def update_progress(self):
        value = self.progress.value()

        # Adjust timer interval based on progress bar value
        if value > 80:
            self.timer_interval += 10

        else:
            self.progress.setValue(value + 5)

        self.progress_timer.setInterval(self.timer_interval)

        # Increment progress bar value if less than 99
        if value < 99:
            self.progress.setValue(value + 1)

    def setup_frame_and_animation(self):
        ## Set up the frame with specified color and background.
        QGridLayout(self)
        self.setSizePolicy(QSizePolicy.Maximum, QSizePolicy.Maximum)
        self.setStyleSheet(
            f"""
            border-radius: 4px; 
            padding-left: 2px;
            padding-right: 2px;
            color: #aaaaaa;
            background-color: #252525;
            """
        )

        ## Set up the close timer.
        self.progress_timer = QTimer(timeout=self.update_progress)
        self.progress_timer.setInterval(self.timer_interval)

        ## Set up the opacity effect for show/fade animation.
        self.opacityEffect = QGraphicsOpacityEffect(opacity=0)
        self.setGraphicsEffect(self.opacityEffect)

        self.fade_ani = QPropertyAnimation(self.opacityEffect, b"opacity")
        self.parent().installEventFilter(self)

        self.fade_ani.setStartValue(0.0)
        self.fade_ani.setEndValue(1)
        self.fade_ani.setDuration(250)
        self.fade_ani.finished.connect(self.start_progress)

    def setup_notification_properties(self, message):
        ## Customize notification message label.
        self.message_label = QLabel(f"{message}")
        self.message_label.setStyleSheet(f"color: #aaaaaa; background-color: #252525;")
        self.message_label.setFont(QFont("Video Med", 10))
        self.message_label.setWordWrap(True)
        self.message_label.setFixedWidth(195)

        self.layout().addWidget(self.message_label, 0, 1)

        self.progress = QProgressBar()
        self.progress.setFixedHeight(4)
        self.progress.setMaximum(100)
        self.progress.setValue(0)
        self.progress.setStyleSheet(
            """QProgressBar {
                border-style: none;
                text-align: center;
                border-radius: 2px;
                color: transparent;
                }

                QProgressBar::chunk {
                border-radius: 2px;
                background-color: #9c95c3
                }"""
        )
        self.progress.setAlignment(Qt.AlignBottom)

        self.layout().addWidget(self.progress, 2, 0, 1, 3)

    def adjust_geo(self):
        # Adjust the notification's geometry.
        self.raise_()
        self.adjustSize()

        geo = self.geometry()
        geo.moveBottomRight(self.parentRect.bottomRight() + QPoint(-10, -10))
        self.setGeometry(geo)

    ## Utils.

    def start_progress(self):
        if self.fade_ani.direction() == QAbstractAnimation.Direction.Backward:
            self.hide()
            return

        if not self.progress_flag:
            self.progress_flag = True
            self.progress_timer.start()

    def display(self):
        # Display the notification with fade-in animation.
        self.show()
        self.started.emit()
        self.fade_ani.start()

    def end(self):
        # Set fade animation direction and start the animation.
        self.message_label.setText(self.done_message)
        self.fade_ani.setDirection(QAbstractAnimation.Direction.Backward)
        self.fade_ani.start()

    def hide(self):
        self.close()

    ## Events.

    def closeEvent(self, e):
        # Close the notification and emit closed signal.
        self.deleteLater()
        self.closed.emit()

    def eventFilter(self, source, e):
        # Handle resize event for the parent and adjust the notification accordingly.
        if source == self.parent() and e.type() == QEvent.Resize:
            parentRect = self.parent().rect()
            geo = self.geometry()
            geo.moveBottomRight(parentRect.bottomRight() + QPoint(-10, -10))
            self.setGeometry(geo)

        return super(ProgressNotificationForm, self).eventFilter(source, e)

    def resizeEvent(self, e):
        # Clear the mask on resize.
        super(ProgressNotificationForm, self).resizeEvent(e)
        self.clearMask()


class NotificationForm(QFrame):
    closed = Signal()

    def __init__(
        self,
        model,
        root,
        level: str,
        link: str | None,
        message: str,
        showing: bool,
        duration: int,
        timestamp: bool,
        background: str,
        permanent: bool,
        color: str = "303236",
        timestamp_msg: Optional[str] = None,
    ):
        super().__init__(root)

        self.root = root
        self.model = model
        self.permanent = permanent

        self.right_margin = 10
        self.bottom_margin = self.right_margin if not showing else 60

        ## Setup frame.
        self.parentRect = root.window().rect()
        self.setup_frame_and_animation(color, background, duration)

        ## SetUp Notification information.
        self.setup_notification_properties(
            link, color, background, timestamp, level, message, timestamp_msg
        )

        ## Raise the widget and adjust its size to the minimum.
        self.adjust_geo()

        ## Add To Recent Notifications.
        self.model.recent_notifications.add_item(background, message)

    ## Setups.

    def setup_frame_and_animation(self, color, background, duration):
        ## Set up the frame with specified color and background.
        QGridLayout(self)
        self.setSizePolicy(QSizePolicy.Maximum, QSizePolicy.Maximum)
        self.setStyleSheet(
            f"""
            border-radius: 4px; 
            padding-left: 2px;
            padding-right: 2px;
            color: #{color};
            background-color: #{background};
            """
        )

        ## Set up the close timer.
        self.fade_timer = QTimer(singleShot=True, timeout=self.fade)
        self.fade_timer.setInterval(duration)

        ## Set up the opacity effect for show/fade animation.
        self.opacityEffect = QGraphicsOpacityEffect(opacity=0)
        self.setGraphicsEffect(self.opacityEffect)

        self.fade_ani = QPropertyAnimation(self.opacityEffect, b"opacity")
        self.parent().installEventFilter(self)

        self.fade_ani.setStartValue(0.0)
        self.fade_ani.setEndValue(1)
        self.fade_ani.setDuration(250)
        if not self.permanent:
            self.fade_ani.finished.connect(self.hide)

    def setup_notification_properties(
        self, link, color, background, timestamp, level, message, timestamp_msg
    ):
        ## Customize notification message label.
        if link:
            message += f' <a style="color: #45aaf2" href="{link}">Here</a>'
            self.message_label.setOpenExternalLinks(True)

        pattern = f"\\[{level.upper()}\\]:\\s*"
        message = re.sub(pattern, "", message)
        self.message_label = QLabel(f"{message}")
        self.message_label.setStyleSheet(
            f"color: #{color}; background-color: #{background};"
        )
        self.message_label.setFont(QFont("Video Med", 10))
        self.message_label.setWordWrap(True)

        self.message_label.setFixedWidth(195)

        self.layout().addWidget(self.message_label, 0, 1)

        ## Set up close button.
        self.closeButton = QToolButton()
        self.closeButton.setIcon(
            self.style().standardIcon(QStyle.SP_TitleBarCloseButton)
        )

        self.closeButton.setAutoRaise(True)
        self.closeButton.setStyleSheet(f"background: transparent;")
        self.closeButton.clicked.connect(self.close)

        self.closeButton.setCursor(Qt.PointingHandCursor)

        self.layout().addWidget(self.closeButton, 0, 2)

        # Display timestamp if specified.
        if timestamp:
            time = QDateTime.currentDateTime()
            time = time.toString("<b>HH:mm:ss AP</b>")

            timestamp_string = f"{time} // <b>{level}</b>"
            if timestamp_msg:
                timestamp_string += f" // <b>{timestamp_msg}</b>"

            self.timestamp_label = QLabel(timestamp_string)

            self.timestamp_label.setStyleSheet(
                f"color: #{color}; background-color: #{background};"
            )
            self.timestamp_label.setFont(QFont("Video Med", 7))

            self.layout().addWidget(self.timestamp_label, 1, 1)

    def adjust_geo(self):
        # Adjust the notification's geometry.
        self.raise_()
        self.adjustSize()

        geo = self.geometry()
        geo.moveBottomRight(
            self.parentRect.bottomRight()
            + QPoint(-self.right_margin, -self.bottom_margin)
        )
        self.setGeometry(geo)

    ## Utils.

    def display(self):
        # Display the notification with fade-in animation.
        self.show()
        self.fade_timer.start()
        self.fade_ani.start()

    def fade(self):
        # Set fade animation direction and start the animation.
        if not self.permanent:
            self.fade_ani.setDirection(QAbstractAnimation.Direction.Backward)
            self.fade_ani.start()

    def pause_fade(self):
        # Pause the fade animation.
        self.fade_timer.stop()
        self.fade_ani.stop()
        if self.parent():
            self.opacityEffect.setOpacity(1.0)
        else:
            self.setWindowOpacity(1.0)

    def hide(self):
        # Hide the notification when fade-out animation is complete.
        if self.fade_ani.direction() == QAbstractAnimation.Direction.Backward:
            self.close()

    def moveup(self):
        # Move the notification up.
        try:
            self.bottom_margin = 60
            parentRect = self.parent().rect()
            geo = self.geometry()
            geo.moveBottomRight(
                parentRect.bottomRight()
                + QPoint(-self.right_margin, -self.bottom_margin)
            )
            self.setGeometry(geo)
        except:
            pass

    def movedown(self):
        # Move the notification down.
        try:
            self.bottom_margin = 10
            parentRect = self.parent().rect()
            geo = self.geometry()
            geo.moveBottomRight(
                parentRect.bottomRight()
                + QPoint(-self.right_margin, -self.bottom_margin)
            )
            self.setGeometry(geo)
        except:
            pass

    ## Events.

    def enterEvent(self, e):
        # Pause the timer when mouse enters.
        self.pause_fade()

    def leaveEvent(self, e):
        # Restore the fade timer when mouse leaves.
        self.fade_timer.start()

    def closeEvent(self, e):
        # Close the notification and emit closed signal.
        self.deleteLater()
        self.closed.emit()

    def eventFilter(self, source, e):
        # Handle resize event for the parent and adjust the notification accordingly.
        if source == self.parent() and e.type() == QEvent.Resize:
            self.fade_ani.stop()
            parentRect = self.parent().rect()
            geo = self.geometry()
            geo.moveBottomRight(
                parentRect.bottomRight()
                + QPoint(-self.right_margin, -self.bottom_margin)
            )
            self.setGeometry(geo)

            self.pause_fade()
            self.fade_timer.start()

        return super(NotificationForm, self).eventFilter(source, e)

    def resizeEvent(self, e):
        # Clear the mask on resize.
        super(NotificationForm, self).resizeEvent(e)
        self.clearMask()


class NotificationList(QFrame):
    closed = Signal()
    started = Signal()

    def __init__(self, root):
        super().__init__(root)
        QGridLayout(self)

        self.setSizePolicy(QSizePolicy.Maximum, QSizePolicy.Maximum)

        self.setStyleSheet(
            f"""
                border-radius: 4px; 
                padding-left: 2px;
                padding-right: 2px;
                color: #aaaaaa;
                background-color: #252525;
            """
        )

        ## Animation

        self.opacityEffect = QGraphicsOpacityEffect(opacity=0)
        self.setGraphicsEffect(self.opacityEffect)

        self.opacityAni = QPropertyAnimation(self.opacityEffect, b"opacity")
        self.closedOpacityAni = QPropertyAnimation(self.opacityEffect, b"opacity")
        self.parent().installEventFilter(self)

        self.opacityAni.setStartValue(0.0)
        self.opacityAni.setEndValue(1.0)
        self.opacityAni.setDuration(70)
        self.opacityAni.finished.connect(self.refresh)

        self.closedOpacityAni.setStartValue(1.0)
        self.closedOpacityAni.setEndValue(0.0)
        self.closedOpacityAni.setDuration(70)
        self.closedOpacityAni.finished.connect(self.close)

        self.timer = QTimer(self)
        self.timer.setInterval(1000)
        self.timer.timeout.connect(self.refresh)

        ## Other

        self.font = QFont("Video Med", 9)

        self.max_items_displayed = 8
        self.current_index = 0
        self.label_map = []
        self.root = root
        self.margin = 15

        label = QLabel("<b>Recent Notifications:</b>")
        label.setFont(QFont("Video Med", 10))

        self.QLayout = self.layout()
        self.QLayout.addWidget(label, 0, 0)

        ## Geometry

        self.corner = Qt.BottomRightCorner

        self.setFixedWidth(350)
        self.setMaximumHeight(400)
        self.raise_()
        self.adjustSize()

        root = root.window()
        parentRect = root.rect()

        geo = self.geometry()
        geo.moveBottomRight(parentRect.bottomRight() + QPoint(-self.margin, -70))

        self.setGeometry(geo)
        self.close()

    def add_item(self, color, msg):
        current_time = QDateTime.currentDateTime()

        # Create a new QFrame
        frame = QFrame(self)
        layout = QHBoxLayout(frame)
        label = QLabel()

        if len(msg) > 35:
            label.setToolTip(msg)
            msg = msg[:32] + "..."

        label.setText(f"<b></b><ins style='color: #303236'>{msg}</ins>")

        time_label = QLabel()
        time_label.setStyleSheet("color: #303236;")

        label.setFont(self.font)
        time_label.setFont(self.font)

        layout.addWidget(label)
        layout.addStretch(1)
        layout.addWidget(time_label)

        self.current_index += 1
        self.label_map.append((layout, time_label, current_time, frame))

        frame.setFixedHeight(30)

        frame.setStyleSheet(
            "QFrame{" + f"background-color: #{color};" + "border-radius: 4px;}"
        )

        frame.hide()
        # Add the frame to self.QLayout
        self.QLayout.addWidget(frame, self.current_index, 0)

        self.refresh()
        frame.show()

    def format_time(self, seconds):
        hours, remainder = divmod(seconds, 3600)
        minutes, seconds = divmod(remainder, 60)

        if hours > 0:
            return f"{int(hours)}h {int(minutes)}m"
        elif minutes > 0:
            return f"{int(minutes)}m {int(seconds)}s"
        else:
            return f"{int(seconds)}s"

    def refresh(self):
        current_time = QDateTime.currentDateTime()

        # Iterate over the label_map and update the time for each item
        for index, (layout, time_label, old_time, frame) in enumerate(self.label_map):
            time_difference = old_time.secsTo(current_time)
            time_str = self.format_time(time_difference)
            time_label.setText(time_str)

            """
            if time_difference < self.max_secs_on_display:
                time_str = self.format_time(time_difference)
                time_label.setText(time_str)

            else:
                layout, time_label, old_time, frame = self.label_map.pop(0)
                frame.hide()
                frame.deleteLater()
                layout.deleteLater()
            """

        while len(self.label_map) > self.max_items_displayed:
            layout, time_label, old_time, frame = self.label_map.pop(0)
            frame.hide()
            frame.deleteLater()
            layout.deleteLater()

        self.adjustSize()

        parent = self.root.window()
        parentRect = parent.rect()

        geo = self.geometry()
        geo.moveBottomRight(parentRect.bottomRight() + QPoint(-self.margin, -70))

        self.setGeometry(geo)

    def display(self, toggle):
        if toggle:
            self.show()
            self.opacityAni.start()
            self.timer.start()
            self.started.emit()

        else:
            self.timer.stop()
            self.closedOpacityAni.start()

    ## EVENTS.

    def closeEvent(self, e):
        self.closed.emit()

    def eventFilter(self, source, e):
        if source == self.parent() and e.type() == QEvent.Resize:
            self.opacityAni.stop()
            parentRect = self.parent().rect()
            geo = self.geometry()
            geo.moveBottomRight(parentRect.bottomRight() + QPoint(-self.margin, -70))
            self.setGeometry(geo)

        return super(NotificationList, self).eventFilter(source, e)

    def resizeEvent(self, e):
        super(NotificationList, self).resizeEvent(e)
        self.clearMask()
