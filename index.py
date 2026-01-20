import sys
import os
from PyQt5.QtWidgets import QApplication, QWidget, QMainWindow, QFileDialog, QSlider, QLabel
from PyQt5.QtMultimedia import QMediaContent, QMediaPlayer
from PyQt5.QtCore import QUrl, Qt
from PyQt5.QtGui import QIcon
from libs.widgets import VLayout, HLayout, IconButton, TextMessage


class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        try:
            self.setWindowTitle("Music Player")
            self.setWindowIcon(QIcon("icons/music_icon.png"))
            self.setFixedHeight(850)
            self.setFixedWidth(1000)

            self.player = QMediaPlayer()

            verticalLayout = VLayout([self.header(), self.footer()])

            verticalLayoutWindow = QWidget()
            verticalLayoutWindow.setLayout(verticalLayout)
            self.setCentralWidget(verticalLayoutWindow)
            self.setContentsMargins(0, 0, 0, 0)

            self.player.mediaStatusChanged.connect(self.changeStatus)
            self.player.positionChanged.connect(self.liveUpdateTime)
        except Exception as e:
            print(f"Error in __init__: {e}")

    # Media Status Change
    def changeStatus(self, status):
        try:
            if status == 6:
                duration = self.player.duration() / 1000
                self.slider.setMaximum(int(duration))
                totalMinutes = int(duration // 60)
                totalSeconds = int(duration % 60)
                self.duration.setText(f"{totalMinutes:02}:{totalSeconds:02}")
        except Exception as e:
            print(f"Error in changeStatus: {e}")

    # Live Update Time
    def liveUpdateTime(self, position):
        try:
            second = position / 1000
            self.slider.blockSignals(True)
            self.slider.setValue(int(second))
            self.slider.blockSignals(False)
            currentMinutes = int(second // 60)
            currentSeconds = int(second % 60)
            self.timeStamp.setText(f"{currentMinutes:02}:{currentSeconds:02}")

            if position == self.player.duration():
                self.playButton.setIcon(QIcon("icons/play.png"))
                self.slider.setValue(0)
                self.timeStamp.setText("00:00")
                self.title.setText("No Music Selected")
                print("Music ended")
        except Exception as e:
            print(f"Error in liveUpdateTime: {e}")

    # Header Section
    def header(self):
        try:
            widget = QWidget()
            widget.setFixedHeight(600)
            widget.setStyleSheet("background-color:white")
            self.uploadImage = QLabel(widget)
            self.uploadImage.setPixmap(QIcon("icons/music.png").pixmap(300, 300))
            self.uploadImage.move(350, 140)
            return widget
        except Exception as e:
            print(f"Error in header: {e}")

    # Footer Section
    def footer(self):
        try:
            widget = QWidget()
            widget.setFixedHeight(230)
            widget.setStyleSheet("background-color:#FF2E45")

            self.timeStamp = TextMessage("00:00", widget)
            self.timeStamp.move(30, 65)

            self.title = TextMessage("No Music Selected", widget, family="Arial", size=12)
            self.title.move(430, 65)

            self.duration = TextMessage("00:00", widget)
            self.duration.move(890, 65)

            self.volumeButton = IconButton(widget, 50, 50, "icons/volume.png")
            self.volumeButton.setStyleSheet("background-color:white;border-radius:25px")
            self.volumeButton.clicked.connect(self.handleVolume)

            self.backButton = IconButton(widget, 50, 50, "icons/backward.png")
            self.backButton.setStyleSheet("background-color:white;border-radius:25px")
            self.backButton.clicked.connect(self.backwardMusic)

            self.playButton = IconButton(widget, 80, 80, "icons/play.png")
            self.playButton.setStyleSheet("background-color:white;border-radius:25px")
            self.playButton.clicked.connect(self.toggleMusic)

            self.forwardButton = IconButton(widget, 50, 50, "icons/forward.png")
            self.forwardButton.setStyleSheet("background-color:white;border-radius:25px")
            self.forwardButton.clicked.connect(self.forwardMusic)

            self.stopButton = IconButton(widget, 50, 50, "icons/stop.png")
            self.stopButton.setStyleSheet("background-color:white;border-radius:25px")
            self.stopButton.clicked.connect(self.stopMedia)

            self.slider = QSlider(Qt.Horizontal)
            self.slider.valueChanged[int].connect(self.handleSlider)

            horizontal = HLayout(
                [
                    self.volumeButton,
                    self.backButton,
                    self.playButton,
                    self.forwardButton,
                    self.stopButton,
                ]
            )

            layout = VLayout([self.slider])
            layout.addLayout(horizontal)
            widget.setLayout(layout)
            return widget
        except Exception as e:
            print(f"Error in footer: {e}")

    # Upload Music Function
    def upload(self):
        try:
            print("Select audio file")
            path = QFileDialog.getOpenFileName(
                self, "Choose audio file", "", "Audio File(*.mp3 *.wav *.ogg)"
            )
            fileLocation = path[0]
            content = QMediaContent(QUrl.fromLocalFile(fileLocation))
            self.player.setMedia(content)
            self.player.play()
            self.baseName = os.path.basename(fileLocation)
            self.title.setText(self.baseName)
            if self.player.state() == QMediaPlayer.PlayingState:
                self.playButton.setIcon(QIcon("icons/pause.png"))
        except Exception as e:
            print(f"Error in upload: {e}")

    # Music Play and Pause Function
    def toggleMusic(self):
        try:
            if self.player.state() == 0:
                print("No media available")
                self.upload()
                return False

            if self.player.state() == QMediaPlayer.PlayingState:
                self.player.pause()
                self.playButton.setIcon(QIcon("icons/play.png"))

            elif self.player.state() == QMediaPlayer.PausedState:
                self.player.play()
                self.playButton.setIcon(QIcon("icons/pause.png"))

            else:
                print("Something went wrong")
        except Exception as e:
            print(f"Error in toggleMusic: {e}")

    # Stop Music
    def stopMedia(self):
        try:
            self.player.pause()
            self.playButton.setIcon(QIcon("icons/play.png"))
        except Exception as e:
            print(f"Error in stopMedia: {e}")

    # Volume Control Function
    def handleVolume(self):
        try:
            if self.player.isMuted():
                self.player.setMuted(False)
                self.volumeButton.setIcon(QIcon("icons/volume.png"))
            else:
                self.player.setMuted(True)
                self.volumeButton.setIcon(QIcon("icons/mute.png"))
        except Exception as e:
            print(f"Error in handleVolume: {e}")

    # Backward Music
    def backwardMusic(self):
        try:
            if self.player.state() == 0:
                print("No media available")
                return False
            currentTime = max(self.player.position() - 5000, 0)
            self.player.setPosition(currentTime)
        except Exception as e:
            print(f"Error in backwardMusic: {e}")

    # Forward Music
    def forwardMusic(self):
        try:
            if self.player.state() == 0:
                print("No media available")
                return False
            currentTime = self.player.position() + 5000
            self.player.setPosition(currentTime)
        except Exception as e:
            print(f"Error in forwardMusic: {e}")

    # Handle Slider
    def handleSlider(self, val):
        try:
            self.player.setPosition(val * 1000)
        except Exception as e:
            print(f"Error in handleSlider: {e}")


# Create Window
if __name__ == "__main__":
    try:
        app = QApplication(sys.argv)
        win = Window()
        win.show()
        sys.exit(app.exec())
    except Exception as e:
        print(f"Error in main: {e}")
