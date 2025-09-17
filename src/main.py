import os
import sys
import traceback

from PyQt5.QtWidgets import QApplication, QMessageBox

from main_window import MainWindow


def handle_exception(exc_type, exc_value, exc_traceback):
    """
    Handle uncaught exceptions.
    """

    if issubclass(exc_type, KeyboardInterrupt):
        sys.__excepthook__(exc_type, exc_value, exc_traceback)
        return

    error_msg = "".join(traceback.format_exception(
        exc_type, exc_value, exc_traceback))

    QMessageBox.critical(
        None,
        "Unexpected Error",
        f"An unexpected error occurred:\n\n{error_msg}"
    )


def debugger_is_active():
    """
    Checks if the debugger is currently active
    """

    return hasattr(sys, 'gettrace') and sys.gettrace() is not None


if __name__ == '__main__':

    # set global exception handler
    if not debugger_is_active():
        sys.excepthook = handle_exception

    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec_())
