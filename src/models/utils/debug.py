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
import logging


class DebugModel:
    def __init__(self, enabled: bool) -> None:
        self.enabled = enabled

        ## Disable anoying google loggin.
        logging.getLogger("requests_oauthlib.oauth2_session").setLevel(logging.WARNING)
        logging.getLogger("urllib3.connectionpool").setLevel(logging.WARNING)
        logging.getLogger("google_auth_oauthlib.flow").setLevel(logging.WARNING)
        logging.getLogger("googleapiclient").setLevel(logging.WARNING)

        ## Setup Logger.
        self.setup_logs()

        self.logger = logging.getLogger("waves")
        self.logger.debug("Started in DEBUG mode")

    def setup_logs(self) -> None:
        # Define the log message format and different log level formats
        FMT = "{asctime} {name}: \33[1m{message}"
        FORMATS = {
            logging.DEBUG: f"\33[1m\33[34m(D)\33[0m \33[34m{FMT}\33[0m",
            logging.INFO: f"\33[1m\33[32m(I)\33[0m \33[32m{FMT}\33[0m",
            logging.WARNING: f"\33[1m\33[33m(W)\33[0m \33[1m\33[33m{FMT}\33[0m",
            logging.ERROR: f"\33[1m\33[31;1m(E)\33[0m \33[1m\33[31m{FMT}\33[0m",
            logging.CRITICAL: f"\33[1m\33[31;1m(C)\33[0m \33[1m\33[31;1m{FMT}\33[0m",
        }

        # Custom formatter for logging
        class CustomFormatter(logging.Formatter):
            def format(self, record):
                log_fmt = FORMATS.get(record.levelno, f"{FMT}")
                formatter = logging.Formatter(log_fmt, style="{")
                return formatter.format(record)

        # Create a logging handler and set the custom formatter
        handler = logging.StreamHandler()
        handler.setFormatter(CustomFormatter())

        # Determine the log level based on the 'debug' attribute and configure the root logger
        level = logging.DEBUG if self.enabled else logging.INFO
        logging.basicConfig(level=level, handlers=[handler])

    def setup_logger(self, name: str) -> logging.Logger:
        return logging.getLogger(f"waves.{name}")
