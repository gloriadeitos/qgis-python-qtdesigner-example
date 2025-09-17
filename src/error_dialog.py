from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from PyQt5.QtCore import Qt

import utils


class ErrorDialog(QDialog):
    def __init__(self, error_message_text, error_messages, parent=None):
        super().__init__(parent)

        uic.loadUi(utils.resource_path('ui/error_dialog.ui'), self)
        self.setWindowFlags(Qt.Window | Qt.WindowCloseButtonHint)

        if parent:
            self.move(parent.geometry().center() - self.rect().center())

        self.lblTitle.setText(error_message_text)
        self.lstErrors.addItems(error_messages)
