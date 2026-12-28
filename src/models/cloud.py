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
import os
import time

import requests
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload, MediaIoBaseDownload
from PySide6.QtCore import QDateTime, QObject, QThread, Signal

from src.ui import Preference, ProgressNotificationForm

SCOPES = ["https://www.googleapis.com/auth/drive"]
CLIENT_TOKEN_PATH = "./src/config/public/cloud/token.json"
SERVER_CREDENTIALS_PATH = "./src/config/private/cloud/credentials.json"


class CloudModel(QObject):
    def __init__(self, root) -> None:
        super().__init__(root)
        self.root = root
        self.logger = root.debug.setup_logger("cloud-model")
        self.config = root.config

        self.credentials = None
        self.service = None
        self.no_internet_flag = False
        self.uploading = False
        self.cloud_sync = root.config.get_setting("google.cloud_sync")

        self.logged_in = False
        self.user_gmail = None
        self.binded_widget = None

        self.binded_notification = None

    def bind(self, widget: Preference) -> None:
        ## Bind the preference widget class to this class.

        self.logger.debug("Preference Widget binded_widget")
        self.binded_widget = widget
        self.account_exists()

    def account_exists(self) -> None:
        thread = AccountExistsThread(self)

        thread.no_internet.connect(self.handle_no_internt)
        thread.internet_reconnect.connect(self.handle_internet_reconnect)

        thread.start()

    ## Internet
    def handle_no_internt(self) -> None:
        if self.no_internet_flag == True:
            self.root.notifications.new(
                message="No internet connection available !",
                level="E",
                duration="L",
            )
        else:
            self.no_internet_flag = True

    def handle_internet_reconnect(self) -> None:
        self.no_internet_flag = False
        self.root.notifications.new(
            message="Reconnected to internet.",
            level="E",
            duration="M",
        )

    ## Auth
    def login(self) -> None:
        thread = LoginThread(self)
        # thread.notification.connect(self.info_notification)
        thread.finished.connect(self.account_exists)
        thread.start()

    def logout(self) -> None:
        if os.path.exists(CLIENT_TOKEN_PATH):
            os.remove(CLIENT_TOKEN_PATH)

        self.account_exists()

    ## Upload / Download / Compare
    def upload_file(
        self, path: str, parent=None, show_notification: bool = True
    ) -> None:
        thread = UploadFileThread(self, path, parent)
        thread.error.connect(self.error_notification)

        if show_notification:
            thread.started_upload.connect(self.start_progress)
            thread.done.connect(self.stop_progress)

        thread.start()

    def start_progress(self, msg: str) -> None:
        self.binded_notification = self.root.notifications.progress(
            message=f"Uploading Recording: '{msg}'", end_message=f"'{msg}' Uploaded !!"
        )

    def stop_progress(self) -> None:
        try:
            self.binded_notification.end()
        except Exception as exc:
            self.logger.error(f"failed to stop progress notification {exc}")

    def get_folder(
        self, name: str, is_main: bool = False, parent: str | None = None
    ) -> str | None:
        try:
            ## Folder Inside Of Main Folder.
            if not is_main:
                self.logger.debug(
                    f"GET -> '{name}' (parent: '{parent if parent else ''}')"
                )

                folder_id = self.get_folder(self.config.get("name"), is_main=True)

                if parent:
                    folder_id = self.get_folder(parent)

                query = f"name='{name}' and mimeType='application/vnd.google-apps.folder' and trashed=false and '{folder_id}' in parents"

            ## Main Folder.
            else:
                query = f"name='{name}' and mimeType='application/vnd.google-apps.folder' and trashed=false"

            response = (
                self.service.files()
                .list(
                    q=query,
                    spaces="drive",
                )
                .execute()
            )

            if not response["files"]:
                file_metadata = {
                    "name": f"{name}",
                    "mimeType": "application/vnd.google-apps.folder",
                    "parents": parent,
                }

                if not is_main:
                    file_metadata["parents"] = [folder_id]

                file_ = (
                    self.service.files()
                    .create(body=file_metadata, fields="id")
                    .execute()
                )

                folder_id = file_.get("id")
            else:
                folder_id = response["files"][0]["id"]

            return folder_id

        except HttpError as e:
            self.logger.error(f"HttpError: ({e.message}) - {e}")
            return "Error"

    ## Util
    def info_notification(self, msg: str) -> None:
        self.root.notifications.new(
            message=msg, level="I", duration="L", timestamp=False
        )

    def error_notification(self, msg: str) -> None:
        self.root.notifications.new(
            message=msg, level="E", duration="S", timestamp=True
        )

    def retrieve_account_data(self) -> str | None:
        self.logger.debug(f"GET -> Account Data")

        try:
            self.service = build("drive", "v3", credentials=self.credentials)
            about = self.service.about().get(fields="user(emailAddress)").execute()
            gmail_address = about["user"]["emailAddress"]
            self.logger.debug(f"GMAIL -> '{gmail_address}'")

            try:
                self.service = build("drive", "v3", credentials=self.credentials)
                about = self.service.about().get(fields="user(photoLink)").execute()
                photo_link = about["user"]["photoLink"]

                # download photo to profile.jpg
                response = requests.get(photo_link)
                if response.status_code == 200:
                    with open("./src/config/public/cloud/profile.jpg", "wb") as file:
                        file.write(response.content)
                else:
                    self.root.logger.error(
                        f"Error downloading profile picture. Status code: {response.status_code}"
                    )

                self.logger.debug(f"GET -> PROFILE PICTURE")

                return gmail_address

            except HttpError as exc:
                self.root.logger.error(f"Error Retrieveing Data: {exc}")

        except HttpError as exc:
            self.root.logger.error(f"Error Retrieveing Data: {exc}")


## Threads


class LoginThread(QThread):
    def __init__(self, root: CloudModel) -> None:
        super().__init__(root)
        self.root = root

    def run(self) -> None:
        self.root.logger.debug("Attempting Log In...")

        ## Create a flow from the client secrets file.
        flow = InstalledAppFlow.from_client_secrets_file(
            SERVER_CREDENTIALS_PATH, SCOPES
        )

        ## Run the local server for authentication.
        self.root.credentials = flow.run_local_server(
            port=0,
            timeout_seconds=60,
            authorization_prompt_message="",
            success_message="Successfully Logged In Into Waves, You can close this window",
        )

        json_creds = self.root.credentials.to_json()
        if len(json_creds) < 0:
            self.root.logger.error("LogIn Was Interrupted")
            return

        ## Save the credentials to the file.
        with open(CLIENT_TOKEN_PATH, "w") as token:
            token.write(json_creds)

        self.root.logger.debug("Successfully Logged In")


class AccountExistsThread(QThread):
    no_internet = Signal()
    notification = Signal(str)
    internet_reconnect = Signal()

    def __init__(self, root: CloudModel) -> None:
        super().__init__(root)
        self.root = root

    def run(self) -> None:
        try:
            if os.path.exists(CLIENT_TOKEN_PATH):
                self.root.logger.debug(f"Token File Finded")

                ## load credentials from token.
                self.root.credentials = Credentials.from_authorized_user_file(
                    CLIENT_TOKEN_PATH, SCOPES
                )

                ## handle invalid credentials.
                if not self.root.credentials.valid:
                    ## refresh credentials is conditions are met.
                    if (
                        self.root.credentials
                        and self.root.credentials.expired
                        and self.root.credentials._refresh_token
                    ):
                        self.root.logger.debug(f"Refreshing Account Token")
                        self.root.credentials.refresh(Request())

                        with open(CLIENT_TOKEN_PATH, "w") as token:
                            token.write(self.root.credentials.to_json())

                ## build service.
                self.root.service = build(
                    "drive", "v3", credentials=self.root.credentials
                )

                ## get / create folders.
                self.root.get_folder(self.root.config.get("name"), is_main=True)
                ## self.root.get_folder("synced")
                self.root.get_folder("recordings")

                ## get account information.
                self.root.user_gmail = self.root.retrieve_account_data()
                self.notification.emit(f"Logged In As: '{self.root.user_gmail}'")

                self.root.binded_widget.update_data(self.root.user_gmail)

                ## if no internet connection before.
                if self.root.no_internet_flag:
                    self.root.no_internet_flag = False
                    self.internet_reconnect.emit()

                self.root.logged_in = True

            else:
                self.root.logged_in = False

            # send logged state to the binded_widget preference
            self.root.binded_widget.logged_state(self.root.logged_in)
            self.root.logger.debug(f"Account Exists: {self.root.logged_in}")

        except Exception as exc:
            if "Unable to find the server" in str(exc):
                self.internet_error.emit()
                self.root.binded_widget.logged_state("NO_INTERNET")

            else:
                self.root.logger.error(f"Unknown Error Checking Account: '{exc}'")


## Upload / Download / Compare
class UploadFileThread(QThread):
    error = Signal(str)
    finished = Signal()

    started_upload = Signal(str)
    done = Signal()

    def __init__(self, root: CloudModel, path: str, file_parent: str) -> None:
        super().__init__(root)
        self.root = root
        self.path = path
        self.file_parent = "no_mission" if not file_parent else file_parent

    def run(self) -> None:
        ## if there is not an upoload.
        if not self.root.uploading:
            self.upload()

        ## if a file is already uploading.
        else:
            while self.root.uploading:
                time.sleep(0.5)

            try:
                self.upload()

            except:
                self.error.emit("Upload Overflow Error, too many files")

        self.finished.emit()

    def upload(self) -> None:
        self.root.uploading = True

        name = os.path.basename(self.path)
        self.started_upload.emit(name)

        if os.path.exists(self.path):
            upload_folder_id = self.root.get_folder(
                f"{self.file_parent}_backup", parent="recordings"
            )

            time = QDateTime.currentDateTime().toString("HH:mm:ss")
            file_metadata = {
                "name": f"{name}_{time}_backup",
                "parents": [upload_folder_id],
            }
            media = MediaFileUpload(f"{self.path}")
            self.root.service.files().create(
                body=file_metadata, media_body=media, fields="id"
            ).execute()

        self.root.uploading = False
        self.done.emit()


""" NOT USING THEM YET:
def get_file(self, name, root=None):
    try:
        self.logger.debug(f"Getting File: {name} with root: {root}")

        # Get the main folder ID
        main_folder_id = self.get_folder(self.config.get("name"), is_main=True)

        # If root is specified, get its ID
        if root:
            parent_folder_id = self.get_folder(root)
        else:
            parent_folder_id = main_folder_id

        # Build the query to find the file
        query = f"name='{name}' and mimeType='application/vnd.google-apps.document' and trashed=false and '{parent_folder_id}' in parents"

        # Execute the query
        response = (
            self.service.files()
            .list(
                q=query,
                spaces="drive",
                fields="files(id)",
            )
            .execute()
        )

        if not response["files"]:
            # If the file doesn't exist, create it
            file_metadata = {
                "name": name,
                "mimeType": "application/vnd.google-apps.document",
                "parents": [parent_folder_id],
            }

            file_ = (
                self.service.files().create(body=file_metadata, fields="id").execute()
            )

            file_id = file_.get("id")
        else:
            # If the file exists, get its ID
            file_id = response["files"][0]["id"]

    except HttpError as e:
        print(f"Error [{e}")
        # Handle the error as needed

    return file_id


def download_file(self, file_id, destination_path):
    try:
        self.logger.debug(f"Downloading File with ID: {file_id}")

        # Get the file
        file_ = self.service.files().get(fileId=file_id).execute()

        # Set up the download
        request = self.service.files().export_media(
            fileId=file_id,
            mimeType="text/plain",
        )

        fh = io.FileIO(destination_path, "wb")
        downloader = MediaIoBaseDownload(fh, request)

        # Download the file
        done = False
        while not done:
            status, done = downloader.next_chunk()
            self.logger.debug(f"Download {int(status.progress() * 100)}%.")

        self.logger.debug("Download Complete.")

    except Exception as e:
        print(f"Error: {e}")
        # Handle the error as needed


def get_file_content(self, file_id):
    try:
        self.logger.debug(f"Getting File Content with ID: {file_id}")

        # Get the file
        file_ = self.service.files().get(fileId=file_id).execute()

        # Set up the download
        request = self.service.files().export_media(
            fileId=file_id,
            mimeType="text/plain",
        )

        # Create an in-memory buffer to store the file content
        content_buffer = io.BytesIO()
        downloader = MediaIoBaseDownload(content_buffer, request)

        # Download the file content
        done = False
        while not done:
            status, done = downloader.next_chunk()

        # Reset the buffer position to the beginning
        content_buffer.seek(0)

        # Read the content from the buffer and return it as a string
        file_content = content_buffer.read().decode("utf-8-sig")

        self.logger.debug("File Content Retrieval Complete.")

        return file_content

    except Exception as e:
        print(f"Error: {e}")
        # Handle the error as needed
        return None  # Or raise an exception if appropriate
"""
