import tkinter as tk
from datetime import datetime
import keyboard

LOG_FILE = "notes.txt"

def save_note(note: str):
    if not note.strip():
        return
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{timestamp}: {note.strip()}\n")
    print(f"Saved note: {note[:40]}{'...' if len(note) > 40 else ' '}")

def open_note_window():
    root = tk.Tk()
    root.title("Quick Note")
    root.geometry("300x120")

    entry = tk.Entry(root, width=40)
    entry.pack(pady=20)
    entry.focus()

    def on_submit(event=None):
        save_note(entry.get())
        root.destroy()

        entry.bind("<Return>", on_submit)
        root.bind("<Escape>", lambda e: root.destroy())

        root.mainloop()

print("Keystroke Notes Collector running... Press Ctrl+Shift+N to add a note. Press Ctrl+C to stop.")

keyboard.add_hotkey("ctrl+shift+n", open_note_window)

try:
    keyboard.wait()
except:
    print("\nExiting Notes Collector.")
