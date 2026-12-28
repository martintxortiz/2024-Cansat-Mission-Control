"""
Waves Manager, makes life easier.
"""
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
import argparse
import json
import os
import subprocess
import sys

import argcomplete

UI_RESOURCES_DIR = "./src/ui/assets"
UI_FILES_DIR = "./src/ui/design/ui_files"
UI_SCRIPTS_DIR = "./src/ui/design/generated"
PYUIC5_COMMAND = "pyside6-uic"
PYRCC5_COMMAND = "pyside6-rcc"

DEFAULT_DASH = "./src/config/private/defaults/dashboard.json"
DEFAULT_MSN = "./src/config/private/defaults/mission.json"
DASHBOARD_FOLDER = "./src/config/public/visualization/dashboards"
DASHBOARD_FILE = "./src/config/public/visualization/dashboards.json"
CREDENTIALS_FILE = "./src/config/private/cloud/credentials.json"
SPACER = "-------------------------------------------"

HEADER = f"""#######################################################################################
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
#######################################################################################\n"""


def convert_ui():
    """
    Converts .ui files to .py files using pyuic5 command.
    Modifies generated .py files to fix import statements.
    Returns the total number of files converted.
    """
    total_files = 0
    ui_files = [file for file in os.listdir(UI_FILES_DIR) if file.endswith(".ui")]
    for ui_file in ui_files:
        ui_file_path = os.path.join(UI_FILES_DIR, ui_file)
        base_name = os.path.splitext(ui_file)[0]
        py_script_path = os.path.join(UI_SCRIPTS_DIR, f"{base_name}.py")

        command = f"{PYUIC5_COMMAND} {ui_file_path} -o {py_script_path}"
        os.system(command)

        modified_lines = []
        with open(py_script_path, "r") as py_file:
            for line in py_file:
                if "import src_rc" in line:
                    modified_lines.append(
                        line.replace("import src_rc", "from ..generated import src_rc")
                    )
                else:
                    modified_lines.append(line)

        with open(py_script_path, "w") as py_file:
            py_file.writelines(modified_lines)

        total_files += 1
    return total_files


def convert_qrc():
    """
    Converts .qrc files to _rc.py files using pyrcc5 command.
    """
    qrc_files = [file for file in os.listdir(UI_RESOURCES_DIR) if file.endswith(".qrc")]
    for qrc_file in qrc_files:
        ui_file_path = os.path.join(UI_RESOURCES_DIR, qrc_file)
        base_name = os.path.splitext(qrc_file)[0]
        py_script_path = os.path.join(UI_SCRIPTS_DIR, f"{base_name}_rc.py")

        command = f"{PYRCC5_COMMAND} {ui_file_path} -o {py_script_path}"
        os.system(command)


def dashboard_command(args):
    # TODO: export / import, get all the dashboards into one file
    if args.subcommand == "new":
        new_dashboard(args.name)

    elif args.subcommand == "edit":
        edit_dashboard(args.name)

    elif args.subcommand == "del":
        delete_dashboard(args.name)

    elif args.subcommand == "clone":
        clone_dashboard(args.dashboard, args.name)

    elif args.subcommand == "fix":
        fix_dashboards()

    elif args.subcommand == "list":
        list_dashboards()

    elif args.subcommand == "export":
        export_dashboards()

    elif args.subcommand == "import":
        import_dashboard(args.path)

    else:
        print("Invalid subcommand for 'dashboard'")


def export_dashboards():
    print(f"[  +  ] Exporting dashboards...")
    list_dashboards()

    file_data = {}
    files = [f for f in os.listdir(DASHBOARD_FOLDER) if f.endswith(".json")]

    # Process each JSON file
    for file_name in files:
        file_path = os.path.join(DASHBOARD_FOLDER, file_name)

        # Read the contents of the JSON file
        with open(file_path, "r") as file:
            contents = json.load(file)

        # Add file contents to the dictionary using the file name as key
        file_data[file_name] = contents

    # Save the file_data dictionary to the output JSON file
    os.makedirs("./exports", exist_ok=True)
    with open("./exports/dashboards_exported.json", "w") as output_file:
        json.dump(file_data, output_file, indent=2)

    print(f"[  +  ] Dashboards Exported Sucesfully !!")
    # Open the file explorer to the output JSON file's location
    explorer_cmd = (
        f'explorer /select,"{os.path.abspath("./exports/dashboards_exported.json")}"'
    )
    subprocess.run(explorer_cmd, shell=True)


def import_dashboard(path):
    print(f"[  +  ] Importing dashboards from '{path}'")
    print(f"[  +  ] Finded Dashboards in '{path}': \n")
    with open(path) as f:
        contents = json.loads(f.read())

    for i in contents:
        print(f"> {i}")

    print(SPACER)

    continue_ = input("[  ?  ] Continue with the import ? (Y/n)")

    if continue_.upper() != "N":
        print(f"[  +  ] Importing...")

        with open(path, "r") as input_file:
            file_data = json.load(input_file)

            for file_name, contents in file_data.items():
                print(f"[  +  ] Importing: {file_name}")
                # Create the file path in the output directory
                file_path = os.path.join(DASHBOARD_FOLDER, file_name)

                # Write the contents to the file
                with open(file_path, "w") as file:
                    json.dump(contents, file, indent=2)


def list_dashboards():
    dashboards = get_dashboards()
    print("[  +  ] List Of Dashboards:\n")
    for dash in dashboards:
        print(f"• {dash}")

    print(SPACER)


def update_dashs():
    new_dashboards = {
        json.load(open(os.path.join(DASHBOARD_FOLDER, file_), "r")).get("NAME"): file_
        for file_ in os.listdir(DASHBOARD_FOLDER)
        if json.load(open(os.path.join(DASHBOARD_FOLDER, file_), "r")).get("NAME")
    }

    with open(DASHBOARD_FILE, "w") as f:
        json.dump({"DASHBOARDS": new_dashboards}, f, indent=2)


def get_dashboards() -> list:
    update_dashs()
    with open(DASHBOARD_FILE) as f:
        contents = json.loads(f.read())

    return contents["DASHBOARDS"]


def clone_dashboard(from_, to_):
    print(f"[  +  ] Cloning dashboard '{from_}' to '{to_}'")
    dashboards = get_dashboards()
    from_path = dashboards.get(from_)

    if from_path:
        from_path = os.path.join(DASHBOARD_FOLDER, from_path)
        to_path = os.path.join(DASHBOARD_FOLDER, f"{to_}_dashboard.json")

        if os.path.exists(to_path):
            index = 0
            print(
                f"[  !  ] {os.path.basename(to_path)} already exists, finding available name..."
            )

            while os.path.exists(to_path):
                index += 1
                to_path = os.path.join(
                    DASHBOARD_FOLDER, f"{to_}({index})_dashboard.json"
                )

        print(f"[  +  ] File: '{os.path.basename(to_path)}'")
        print(f"[  +  ] Path: '{os.path.abspath(to_path)}'")
        print(SPACER)
        print(f"[  +  ] Setting '{from_}' Contents to '{to_}'...")

        # Read default contents from the other file
        with open(from_path, "r") as clone_file:
            default_contents = json.load(clone_file)

        # Update the NAME field with the provided name
        default_contents["NAME"] = to_

        # Write to the new JSON file
        with open(to_path, "w") as json_file:
            json.dump(default_contents, json_file, indent=2)

        print(f"[  +  ] '{from_}' cloned to '{to_}' successfully !!")
        edit_dashboard(to_)

    else:
        print(f"[  -  ] '{from_}' Dashboard not found !")


def delete_dashboard(name):
    dashboards = get_dashboards()
    path = dashboards.get(name)

    if path:
        path = os.path.join(DASHBOARD_FOLDER, path)
        sure = input(
            f"[  ?  ] Are you sure you want to PERMANENTLY DELETE '{name}' dashboard ? (Y/n) "
        )
        if sure.upper() != "N":
            print(f"[  +  ] Deleting '{name}' dashboard...")
            os.remove(path)
            print(f"[  +  ] '{name}' Sucesfully Deleted !")

    else:
        print(f"[  -  ] '{name}' Dashboard not found !")


def new_dashboard(name):
    print(f"[  +  ] Creating new dashboard: '{name}'")

    # Ensure the directory exists, create if not
    if not os.path.exists(DASHBOARD_FOLDER):
        print("[  !  ] Dashboard directory not found, creating a new one...")
        os.makedirs(DASHBOARD_FOLDER)

    # Define the file path
    file_path = os.path.join(DASHBOARD_FOLDER, f"{name}_dashboard.json")

    if os.path.exists(file_path):
        index = 0
        print(
            f"[  !  ] {os.path.basename(file_path)} already exists, finding available name..."
        )

        while os.path.exists(file_path):
            index += 1
            file_path = os.path.join(
                DASHBOARD_FOLDER, f"{name}({index})_dashboard.json"
            )

    print(f"[  +  ] File: '{os.path.basename(file_path)}'")
    print(f"[  +  ] Path: '{os.path.abspath(file_path)}'")
    print(SPACER)
    print(f"[  +  ] Setting Default Contents...")

    # Read default contents from the DEFAULT_DASH file
    with open(DEFAULT_DASH, "r") as default_file:
        default_contents = json.load(default_file)

    # Update the NAME field with the provided name
    default_contents["NAME"] = name

    # Write to the new JSON file
    with open(file_path, "w") as json_file:
        json.dump(default_contents, json_file, indent=2)

    print(f"[  +  ] '{name}' Dashboard created successfully !!")
    edit_dashboard(name)


def edit_dashboard(name):
    print(f"[  +  ] Editing '{name}'")
    dashboards = get_dashboards()
    path = dashboards.get(name)

    if path:
        path = os.path.join(DASHBOARD_FOLDER, path)
        # Open the file in the default text editor
        try:
            subprocess.run(["start", "", path], shell=True)
        except FileNotFoundError as e:
            raise Exception(f"[  -  ] Error: Default text editor not found: {e}")
        except Exception as e:
            raise Exception(f"[  -  ] Error: {e}")

    else:
        print(f"[  -  ] '{name}' Dashboard not found !")


def fix_dashboards():
    error = False
    print("[  +  ] checking dashboard folder...")
    if os.path.exists(DASHBOARD_FOLDER):
        print("[  +  ] dashboard folder FOUND !")

    else:
        error = True
        print("[  -  ] DASHBOARD folder NOT FOUND !")
        print("[  +  ] Creating DASHBOARD folder...")
        os.makedirs(DASHBOARD_FOLDER)

    print("[  +  ] checking dashboard file...")
    if os.path.exists(DASHBOARD_FILE):
        print("[  +  ] dashboard file FOUND !")

    else:
        error = True
        print("[  -  ] DASHBOARD file NOT FOUND !")
        print("[  +  ] Creating DASHBOARD file...")

        with open(DASHBOARD_FILE, "w") as f:
            f.write("""{"DASHBOARDS": {}}""")

        print("[  +  ] creating default dashboard...")
        new_dashboard("default")

    print("[  +  ] checking for dashboards...")
    dashboards = get_dashboards()

    if len(dashboards) == 0:
        error = True
        print("[  -  ] no dashboards where found...")
        print("[  +  ] creating default dashboard...")
        new_dashboard("default")

    else:
        print("[  +  ] dashboards where found")

    list_dashboards()

    if not error:
        print("[  +  ] everything lookin good")
        reset = input("[  ?  ] Do you want to reset the dashboards ? (y/N) ")

        if reset.upper() == "Y":
            for i in os.listdir(DASHBOARD_FOLDER):
                file_path = os.path.join(DASHBOARD_FOLDER, i)
                print(file_path)

                if os.path.isfile(file_path):
                    os.remove(file_path)
                elif os.path.isdir(file_path):
                    # If you want to remove directories as well, use os.rmdir(file_path)
                    pass

            with open(DASHBOARD_FILE, "w") as f:
                f.write("""{"DASHBOARDS": {}}""")

            new_dashboard("default")


def format_command(args):
    directory = args.dir
    process_directory(directory, args.action)


def add_header(file_path):
    """Adds the predefined header to a file."""
    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()

    with open(file_path, "w", encoding="utf-8") as file:
        file.write(HEADER + content)


def remove_header(file_path):
    """Removes the predefined header from a file."""
    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()
        new_content = content.replace(HEADER, "", 1)

    with open(file_path, "w", encoding="utf-8") as file:
        file.write(new_content)


def process_directory(directory, operation):
    """Processes all Python files in a directory."""
    for root, dirs, files in os.walk(directory):
        for _dir in dirs[:]:
            if _dir == "__pycache__":
                dir_path = os.path.join(root, _dir)
                delete_folder(dir_path)
                dirs.remove(_dir)
        for file in files:
            if file.startswith("token.json"):
                file_path = os.path.join(root, file)
                os.remove(file_path)

            if file.endswith(".py"):
                file_path = os.path.join(root, file)
                if operation == "add":
                    remove_header(file_path)
                    add_header(file_path)
                elif operation == "remove":
                    remove_header(file_path)


def delete_folder(folder_path):
    """Recursively deletes a folder and its contents."""
    for root, dirs, files in os.walk(folder_path, topdown=False):
        for file in files:
            file_path = os.path.join(root, file)
            os.remove(file_path)
        for _dir in dirs:
            dir_path = os.path.join(root, _dir)
            os.rmdir(dir_path)
    os.rmdir(folder_path)


def import_credentials(args):
    path = args.dir
    print(f"[  +  ] importing credentials from: '{path}'")

    if not os.path.exists(path):
        print(f"[  -  ] '{path}' not found !")
        sys.exit()

    with open(path, "r") as f:
        data = f.read()

    os.makedirs(os.path.dirname(CREDENTIALS_FILE), exist_ok=True)
    with open(CREDENTIALS_FILE, "w") as f:
        f.write(data)

    print(f"[  +  ] credentials sucesfully imported !")


def updateui_command(args):
    print("[  +  ] Converting UI files...")
    try:
        total_ui_files = convert_ui()
        print(f"[  +  ] Converted {total_ui_files} UI files.")
    except Exception as e:
        print("[  -  ] Error updating UI files")
        sys.exit(e)

    print(f"[  +  ] Converting QRC files...")
    try:
        convert_qrc()
        print("[  +  ] Converted QRC files.")
    except Exception as e:
        print("[  -  ] Error converting QRC files")
        sys.exit(e)


def setup_dashboard_command(subparsers):
    # Add dashboard command
    dashboard_parser = subparsers.add_parser("dashboard", help="dashboard manager")
    dashboard_subparsers = dashboard_parser.add_subparsers(
        title="Dashboard Commands", dest="subcommand"
    )
    dashboard_subparsers.required = True

    # Add new subcommand
    dashboard_subparsers.add_parser(
        "export", help="export all the dashboards to a single manageable file."
    )
    edit_parser = dashboard_subparsers.add_parser(
        "import", help="import dashboards from a single file."
    )
    edit_parser.add_argument("path", help="the path to the file.")

    dashboard_subparsers.add_parser("list", help="list dashboards dashboard")
    dashboard_subparsers.add_parser(
        "fix", help="fix/reset the dahsboards configurations and files"
    )

    edit_parser = dashboard_subparsers.add_parser(
        "edit", help="edit a existing dashboard"
    )
    edit_parser.add_argument("name", help="name of the dashboard")

    new_parser = dashboard_subparsers.add_parser("new", help="create a new dashboard")
    new_parser.add_argument("name", help="name of the new dashboard")

    del_parser = dashboard_subparsers.add_parser("del", help="delete a dashboard")
    del_parser.add_argument("name", help="name of the dashboard to dashboard")

    # Add clone subcommand
    clone_parser = dashboard_subparsers.add_parser("clone", help="clone a dashboard")
    clone_parser.add_argument("dashboard", help="name of the dashboard to clone")
    clone_parser.add_argument("name", help="name of the new cloned dashboard")

    dashboard_parser.set_defaults(func=dashboard_command)


def main():
    parser = argparse.ArgumentParser(description="Utility Manager For Waves")

    # Add commands
    subparsers = parser.add_subparsers(title="Commands", dest="command")
    subparsers.required = True

    setup_dashboard_command(subparsers)
    # Add format command
    format_parser = subparsers.add_parser(
        "format", help="format code, delete pycache, and add header."
    )

    format_parser.add_argument(
        "action", choices=["add", "remove"], help="add or remove"
    )
    format_parser.add_argument("dir", help="directory")
    format_parser.set_defaults(func=format_command)

    cloud_import_parser = subparsers.add_parser("cloud", help="Cloud managament.")
    cloud_import_parser.add_argument("import", help="action")
    cloud_import_parser.add_argument("dir", help="directory")
    cloud_import_parser.set_defaults(func=import_credentials)

    # Add updateui command
    updateui_parser = subparsers.add_parser(
        "updateui", help="Converts .ui files to .py files"
    )
    updateui_parser.set_defaults(func=updateui_command)

    # Enable tab completion
    argcomplete.autocomplete(parser)

    # Export import settings/missions
    # build
    # update from github
    # benchmarks

    # Parse the command-line arguments
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
