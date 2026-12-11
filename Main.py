
import sys

from PyQt5.QtWidgets import (
    QApplication, QWidget, QTextEdit,
    QLabel, QVBoxLayout, QHBoxLayout
)
from PyQt5.QtCore import pyqtSignal, Qt
from PyQt5.QtGui import QFont, QPixmap


class MonitoredTextEdit(QTextEdit):

    keyDetected = pyqtSignal(str)

    def keyPressEvent(self, event):
        key = event.key()
        character = event.text()

        if character:
            message = f"Key code: {key} | Character: {character}"
        else:
            message = f"Special key detected | Key code: {key}"

        self.keyDetected.emit(message)

        super().keyPressEvent(event)


app = QApplication(sys.argv)
app.setFont(QFont("Times New Roman", 14))


# Main window
window = QWidget()
window.setWindowTitle("Keyboard Monitoring Simulator")
window.resize(1100, 700)


# Keyboard simulator
heading = QLabel("KEYBOARD MONITORING SIMULATOR")

input_label = QLabel("Enter your text:")
text_input = MonitoredTextEdit()
text_input.setPlaceholderText("Start typing here...")

monitor_label = QLabel("Keyboard Monitoring Results:")
monitor_output = QTextEdit()
monitor_output.setReadOnly(True)

text_input.keyDetected.connect(monitor_output.append)


# Left layout
left_layout = QVBoxLayout()
left_layout.addWidget(heading)
left_layout.addWidget(input_label)
left_layout.addWidget(text_input)
left_layout.addWidget(monitor_label)
left_layout.addWidget(monitor_output)


# Right layout: image
image_label = QLabel()
image_label.setAlignment(Qt.AlignCenter)

picture = QPixmap("image.jpg")

image_label.setPixmap(
    picture.scaled(
        400, 550,
        Qt.KeepAspectRatio,
        Qt.SmoothTransformation
    )
)

right_layout = QVBoxLayout()
right_layout.addWidget(image_label)


# Combine layouts
main_layout = QHBoxLayout()
main_layout.addLayout(left_layout, 3)
main_layout.addLayout(right_layout, 2)

window.setLayout(main_layout)


# Colours and appearance
window.setStyleSheet("""
    QWidget {
        background-color: #081426;
        color: #EAFBFF;
        font-family: "Times New Roman";
        font-size: 14pt;
    }

    QLabel {
        color: #8CFF70;
        font-weight: bold;
    }

    QTextEdit {
        background-color: #10243B;
        color: #EAFBFF;
        border: 2px solid #20CFE0;
        border-radius: 8px;
        padding: 8px;
    }
""")


window.show()
sys.exit(app.exec_())

