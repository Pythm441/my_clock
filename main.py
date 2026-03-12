import datetime as dt
import time as t
import readchar
import sys
import threading


running = True
paused = False

def listen_keys():
    global running, paused
    while running:
        key = readchar.readkey()  # Waits for a single keypress
        if key == "q":
            running = False  # Quit
        elif key == "p":
            paused = not paused  # Toggle pause
threading.Thread(target=listen_keys, daemon=True).start()






while running:
     if not paused:
        current_time = dt.datetime.now().strftime("%H:%M:%S")
        print(f"\r{current_time}", end="", flush=True)
        t.sleep(1)

print("\nQuitting.....")

