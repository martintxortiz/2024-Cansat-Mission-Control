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

from src.ui import NotificationForm, NotificationList, ProgressNotificationForm

## Durations And Colors:
DURATIONS = {
    "S": 2200,
    "M": 3200,
    "L": 4200,
}

LEVELS = {
    "I": "A3CB38",  # info
    "W": "F79F1F",  # warning
    "E": "e66767",  # error
    "D": "34ace0",  # debug
    "S": "778ca3",  # system,
}

MSG_LEVELS = {
    "INFO": "A3CB38",  # info
    "WARNING": "F79F1F",  # warning
    "ERROR": "e66767",  # error
    "DEBUG": "34ace0",  # debug
}


class NotificationModel:
    def __init__(self, root) -> None:
        self.root = root

        self.logger = root.debug.setup_logger("notifications")

        self.index = 0
        self.privileged_index = 0

        self.queue: List[NotificationForm] = []
        self.privileged_queue: List[ProgressNotificationForm] = []

        self.showing = False
        self.current_showing: Optional[NotificationForm] = None

        self.recent_showing = False
        self.recent_notifications = NotificationList(self.root)

    ## Toggle Recent Notifications.
    def toggle_notification_list(self) -> None:
        self.recent_showing = not self.recent_showing
        self.recent_notifications.display(self.recent_showing)

        self.logger.debug(f"show recent notifications: {self.recent_showing}")

    ## Notification Creators.

    def new(
        self,
        message: str = "Default Notification Message",
        level: str = "I",
        duration: str = "S",
        timestamp: bool = True,
        link: Optional[str] = None,
    ) -> None:
        ## get properties.
        background = LEVELS[level]
        message = message.replace("\n", " ")

        if duration == "perma":
            permanent = True
            duration_converted = 100

        else:
            duration_converted = DURATIONS[duration]
            permanent = False

        ## create notification.
        notification = NotificationForm(
            root=self.root,
            model=self,
            link=link,
            level=level,
            message=message,
            permanent=permanent,
            duration=duration_converted,
            timestamp=timestamp,
            showing=self.showing,
            background=background,
        )

        ## add notification to queue
        self.queue.append(notification)
        if len(self.queue) == 1:
            self.index = 0
            self.current_showing = notification
            notification.display()

        if isinstance(self.current_showing, NotificationForm):
            QTimer.singleShot(450, self.next_queue)
        else:
            notification.closed.connect(self.next_queue)

        self.logger.debug(
            f"NEW: lvl: {level}, dur: {duration}, timeS: {timestamp}, link: {link}, msg: {message}"
        )

    def progress(
        self,
        message: str = "Default Progress Message",
        end_message: str = "Progress Ended",
    ) -> ProgressNotificationForm:
        message = message.replace("\n", " ")

        notification = ProgressNotificationForm(
            root=self.root, model=self, message=message, done_message=end_message
        )

        notification.started.connect(self.progress_started)
        notification.closed.connect(self.next_privileged_queue)

        self.privileged_queue.append(notification)

        if len(self.privileged_queue) == 1:
            notification.display()
            self.priviledged_index = 0

        self.logger.debug(f"PROGRESS: msg: {message}, done: {end_message}")

        return notification

    def msg(self, message: str = "Default Message", port: str = "N/A"):
        message = message.replace("\n", " ")

        for lvl, bg in MSG_LEVELS.items():
            if lvl.upper() in message.upper():
                level = lvl
                background = bg

        notification = NotificationForm(
            root=self.root,
            model=self,
            link=None,
            level=level,
            message=message,
            permanent=False,
            duration=2200,
            timestamp=True,
            timestamp_msg=port,
            showing=self.showing,
            background=background,
        )
        self.queue.append(notification)

        if len(self.queue) == 1:
            notification.display()
            self.current_showing = notification
            self.index = 0

        if isinstance(self.current_showing, NotificationForm):
            QTimer.singleShot(450, self.next_queue)
        else:
            notification.closed.connect(self.next_queue)

        self.logger.debug(f"MSG: msg: {message}")

    ## Queue Managers.

    def next_queue(self) -> None:
        try:
            ## move to the next item.
            self.index += 1

            ## Get the length of the queue.
            queue_len = len(self.queue)

            ## Check for remaining in the queue.
            if queue_len >= self.index + 1:
                ## Set the current showing item to the next item in the queue.
                self.current_showing = self.queue[self.index]

                ## If there is a currently showing item, move it up.
                if self.showing:
                    self.current_showing.moveup()

                ## Display the current showing item.
                self.current_showing.display()
            else:
                ## If no items are remaining, reset the queue.
                self.queue = []

        except Exception as e:
            self.logger.error(f"Error Processing Queue: {e}")

    def next_privileged_queue(self) -> None:
        try:
            ## move to the next item.
            self.privileged_index += 1

            ## Get the length of the privileged queue.
            queue_len = len(self.privileged_queue)

            ## Check for remaining in the privileged queue.
            if queue_len >= self.privileged_index + 1:
                ## Get the next item from the privileged queue.
                new = self.privileged_queue[self.privileged_index]

                ## Display the new item.
                new.display()
            else:
                print("hola")
                # If no items are remaining, reset the showing status and privileged queue.
                self.showing = False
                self.privileged_queue = []

                # Move down the currently showing item.
                if isinstance(self.current_showing, NotificationForm):
                    self.current_showing.movedown()

        except Exception as e:
            self.logger.error(f"Error Processing Privileged Queue: {e}")

    def progress_started(self) -> None:
        self.showing = True
        if isinstance(self.current_showing, NotificationForm):
            if self.current_showing:
                self.current_showing.moveup()
