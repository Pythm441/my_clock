# CLI Clock Project

This project is a simple **command-line clock** built in Python. It updates the current time in the terminal in real time and responds to key presses for interactive control.

---

## Features

- Displays the current time (and optionally date) in the terminal.  
- Interactive key controls:
  - `q` → Quit the clock  
  - `p` → Pause/resume the clock  
- Demonstrates **listening to key input** using `readchar`.  
- Uses **threads** to run the clock and key listener simultaneously.  
- Applies the **`datetime` module** to retrieve and format time and date information.  

---

## Installation

1. Clone the repository or download the project.  
2. Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows