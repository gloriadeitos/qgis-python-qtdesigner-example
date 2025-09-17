from PyQt5.QtWidgets import QWidget
from PyQt5.QtCore import Qt, QSettings
from PyQt5.QtGui import QIcon
from PyQt5 import uic

import utils


class MainWindow(QWidget):

    def __init__(self):
        """
        Main window initialization.
        """

        super().__init__()

        self._settings = QSettings("Company", "PyQt5App")

        uic.loadUi(utils.resource_path('ui/main_window.ui'), self)

        self.setWindowIcon(QIcon(utils.resource_path('resources/main.ico')))
        self.setWindowFlags(Qt.Window | Qt.WindowCloseButtonHint)

        self.setWindowTitle('PyQt5 Application')

        self._get_settings()

    def _save_settings(self):
        """
        Saves form settings.
        """

        print('save settings')

    def _get_settings(self):
        """
        Gets form settings.
        """

        print('get settings')
