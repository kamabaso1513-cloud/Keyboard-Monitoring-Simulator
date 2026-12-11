
# Keyboard Monitoring Simulator

## Overview

The Keyboard Monitoring Simulator is a Python-based desktop application developed using PyQt5. It demonstrates how keyboard events can be detected and processed within a graphical user interface.

The application allows users to enter text into a designated input area while displaying information about the keyboard events detected.

## Features

- Captures keyboard events within the application's text input area.
- Displays the key code associated with each event.
- Displays the character entered when available.
- Identifies special key events.
- Provides a graphical interface with real-time monitoring results.

## Technologies Used

- Python
- PyQt5

## How It Works

The application uses a custom `QTextEdit` class that overrides the `keyPressEvent()` method.

When a key is pressed, the application retrieves the event's key code and associated text. A PyQt5 signal then sends this information to a separate monitoring display.

The original keyboard event is also passed to the parent class to preserve normal text-editing functionality.

## Scope and Limitations

This simulator only monitors keyboard events occurring inside its own text input area. It does not capture system-wide keyboard activity or monitor input from other applications.

## Running the Project

1. Install Python.
2. Install PyQt5:

   ```bash
   pip install PyQt5
   ```

3. Ensure `main.py` and `image.jpg` are in the same directory.
4. Run the application:

   ```bash
   python main.py
   ```

