
# Keyboard Monitoring Simulator
# Author: Nkosazana Mabaso
# Copyright (c) 2026 Nkosazana Mabaso

import sys

from PyQt5.QtWidgets import (
    QApplication, QWidget, QTextEdit,
    QLabel, QPushButton, QVBoxLayout, QHBoxLayout
)
from PyQt5.QtCore import pyqtSignal, Qt
from PyQt5.QtGui import QFont, QPixmap


# Custom text editor for monitoring keyboard events
class MonitoredTextEdit(QTextEdit):

    keyDetected = pyqtSignal(str)

    def keyPressEvent(self, event):

        key = event.key()
        character = event.text()

        if character and character.isprintable():
            message = f"Character: {character} | Key code: {key}"
        else:
            message = f"Special key | Key code: {key}"

        self.keyDetected.emit(message)

        super().keyPressEvent(event)


# Create application
app = QApplication(sys.argv)
app.setFont(QFont("Times New Roman", 14))


# Main window
window = QWidget()
window.setWindowTitle("Keyboard Monitoring Simulator")
window.resize(1100, 700)
window.setMinimumSize(900, 600)


# Heading
heading = QLabel("KEYBOARD MONITORING SIMULATOR")
heading.setAlignment(Qt.AlignCenter)


# Text input section
input_label = QLabel("Enter your text:")

text_input = MonitoredTextEdit()
text_input.setPlaceholderText("Start typing here...")


# Monitoring section
monitor_label = QLabel("Keyboard Monitoring Results:")

monitor_output = QTextEdit()
monitor_output.setReadOnly(True)
monitor_output.setPlaceholderText(
    "Your keyboard events will appear here..."
)


# Clear button
clear_button = QPushButton("Clear")

def clear_fields():
    text_input.clear()
    monitor_output.clear()

clear_button.clicked.connect(clear_fields)


# Connect keyboard events to monitoring display
text_input.keyDetected.connect(monitor_output.append)


# Left side layout
left_layout = QVBoxLayout()

left_layout.addWidget(heading)
left_layout.addSpacing(15)
left_layout.addWidget(input_label)
left_layout.addWidget(text_input, 2)
left_layout.addWidget(monitor_label)
left_layout.addWidget(monitor_output, 3)
left_layout.addWidget(clear_button)


# Right side: image
image_label = QLabel()
image_label.setAlignment(Qt.AlignCenter)

picture = QPixmap("image.jpg")

if not picture.isNull():
    image_label.setPixmap(
        picture.scaled(
            400, 550,
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )
    )
else:
    image_label.setText("Image could not be loaded.")


right_layout = QVBoxLayout()
right_layout.addWidget(image_label)


# Combine left and right layouts
main_layout = QHBoxLayout()

main_layout.addLayout(left_layout, 3)
main_layout.addLayout(right_layout, 2)

window.setLayout(main_layout)


# Application styling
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
        padding: 5px;
    }

    QTextEdit {
        background-color: #10243B;
        color: #EAFBFF;
        border: 2px solid #20CFE0;
        border-radius: 8px;
        padding: 8px;
        selection-background-color: #20CFE0;
        selection-color: #081426;
    }

    QTextEdit:focus {
        border: 2px solid #8CFF70;
    }

    QPushButton {
        background-color: #20CFE0;
        color: #081426;
        border: none;
        border-radius: 7px;
        padding: 9px;
        font-weight: bold;
    }

    QPushButton:hover {
        background-color: #8CFF70;
    }

    QPushButton:pressed {
        background-color: #13A9B8;
    }
""")


# Display application
window.show()

sys.exit(app.exec_())


