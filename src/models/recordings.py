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
import csv
import os

from PySide6.QtCore import QDateTime


class RecordingModel:
    def __init__(self, root) -> None:
        self.root = root
        self.logger = root.debug.setup_logger("recordings")

        self.recordings_enabled = False
        self.cloud_backup_enabled = self.root.config.get("HIDDEN.cloud_backup", 1)
        self.recordings_path = self.root.config.get_setting("data.recordings_path")

        self.recording_file = os.path.join(self.recordings_path, "default.csv")
        self.blackbox_file = os.path.join(self.recordings_path, "lastConnection.txt")

        os.makedirs(self.recordings_path, exist_ok=True)
        self.reset_blackbox()

        ## Set initial state of the cloud backup toggle button.
        self.root.ui.btn_toggleCloudBackup.setChecked(self.cloud_backup_enabled)

    ## New File

    def reset_blackbox(self) -> None:
        ## Reset content of the blackbox file.
        with open(self.blackbox_file, "w", encoding="utf-8"):
            pass

        self.logger.debug("BlackBox Reseted")

    def new_recording(self) -> None:
        mission = self.root.missionModel.current or "no_mission"
        mission_path = os.path.join(self.recordings_path, mission)
        os.makedirs(mission_path, exist_ok=True)

        current_datetime = QDateTime.currentDateTime()
        date = current_datetime.toString("dd.MM.yyyy")
        rec_id = 0
        file_name = f"{date}-{rec_id}"

        ## Generate a unique filename.
        while os.path.exists(os.path.join(mission_path, f"{file_name}.csv")):
            rec_id += 1
            file_name = f"{date}-{rec_id}"

        self.recording_file = os.path.join(mission_path, f"{file_name}.csv")

        self.logger.debug(f"New Recording: {self.recording_file}")

    ## Write Functions

    def write_blackbox(self, now: str, data: str) -> None:
        save_string = f"{now}/{data}"
        try:
            with open(self.blackbox_file, "a", encoding="utf-8") as blackbox_file:
                blackbox_file.write(save_string)
        except Exception as e:
            self.logger.error(f"Exception Writing To Last Connection File: {e}")

    def write_recording(self, now: str, data: list) -> None:
        if self.recordings_enabled:
            date, time = now.split(",")

            data.append(date)
            data.append(time)

            try:
                with open(
                    self.recording_file, "a", newline="", encoding="utf-8"
                ) as recording_file:
                    writer = csv.writer(recording_file, delimiter=",")
                    writer.writerow(data)

            except Exception as e:
                self.logger.error(f"Exception Writing To Recording File: {e}")

    ## Toggle Functions

    def toggle_cloud_backup(self) -> None:
        self.cloud_backup_enabled = not self.cloud_backup_enabled
        self.root.ui.btn_toggleCloudBackup.setChecked(self.cloud_backup_enabled)
        self.root.config.update("HIDDEN.cloud_backup", self.cloud_backup_enabled, 1)
        self.logger.debug(f"cloud backup enabled: {self.cloud_backup_enabled}")

    def toggle_recordings(self) -> None:
        self.recordings_enabled = not self.recordings_enabled

        if self.recordings_enabled:
            self.new_recording()
        else:
            if self.cloud_backup_enabled and self.root.cloudModel.logged_in:
                ## Upload file to cloud if cloud backup is enabled and user is logged in.
                self.root.cloudModel.upload_file(
                    self.recording_file, self.root.missionModel.current
                )

        # Enable/disable the cloud backup button based on recording status
        if self.root.cloudModel.logged_in:
            self.root.ui.btn_toggleCloudBackup.setEnabled(self.recordings_enabled)

        self.logger.debug(f"recordings enabled: {self.recordings_enabled}")
