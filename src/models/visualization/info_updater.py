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
import time
from collections import deque
from typing import Deque, List

from PySide6.QtCore import QDateTime, QObject, QTimer

GRAPH_TYPES = {"mono": 1, "dual": 2, "triple": 3, "gps": 2}


class InfoUpdateModel(QObject):
    def __init__(self, root) -> None:
        super().__init__(root)

        self.root = root
        self.logger = root.logger
        self.config = root.root.config
        self.dashboards = root.dashboards

        ## debugging
        self.plotting_times: Deque = deque(maxlen=1000)
        self.plot_debug = True
        self.filter_times: Deque = deque(maxlen=100)

        ## Get Settings
        self.update_interval = self.config.get_setting("data.update_interval")
        self.data_stale_detect_time = self.config.get_setting(
            "data.data_stale_detect_time"
        )
        self.filter_enabled = self.config.get_setting("data.data_filter")
        self.filter_enabled = self.config.get_setting("data.data_filter")
        self.state_index = self.config.get_setting("packet.state_value_index")
        self.count_index = self.config.get_setting("packet.count_value_index")

        self.data_stale_flag = False
        self.label_index_error_flag = False
        self.index_error_flag = False
        self.filter_index_error_flag = False
        self.default_data_flag = False

        self.last_state = 80085
        self.time_delta = 0
        self.last_update_time = QDateTime.currentDateTime()
        self.value_chain: List[float | str] = ["default"]

        self.data_stale_timer = QTimer()
        self.data_stale_timer.setInterval(1000)
        self.data_stale_timer.timeout.connect(self.handle_data_stale)

        self.widget_update_timer = QTimer()
        self.widget_update_timer.setInterval(self.update_interval)
        self.widget_update_timer.timeout.connect(self.update_all_widgets)

    ## Update Chain
    def update_value_chain(self, new_values: list) -> None:
        now = QDateTime.currentDateTime()

        ## update last time to the current time, and calculate the time delta
        self.time_delta = self.last_update_time.msecsTo(now)
        self.last_update_time = now

        self.value_chain = new_values

        ## filter the data is filter is enabled
        if self.config.get_setting("data.data_filter"):
            try:
                self.handle_data_filtration()
            except Exception as e:
                self.logger.warning(f"Error filtering data: ({e})")
                return

    def update_all_widgets(self) -> None:
        if self.plot_debug:
            start_time = time.time()

        if self.value_chain == ["default"]:
            if not self.default_data_flag:
                self.default_data_flag = True
                self.root.set_state("WAITING FOR DATA...", "f7f1e3")
                self.last_update_time = QDateTime.currentDateTime()
            return

        try:
            self.update_graphs()
            self.update_labels()
            self.update_state()
            self.update_time_label()

        except ValueError as e:
            self.logger.error(f"Error updating All Values: value is out of index - {e}")

        except Exception as e:
            self.logger.error(f"Error Updating All Widgets: {e}")

        self.widget_update_timer.setInterval(
            self.config.get_setting("data.update_interval")
        )

        if self.plot_debug:
            plotting_time = (time.time() - start_time) * 1000
            self.plotting_times.append(plotting_time)
            print(
                f"\rPLOT TIME: {round(sum(self.plotting_times) / len(self.plotting_times), 2)} ms SAMPLES: {len(self.plotting_times)}/{self.plotting_times.maxlen}",
                end="",
                flush=True,
            )

        """
            if len(self.plotting_times) == self.plotting_times.maxlen:
                exit()
        """

    ############################################################
    ## HANDLERS
    ############################################################
    def handle_data_stale(self) -> None:
        current_time = QDateTime.currentDateTime()
        elapsed = self.last_update_time.msecsTo(current_time)
        seconds = elapsed / 1000

        if not self.value_chain == ["default"]:
            if seconds > self.data_stale_detect_time:
                if not self.data_stale_flag:
                    self.data_stale_flag = True

                    self.data_stale_timer.setInterval(50)
                    self.root.root.notifications.new(
                        message="Data Stale Activated",
                        level="W",
                        duration="S",
                    )
                    self.root.root.terminal.terminal_clearer.stop()

                self.root.set_state(f"DATA STALE [{seconds:.1f}s]", "f7f1e3")

            else:
                if self.data_stale_flag:
                    self.data_stale_flag = False
                    self.last_state = 80085

                    self.data_stale_timer.setInterval(1000)
                    self.root.root.terminal.terminal_clearer.start()

    def handle_data_filtration(self) -> None:
        filtered_values = []
        for i, old_value in enumerate(self.value_chain):
            old_value = float(old_value)
            if str(i) in self.dashboards.filter_criteria_map:
                min_val, max_val = self.dashboards.filter_criteria_map[str(i)]
                if old_value < min_val:
                    new_value = min_val

                elif old_value > max_val:
                    new_value = max_val

                else:
                    new_value = old_value

                filtered_values.append(new_value)

            else:
                if not self.filter_index_error_flag:
                    self.filter_index_error_flag = True
                    filtered_values.append(old_value)
                    self.root.root.notifications.new(
                        message=f"(INDEX: {i}) Data Filtration is activated but you are not providing values to filter.",
                        level="E",
                        duration="S",
                    )

        self.value_chain = filtered_values

    ############################################################
    ## GRAPHS
    ############################################################
    def update_graphs(self) -> None:
        try:
            ## Iterate over each graph type.
            for widget_type, num_values in GRAPH_TYPES.items():
                ## Get the corresponding map.
                widget_map = getattr(self.dashboards, f"{widget_type}_axe_map")

                ## Iterate over each graph and its value indices.
                for widget, value_indices in widget_map.items():
                    ## Ensure value_indices is iterable, if not, make it a tuple (gps graph map is different)
                    if not isinstance(value_indices, (list, tuple)):
                        value_indices = (value_indices,)

                    ## Get the required values from the value chain.
                    values = [self.value_chain[index] for index in value_indices]

                    widget.update(*values)

        except IndexError:
            if not self.index_error_flag:
                self.index_error_flag = True
                self.root.root.notifications.new(
                    message="(GRAPHS) Value Expected But Not <b>RECEIVED</b>, Check Dashboards.json",
                    level="E",
                    duration="M",
                )

    def clear_graphs(self) -> None:
        # Iterate over each widget type
        for widget_type in GRAPH_TYPES:
            # Get the corresponding map from the dashboard
            widget_map = getattr(self.dashboards, f"{widget_type}_axe_map")

            # Iterate over each widget in the map
            for widget in widget_map.keys():
                # Clear the widget
                widget.clear()

    def update_graphs_color(self, text) -> None:
        # Iterate over each widget type
        for widget_type in GRAPH_TYPES:
            # Get the corresponding map from the dashboard
            widget_map = getattr(self.dashboards, f"{widget_type}_axe_map")

            # Iterate over each widget in the map
            for widget in widget_map.keys():
                # Clear the widget
                widget.update_theme(text)

    ############################################################
    ## STATE & TIME LABEL
    ############################################################
    def update_state(self) -> None:
        try:
            current_state = int(self.value_chain[self.state_index])

            if current_state != self.last_state:
                self.last_state = current_state
                state_data = self.dashboards.states_map.get(f"{current_state}")

                if state_data == None:
                    self.last_state = 80085
                    self.root.set_state(f"NO STATE FOR: '{current_state}'", "b33939")
                    return

                name, color = state_data
                self.root.set_state(name, color)

        except IndexError:
            if not self.index_error_flag:
                self.index_error_flag = True
                self.root.root.notifications.new(
                    message="STATE value not in packet, check index",
                    level="E",
                    duration="M",
                )

        except Exception:
            self.last_state = 80085
            self.root.set_state(f"INVALID STATE: {current_state}", "b33939")

    ## time label
    def update_time_label(self):
        try:
            current_value = float(self.value_chain[self.count_index])

            if current_value == -0.0:
                current_value = abs(current_value)
                sign = "+"
            elif current_value < 0:
                current_value = abs(current_value)
                sign = "-"
            else:
                sign = "+"

            current_value = self.format_time_with_ms(current_value)

            self.root.ui.label_countdown.setText(f"T{sign} {current_value}")
        except IndexError:
            if not self.index_error_flag:
                self.index_error_flag = True
                self.root.root.notifications.new(
                    message="TIME LABEL value not in packet, check index",
                    level="E",
                    duration="M",
                )

    def clear_time_label(self):
        self.root.ui.label_countdown.setText(f"T- 00.00.00.0")

    ############################################################
    ## LABELS
    ############################################################
    def update_labels(self):
        try:
            for label, (value_index, unit) in self.dashboards.labels_map.items():
                ## Check for special cases like tlm_rate or convert to time.
                if unit != "tlm_rate":
                    value = float(self.value_chain[value_index])
                    if unit == "format_seconds":
                        value = self.format_time(value)

                    elif unit == "sensor":
                        value = (
                            "OFF"
                            if value == 0 or 0.0
                            else "ON"
                            if value == 1 or 1.0
                            else value
                        )

                    else:
                        value = round(value, 3)

                else:
                    value = self.time_delta

                # Set the label's text with the updated value_to_plot
                label.setText(f"<b>{value}</b>")

        except IndexError:
            if not self.index_error_flag:
                self.index_error_flag = True
                self.root.root.notifications.new(
                    message="(LABELS) Value Expected But Not <b>RECEIVED</b>, Check Dashboards.json",
                    level="E",
                    duration="M",
                )

    def clear_labels(self):
        for label, (_, unit) in self.dashboards.labels_map.items():
            if unit == "format_seconds":
                plot_value = "00:00:00"

            else:
                plot_value = "N/A"

            # set the label's text with the updated value_to_plot
            label.setText(f"<b>{plot_value}</b>")

    def format_time(self, time_in_seconds: int):
        # format the time in seconds to a human-readable time format (hh:mm:ss)
        hours, remainder = divmod(time_in_seconds, 3600)
        minutes, seconds = divmod(remainder, 60)
        return f"{hours:02.0f}:{minutes:02.0f}:{seconds:02.0f}"

    def format_time_with_ms(self, time_in_seconds: int):
        # format the time in seconds and milliseconds to a human-readable time format (hh:mm:ss.s)
        hours, remainder = divmod(time_in_seconds, 3600)
        minutes, seconds_with_ms = divmod(remainder, 60)
        seconds = int(seconds_with_ms)
        milliseconds = (
            int((seconds_with_ms - seconds) * 1000) // 100
        )  # Use integer division to get the first digit
        return f"{hours:02.0f}:{minutes:02.0f}:{seconds:02.0f}.{milliseconds:01d}"
