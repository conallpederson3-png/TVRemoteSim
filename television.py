class Television:
    """Represent a television with channel, volume, mute, and power controls."""
    MIN_VOLUME = 0
    MAX_VOLUME = 100
    MIN_CHANNEL = 0
    MAX_CHANNEL = 9

    def __init__(self):
        """Initialize the television with its default settings."""
        self.__status = False
        self.__muted = False
        self.__volume = self.MIN_VOLUME
        self.__channel = self.MIN_CHANNEL

    def power(self) -> None:
        """Turn the television on or off."""
        self.__status = not self.__status

    def mute(self):
        "Mute or unmute the television."
        if self.__status:
            self.__muted = not self.__muted

    def channel_up(self) -> None:
        """Increase the television channel by 1, wrapping back around at max."""
        if self.__status:
            if self.__channel == self.MAX_CHANNEL:
                self.__channel = self.MIN_CHANNEL

            else:
                self.__channel += 1

    def channel_down(self):
        """Decrease the television channel by 1, wrapping back around at minimum."""
        if self.__status:
            if self.__channel == self.MIN_CHANNEL:
                self.__channel = self.MAX_CHANNEL
            else:
                self.__channel -= 1

    def set_channel(self, channel: int) -> None:
        """Set the television to a selected channel."""
        if not self.__status:
            raise ValueError("The television must be on.")

        if not isinstance(channel, int) or isinstance(channel, bool):
            raise ValueError("Channel must be a whole number.")

        if self.MIN_CHANNEL <= channel <= self.MAX_CHANNEL:
            self.__channel = channel
        else:
            raise ValueError("Invalid channel number.")
        #WHEN A CHANNEL NUMBER IS ENTERED ON THE NUMBER PAD, IT SENDS THE NUMBER TO set_channel()

    def volume_up(self):
        """Increase the volume without going over the max."""
        if self.__status:
            if self.__muted:
                self.__muted = False

            if self.__volume < self.MAX_VOLUME:
                self.__volume += 1

    def volume_down(self) -> None:
        """Decrease the volume without going below the min."""
        if self.__status:
            if self.__muted:
                self.__muted = False

            if self.__volume > self.MIN_VOLUME:
                self.__volume -= 1

    def set_volume(self, volume: int) -> None:
        """Set the television to a selected volume."""
        if not self.__status:
            raise ValueError("The television must be on.")

        if not isinstance(volume, int) or isinstance(volume, bool):
            raise ValueError("Volume must be a whole number.")

        if self.MIN_VOLUME <= volume <= self.MAX_VOLUME:
            self.__volume = volume
            self.__muted = False

        else:
            raise ValueError("Volume must be between 0 and 100.")

    def reset(self) -> None:
        """Restore television to its original settings."""
        self.__status = False
        self.__channel = self.MIN_CHANNEL
        self.__volume = self.MIN_VOLUME
        self.__muted = False

    def get_status(self) -> bool:
        """Return True if the television is on, otherwise False."""
        return self.__status

    def get_channel(self) -> int:
        """Return the current television channel."""
        return self.__channel

    def get_volume(self) -> int:
        """Return the current television volume."""
        return self.__volume

    def get_muted(self) -> bool:
        """Return whether the television is muted."""
        return self.__muted



    def __str__(self):
        """Return the television's power, channel, and volume."""
        if self.__muted:
            displayed_volume = 0

        else:
            displayed_volume = self.__volume

        return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {displayed_volume}'
