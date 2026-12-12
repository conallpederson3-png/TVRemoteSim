from pathlib import Path
from PyQt6 import uic
from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt

from television import Television


class TVRemoteWindow(QWidget):
    """Provide a graphical interface for a television controller."""

    def __init__(self) -> None:
        """Load the GUI, create the television, and connect the buttons."""
        super().__init__()

        #Locate the Gui file
        ui_path = Path(__file__).resolve().parent / "tv_interface.ui"

        #Load the interface
        uic.loadUi(str(ui_path), self)

        #create a television object
        self.tv = Television()

        self.input_mode = ""
        self.entered_numbers = ""

        #connects the various buttons and is called when they are clicked
        self.powerButton.clicked.connect(self.toggle_power)

        self.channelUpButton.clicked.connect(self.channel_up)

        self.channelDownButton.clicked.connect(self.channel_down)

        self.volumeUpButton.clicked.connect(self.volume_up)

        self.volumeDownButton.clicked.connect(self.volume_down)

        self.muteButton.clicked.connect(self.toggle_mute)

        self.resetButton.clicked.connect(self.reset_tv)

        self.channelModeButton.clicked.connect(self.select_channel)

        self.volumeModeButton.clicked.connect(self.select_volume)

        self.enterButton.clicked.connect(self.enter_input)

        self.clearButton.clicked.connect(self.clear_input)

        self.number0Button.clicked.connect(self.number_0)
        self.number1Button.clicked.connect(self.number_1)
        self.number2Button.clicked.connect(self.number_2)
        self.number3Button.clicked.connect(self.number_3)
        self.number4Button.clicked.connect(self.number_4)
        self.number5Button.clicked.connect(self.number_5)
        self.number6Button.clicked.connect(self.number_6)
        self.number7Button.clicked.connect(self.number_7)
        self.number8Button.clicked.connect(self.number_8)
        self.number9Button.clicked.connect(self.number_9)

        #shows initial television settings
        self.update_display()


    def toggle_power(self) -> None:
        """Turn the television on and off."""
        self.tv.power()
        self.update_display()

    def channel_up(self) -> None:
        """Increase the channel by one."""
        self.tv.channel_up()
        self.update_display()

    def channel_down(self) -> None:
        """Decrease the channel by one."""
        self.tv.channel_down()
        self.update_display()

    def volume_up(self) -> None:
        """Increase the volume by one."""
        self.tv.volume_up()
        self.update_display()

    def volume_down(self) -> None:
        """Decrease the volume by one."""
        self.tv.volume_down()
        self.update_display()

    def toggle_mute(self) -> None:
        """Mute or unmute the television."""
        self.tv.mute()
        self.update_display()

    def reset_tv(self) -> None:
        """Reset the television to starting settings and clear entered numbers."""
        self.tv.reset()
        self.input_mode = ""
        self.entered_numbers = ""
        self.update_display()

    def select_channel(self) -> None:
        """Select channel input mode."""
        self.input_mode = "channel"
        self.entered_numbers = ""
        self.update_display()

    def select_volume(self) -> None:
        """Select volume input mode."""
        self.input_mode = "volume"
        self.entered_numbers = ""
        self.update_display()

    def number_0(self) -> None:
        """Enter the number zero."""
        self.add_number(0)
    def number_1(self) -> None:
        """Enter the number one."""
        self.add_number(1)
    def number_2(self) -> None:
        """Enter the number two."""
        self.add_number(2)
    def number_3(self) -> None:
        """Enter the number three."""
        self.add_number(3)
    def number_4(self) -> None:
        """Enter the number four."""
        self.add_number(4)
    def number_5(self) -> None:
        """Enter the number five."""
        self.add_number(5)
    def number_6(self) -> None:
        """Enter the number six."""
        self.add_number(6)
    def number_7(self) -> None:
        """Enter the number seven."""
        self.add_number(7)
    def number_8(self) -> None:
        """Enter the number eight."""
        self.add_number(8)
    def number_9(self) -> None:
        """Enter the number nine."""
        self.add_number(9)

    def add_number(self, number: int) -> None:
        """Add a digit to the current input."""
        if not self.tv.get_status():
            return

        if self.input_mode == "":
            return

        #ensures numbers only reach 3 digits at most
        if len(self.entered_numbers) < 3:
            self.entered_numbers += str(number)

        self.update_display()

    def enter_input(self) -> None:
        """Apply the selected channel or volume number."""
        if not self.tv.get_status():
            return

        if self.input_mode == "" or self.entered_numbers == "":
            return

        try:
            number = int(self.entered_numbers)

            if self.input_mode == "channel":
                self.tv.set_channel(number)

            elif self.input_mode == "volume":
                self.tv.set_volume(number)

            self.entered_numbers = ""
            self.update_display()

        except ValueError as error:
            self.entered_numbers = ""
            self.update_display()
            self.inputDisplayLabel.setText(f"Error: {error}")

    def clear_input(self) -> None:
        """Clear the input without changing the television."""
        self.entered_numbers = ""
        self.update_display()

    def update_channel_image(self) -> None:
        """Displays the image for the current channel."""
        if not self.tv.get_status():
            self.tvScreenLabel.clear()
            self.tvScreenLabel.setText("TV OFF")
            return

        channel = self.tv.get_channel()

        image_path = (Path(__file__).resolve().parent / "images for TVRemote" / f"channel{channel}.jpg")

        image = QPixmap(str(image_path))

        if image.isNull():
            self.tvScreenLabel.clear()
            self.tvScreenLabel.setText("Image not found")
            return

        image = image.scaled(self.tvScreenLabel.size(), Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)

        self.tvScreenLabel.setPixmap(image)


    #Updates the info shown on the GUI
    def update_display(self) -> None:
        """Update the television display with the current settings."""
        #Checks whether tv is on or off using getter method, then changes text
        if self.tv.get_status():
            self.powerStatusLabel.setText("Power: On")
        else:
            self.powerStatusLabel.setText("Power: Off")
        self.update_channel_image()

        self.channelLabel.setText(f'Channel: {self.tv.get_channel()}')

        self.volumeLabel.setText(f'Volume: {self.tv.get_volume()}%')

        # Update the mute status
        if self.tv.get_muted():
            self.muteStatusLabel.setText("Muted")
        else:
            self.muteStatusLabel.setText("Unmuted")

        # Keep the volume bar at the stored volume level
        self.volumeBar.setValue(self.tv.get_volume())

        if self.input_mode == "channel":
            self.inputModeLabel.setText("Input Mode: Channel")

        elif self.input_mode == "volume":
            self.inputModeLabel.setText("Input Mode: Volume")

        else:
            self.inputModeLabel.setText("Input Mode: None")

        self.inputDisplayLabel.setText(f'Input: {self.entered_numbers}')