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

from PySide6.QtCore import QObject, Qt
from PySide6.QtGui import QCursor
from PySide6.QtWidgets import QGridLayout, QHBoxLayout, QLabel, QPushButton

from .graphs import (
    DualAxePlotWidget,
    GpsPlotWidget,
    MonoAxePlotWidget,
    TripleAxePlotWidget,
)


class DashboardModel(QObject):
    def __init__(self, root) -> None:
        super().__init__(root)

        self.root = root
        self.ui = root.root.ui
        self.config = root.root.config
        self.logger = root.logger

        ## layouts for the widgets.
        self.button_container = self.ui.layout_buttonContainer
        self.big_label_container = self.ui.layout_BigTlmLabels
        self.primary_label_container = self.ui.layout_PrimaryTlmLabel
        self.secondary_label_container = self.ui.layout_SecondaryTlmLabelContainer
        self.graph_container_layout = self.root.graph_layout

        self.current_profile = None
        self.current_data = None

        self.max_cols = None
        self.pen_width = None
        self.data_points = None
        self.gps_data_points = None
        self.buttons_data = None
        self.states_data = None
        self.labels_data = None
        self.graphs_data = None
        self.buttons_data = None

        self.states_map = None
        self.filter_criteria_map = None
        self.labels_map = {}
        self.buttons_map = {}
        self.mono_axe_map = {}
        self.dual_axe_map = {}
        self.triple_axe_map = {}
        self.gps_axe_map = {}

        self.dashboard_file = "./src/config/public/visualization/dashboards.json"
        self.dashboard_folder = "./src/config/public/visualization/dashboards/"

        self.update_dashs()
        self.setup_current()

    ## Dashboards managers

    def setup_current(self) -> None:
        ## get current profile.
        self.current_profile = self.config.get_setting(
            "dashboard.visualization_dashboard"
        )

        ## get the profile data from current profile.
        profile = self.config.get(
            f"DASHBOARDS.{self.current_profile}", 2, no_except=True
        )

        ## If profile does not exit switch to the first one of the existents or exit with error.
        if not profile:
            dash_list = self.config.get("DASHBOARDS", 2)
            dash_list = list(dash_list.keys())
            print(dash_list)

            if len(dash_list) <= 0:
                print(dash_list)
                self.logger.error(
                    "No dashboard file, please create a dashboard and try again, use 'py ./wm.py dashboard fix' to reset the dashboards"
                )
                sys.exit()

            self.config.update_setting(
                "dashboard.visualization_dashboard", dash_list[0]
            )
            profile = dash_list[0]

            self.root.root.notifications.new(
                message=f"Dashboard '{self.current_profile}' Not Found, changed to '{dash_list[0]}'",
                level="W",
                duration="S",
            )

        ## get the data from profile file.
        data_file = os.path.join(self.dashboard_folder, profile)
        if not os.path.exists(data_file):
            self.logger.error(
                "Dashboard Data File Does Not Exists, use 'py ./wm.py dashboard fix' to reset the dashboards"
            )
            sys.exit()

        with open(data_file, "r", encoding="utf-8") as f:
            self.current_data = json.load(f)

        self.load_profile_data()
        self.load_display_blocks()

    def update_dashs(self) -> None:
        if os.path.exists(self.dashboard_file) and os.path.exists(
            self.dashboard_folder
        ):
            new_dashboards = {}
            for file_ in os.listdir(self.dashboard_folder):
                with open(os.path.join(self.dashboard_folder, file_), "r") as json_file:
                    data = json.load(json_file)
                    name = data.get("NAME")
                    if name:
                        new_dashboards[name] = file_

            with open(self.dashboard_file, "w") as f:
                json.dump({"DASHBOARDS": new_dashboards}, f, indent=2)
        else:
            self.logger.error(
                "No dashboard file or folder please create a dashboard and try again, use 'py ./wm.py dashboard fix'"
            )

    def switch_current(self) -> None:
        self.destroy_current()
        self.setup_current()

    ## Loaders

    def load_profile_data(self) -> None:
        self.max_cols = self.current_data["MAX_COLS"]
        self.pen_width = self.current_data["PEN_WIDTH"]
        self.data_points = self.current_data["DATA_POINTS"]
        self.gps_data_points = self.current_data["GPS_DATA_POINTS"]

        display_blocks = self.current_data["DISPLAY_BLOCKS"]
        self.states_map = display_blocks["STATES"]
        self.filter_criteria_map = display_blocks["FILTER_CRITERIA"]
        self.filter_ranges_map = display_blocks["STATES"]
        self.labels_data = display_blocks["LABELS"]
        self.buttons_data = display_blocks["BUTTONS"]
        self.graphs_data = display_blocks["GRAPHS"]

    def load_display_blocks(self) -> None:
        self.setup_graphs()
        try:
            self.setup_buttons()
            self.setup_labels()

        except Exception as e:
            self.logger.error(
                f"Error Loading The Dashboard '{self.current_profile}': ({e})"
            )
            sys.exit()

    ## Other

    def destroy_current(self) -> None:
        ## clear layouts
        self.clear_layout(self.button_container)
        self.clear_layout(self.big_label_container)
        self.clear_layout(self.primary_label_container)
        self.clear_layout(self.secondary_label_container)
        self.graph_container_layout.clear()

        ## restart variables.
        self.current_profile = None
        self.current_data = None
        self.max_cols = None
        self.pen_width = None
        self.data_points = None
        self.gps_data_points = None
        self.buttons_data = None
        self.states_data = None
        self.labels_data = None
        self.graphs_data = None
        self.buttons_data = None

        ## restart maps.

        self.states_map = None
        self.filter_criteria_map = None
        self.labels_map = {}
        self.buttons_map = {}
        self.mono_axe_map = {}
        self.dual_axe_map = {}
        self.triple_axe_map = {}
        self.gps_axe_map = {}

    ############################################################
    ## BUTTONS
    ############################################################
    def setup_buttons(self) -> None:
        amount = len(self.buttons_data)

        if amount > 0:
            rows = self.calculate_rows(amount)
            row, col = 0, 0

            for data in self.buttons_data:
                widget = self.button(data)

                self.button_container.addWidget(widget, row, col)

                row += 1
                if row >= rows:
                    row = 0
                    col += 1

    def button(self, data: dict) -> QPushButton:
        ## get properties from the data.
        name = data["name"]
        color = data["color"]
        payload = data["payload"]

        ## create button and connect it to send function.
        button_widget = QPushButton(parent=self.root.root, text=name)
        button_widget.clicked.connect(self.btn_click)

        ## customize style, and properties.
        button_widget.setObjectName(name.replace(" ", "_"))
        button_widget.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        button_widget.setMinimumHeight(30)
        button_widget.setMaximumHeight(30)
        button_widget.setStyleSheet(
            "QPushButton {"
            + f"""
                    background-color: #4D{color};
                    font: 500 9pt "Video Med";
                    border-radius: 4px;
                    border: 2px solid #{color};
                """
            "}"
            + """
                QPushButton:hover {"""
            + f"""
                    border: 2px solid #99{color};
                    background-color: #33{color};
                """
            "}"
            + """
                QPushButton:pressed {"""
            + f"""
                    border: 2px solid #E6{color};
                    background-color: #E6{color};
                """
            "}"
        )

        ## add the widget to the map and return it.
        self.buttons_map[button_widget] = payload
        return button_widget

    def btn_click(self, sender):
        button = self.sender()
        cmd = self.buttons_map[button]
        self.root.root.connectionModel.send_data(cmd)

    ############################################################
    ## LABELS
    ############################################################
    def setup_labels(self) -> None:
        ## Setup BFL labels.
        big = self.labels_data["big"]
        big_amount = len(big)

        if big_amount > 0:
            self.setup_label_kind(self.big_label_container, big, big_amount)

        ## Setup PRIMARY labels.
        primary = self.labels_data["primary"]
        primary_amount = len(primary)

        if primary_amount > 0:
            self.setup_label_kind(self.primary_label_container, primary, primary_amount)

        ## Setup SECONDARY labels.
        secondary = self.labels_data["secondary"]
        secondary_amount = len(secondary)

        if secondary_amount > 0:
            self.setup_label_kind(
                self.secondary_label_container, secondary, secondary_amount
            )

    def setup_label_kind(self, layout, data: dict, amount: int) -> None:
        rows = self.calculate_rows(amount)
        row, col = 0, 0

        for label_data in data:
            widget = self.label(label_data)

            layout.addLayout(widget, row, col)

            row += 1
            if row >= rows:
                row = 0
                col += 1

    def label(self, data: dict) -> QHBoxLayout:
        ## get properties from the data.
        name = data["name"][:10] + "..." if len(data["name"]) > 10 else data["name"]
        unit = data["unit"]
        # min_max = data.get("min_max_nomial")
        show_unit = unit

        ## Set the default value and unit based on unit type.
        if unit == "format_seconds":
            default_value = "00:00:00"
            unit_to_print = " "
            show_unit = False
        elif unit == "tlm_rate":
            unit_to_print = " ms"
            default_value = "N/A"
        elif unit == "sensor":
            unit_to_print = " "
            default_value = "N/A"
        else:
            unit_to_print = f"{unit}"
            default_value = "N/A"

        name_label = QLabel(f""" {name}<b>:</b>  """)

        ## Create the unit and telemetry labels.
        unit_label = QLabel(f" {unit_to_print}")
        tlm_label = QLabel(f"""<b>{default_value}</b>""")

        ## Create the layout and add the labels.
        group_layout = QHBoxLayout()
        group_layout.addWidget(name_label, alignment=Qt.AlignmentFlag.AlignLeft)
        group_layout.addStretch(1)
        group_layout.addWidget(tlm_label, alignment=Qt.AlignmentFlag.AlignRight)

        ## Add the unit label if it should be shown.
        if show_unit:
            group_layout.addWidget(unit_label, alignment=Qt.AlignmentFlag.AlignRight)

        group_layout.addSpacing(10)

        ## add the widget to the map and return it.
        self.labels_map[tlm_label] = (data["value_index_in_chain"], unit)
        return group_layout

    ############################################################
    ## GRAPHS
    ############################################################
    def setup_graphs(self) -> None:
        amount = len(self.graphs_data)

        if amount > 0:
            for data in self.graphs_data:
                widget = self.graph(data)
                row = data["row"]
                col = data["col"]
                widget.setContentsMargins(0, 0, 0, 0)
                self.graph_container_layout.addItem(widget, row, col)

    def graph(
        self, data: dict
    ) -> MonoAxePlotWidget | DualAxePlotWidget | TripleAxePlotWidget | GpsPlotWidget:
        ## using get instead of [] becouse it might not be in the file.
        axes = data.get("axes", 1)
        title = data.get("title", "Default Graph")
        unit = data.get("unit", "")
        unit = f" ({unit})" if unit else ""
        color1 = data.get("color_1", "9980FA")
        value_index = data.get("value_index_in_chain_1", 0)
        antialias = self.root.get_antialias()

        if axes == 1:
            graph_widget = MonoAxePlotWidget(
                title=f"{title}{unit}",
                name=title,
                color=color1,
                pen_width=self.pen_width,
                datapoints=self.data_points,
                antialias=antialias,
            )
            self.mono_axe_map[graph_widget] = value_index
            graph_widget.update(0.0)

        elif axes == 2:
            value_index_2 = data.get("value_index_in_chain_2", 0)

            graph_widget = DualAxePlotWidget(
                title=f"{title}{unit}",
                name1=data.get("name_1", "X"),
                name2=data.get("name_2", "Y"),
                color1=color1,
                color2=data.get("color_2", "A3CB38"),
                pen_width=self.pen_width,
                datapoints=self.data_points,
                antialias=antialias,
            )
            self.dual_axe_map[graph_widget] = (value_index, value_index_2)
            graph_widget.update(0.0, 0.0)

        elif axes == 3:
            value_index_2 = data.get("value_index_in_chain_2", 0)
            value_index_3 = data.get("value_index_in_chain_3", 0)

            graph_widget = TripleAxePlotWidget(
                title=f"{title}{unit}",
                name1=data.get("name_1", "X"),
                name2=data.get("name_2", "Y"),
                name3=data.get("name_3", "Z"),
                color1=color1,
                color2=data.get("color_2", "A3CB38"),
                color3=data.get("color_3", "F79F1F"),
                pen_width=self.pen_width,
                datapoints=self.data_points,
                antialias=antialias,
            )

            self.triple_axe_map[graph_widget] = (
                value_index,
                value_index_2,
                value_index_3,
            )

            graph_widget.update(0.0, 0.0, 0.0)

        elif axes.lower() == "gps":
            value_index_2 = data.get("value_index_in_chain_2", 0)
            graph_widget = GpsPlotWidget(
                title=f"{title}{unit}",
                color=color1,
                pen_width=self.pen_width,
                datapoints=self.gps_data_points,
                antialias=antialias,
            )
            self.gps_axe_map[graph_widget] = (value_index, value_index_2)
            graph_widget.update(0.0, 0.0)

        return graph_widget

    ############################################################
    ## MISC
    ############################################################
    # calculate the row amount for X columns
    def calculate_rows(self, amount: int) -> int:
        try:
            # calculate the maximum number of items per column based on 1.5 items per row.
            max_per_column = int(round(amount / 3.5))

            # ensure there's at least one item per column, even if the amount is small.
            # also, limit the number of columns to a maximum of 2.
            num_columns = min(
                (amount + max_per_column - 1) // max_per_column, self.max_cols
            )

            # calculate the number of rows based on the number of columns.
            num_rows = (amount + num_columns - 1) // num_columns

            # return the calculated number of rows.
            return num_rows

        except:
            return 1

    def clear_layout(self, layout) -> None:
        if isinstance(layout, QGridLayout):
            # Clear the layout's columns and rows
            for i in reversed(range(layout.columnCount())):
                layout.setColumnMinimumWidth(i, 0)
                layout.setColumnStretch(i, 0)

            for i in reversed(range(layout.rowCount())):
                layout.setRowMinimumHeight(i, 0)
                layout.setRowStretch(i, 0)

        while layout.count():
            item = layout.takeAt(0)
            widget = item.widget()

            if widget is not None:
                widget.deleteLater()
            else:
                sub_layout = item.layout()
                if sub_layout is not None:
                    self.clear_layout(sub_layout)
