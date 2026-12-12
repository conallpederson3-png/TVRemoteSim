import sys
from PyQt6.QtWidgets import QApplication
from tv_interface import TVRemoteWindow


def main() -> None:
    """Creates and runs the TV Remote Simulator."""
    app = QApplication(sys.argv)

    window = TVRemoteWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
