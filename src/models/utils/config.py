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
import json
import os
import sys
import tempfile
from typing import Any


class ConfigModel:
    def __init__(self, debug, verbose: bool = False) -> None:
        self.verbose = verbose

        self.paths = [
            "./src/config/private/app.json",
            "./src/config/public/settings.json",
            "./src/config/public/visualization/dashboards.json",
            "./src/config/public/missions.json",
            "./src/config/private/themes.json",
        ]
        self.preference_path = 1
        self.logger = debug.setup_logger("config-model")
        if self.verbose:
            self.logger.debug("[STARTING]: CONFIGURATION MODEL")

    def load_file(self, path):
        with open(path, encoding="utf-8") as f:
            if self.verbose:
                self.logger.debug(f"File Loaded: {path}")

            return json.load(f)

    def get(self, data_key: str, path_index: int = 0, no_except: bool = False) -> Any:
        # check if the path index exits
        if path_index >= len(self.paths):
            self.logger.error(f"[{path_index}] is not a valid path index")
            raise IndexError

        # load the path
        path = self.paths[path_index]
        path_data = self.load_file(path)

        # get the value from nested files
        keys = data_key.split(".")
        for key in keys:
            # if key does not exist
            if key not in path_data:
                if no_except:
                    return False
                else:
                    self.logger.error(f"[{data_key} ({key})] is not valid key")
                    raise KeyError

            path_data = path_data[key]

        if self.verbose:
            self.logger.debug(f"[Valure Retrieved]: {data_key}")

        return path_data

    def update(self, data_key: str, new_value: Any, path_index: int) -> None:
        # check if the path index exits
        if path_index >= len(self.paths):
            self.logger.error(f"[{path_index}] is not a valid path index")
            raise IndexError

        # load the path
        path = self.paths[path_index]
        path_data = self.load_file(path)
        current = path_data
        keys = data_key.split(".")
        for key in keys[:-1]:
            # if key does not exist
            if key not in current:
                self.logger.error(f"[{data_key} ({key})] is not valid key")
                raise KeyError

            current = current[key]

        current[keys[-1]] = new_value
        with open(path, "w", encoding="utf-8") as file:
            json.dump(path_data, file, indent=2)

        if self.verbose:
            self.logger.debug(f"[Valure Updated]: {data_key} -> {new_value}")

    ## PREFERENCES

    def get_setting(self, data_key: str) -> Any:
        path = self.paths[self.preference_path]
        path_data = self.load_file(path)
        keys = ("SETTINGS." + data_key + ".value").split(".")

        for key in keys:
            if key not in path_data:
                self.logger.error(f"[{data_key} ({key})] is not valid key")
                raise KeyError

            path_data = path_data[key]

        return path_data

    def update_setting(self, data_key: str, new_value: Any) -> None:
        path = self.paths[self.preference_path]
        path_data = self.load_file(path)
        current = path_data
        keys = ("SETTINGS." + data_key + ".value").split(".")

        for key in keys[:-1]:
            if key not in current:
                self.logger.error(f"[{data_key} ({key})] is not valid key")
                raise KeyError

            current = current[key]

        current[keys[-1]] = new_value
        with open(path, "w", encoding="utf-8") as file:
            json.dump(path_data, file, indent=2)

    ## MISC

    def get_json_from_file(self, data_key: str) -> Any:
        path = self.paths[self.preference_path]
        path_data = self.load_file(path)
        keys = ("SETTINGS." + data_key + ".value").split(".")

        for key in keys:
            if key not in path_data:
                self.logger.error(f"[{data_key} ({key})] is not valid key")
                raise KeyError

            path_data = path_data[key]

        try:
            with open(path_data, "r") as f:
                txt = f.read()
                json_txt = json.loads(txt)
                return json_txt

        except FileNotFoundError:
            self.logger.error(f"{path_data})] file does not exits")
            raise FileNotFoundError

        """
        except json.JSONDecodeError:
            self.logger.error(f"{path_data})] file not valid for json coversion")
            raise json.JSONDecodeError

        except Exception as e:
            raise e
        """

    def export_settings(self, to_temp: bool = False, return_raw: bool = False) -> Any:
        preferences = self.get("SETTINGS", 1)
        new_preferences = {}

        for c, category_data in preferences.items():
            for preference_key, preference_value in category_data.items():
                if preference_key == "link_google_account":
                    continue

                preference_name = preference_key
                preference_value = preference_value["value"]
                new_preferences[preference_name] = preference_value

        new_preferences["preferences_version"] = self.get("PREF_VERSION", 1)

        if return_raw:
            return json.dumps(new_preferences)

        else:
            if to_temp:
                _dir = tempfile.gettempdir()

            else:
                _dir = os.path.abspath("./exports/")

            os.makedirs(_dir, exist_ok=True)
            file_path = os.path.join(_dir, "exported_settings.json")

            with open(file_path, "w") as json_file:
                json.dump(new_preferences, json_file)

            self.logger.debug(f"Sucessfully exported preferences: '{file_path}'")
            return file_path

    def import_settings(self, path: str) -> None:
        pref_path = os.path.join(self.paths[self.preference_path])

        if os.path.exists(path):
            pref_data = self.load_file(pref_path)
            if "SETTINGS" in pref_data:
                preferences_data = pref_data["SETTINGS"]

                imported_data = self.load_file(path)

                for category in preferences_data:
                    category_data = preferences_data[category]
                    for key in category_data:
                        if key in imported_data:
                            category_data[key]["value"] = imported_data[key]

                with open(pref_path, "w") as f:
                    json.dump(pref_data, f, indent=4)
                self.logger.debug(f"Successfully imported settings: '{path}'")
            else:
                self.logger.error("settings.json file corrupted !")
                sys.exit()
        else:
            self.logger.error(f"path does not exist: {path}")
            raise FileNotFoundError

    def compare_settings(self, other_file: str) -> None:
        # Convert string representations to dictionaries
        path = self.export_settings()
        self_settings = json.load(path)
        other_settings = other_file

        # Compare the settings
        are_settings_equal = self_settings == other_settings

        # Print the result
        print(are_settings_equal)
