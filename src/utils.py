import os
import sys


def list_folder_files(input_folder, extensions=[]):
    """
    List files of a folder with specific extensions.
    If extensions is empty, returns all files in the folder.
    """

    lower_extensions = [ext.lower() for ext in extensions] if extensions else []

    matching_files = []
    for file in os.listdir(input_folder):
        file_path = os.path.join(input_folder, file)
        if os.path.isfile(file_path):
            if not lower_extensions or file.lower().endswith(tuple(lower_extensions)):
                matching_files.append(file_path)

    return matching_files


def resource_path(relative_path):
    """
    Get the absolute path to a resource, works for dev and for PyInstaller.
    """

    if hasattr(sys, '_MEIPASS'):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)
