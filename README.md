# Typing Speed Test

A simple desktop typing speed test built with Python and CustomTkinter.

## Features

- Practice typing with randomized sample sentences
- 60-second countdown timer
- Real-time accuracy feedback with colored text highlighting
- Final results screen showing:
  - Words Per Minute (WPM)
  - Accuracy percentage
  - Error count
- Easy restart and return to home screen

## Requirements

- Python 3.10+
- `customtkinter`
- `darkdetect`
- `packaging`

## Installation

1. Create and activate a Python virtual environment (recommended):

```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install the project dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application from the project directory:

```bash
python main.py
```

Then click **Start Test** to begin typing.

## Project Structure

- `main.py` - main application code
- `requirements.txt` - Python dependencies

## Notes

This project uses `customtkinter` for a modern dark-themed GUI experience. The sample sentences are currently hardcoded in `main.py`.
