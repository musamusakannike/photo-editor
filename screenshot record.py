import tkinter as tk
from tkinter import messagebox
import cv2
import pyautogui
from threading import Thread
from datetime import datetime

class ScreenApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Screen Recorder and Screenshot App")
        self.master.geometry("400x200")

        # Buttons
        self.screenshot_button = tk.Button(self.master, text="Take Screenshot", command=self.take_screenshot)
        self.screenshot_button.pack(pady=10)

        self.record_button = tk.Button(self.master, text="Start Recording", command=self.start_recording)
        self.record_button.pack(pady=10)

        self.stop_button = tk.Button(self.master, text="Stop Recording", command=self.stop_recording, state=tk.DISABLED)
        self.stop_button.pack(pady=10)

    def take_screenshot(self):
        # Get the current timestamp for the filename
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        file_name = f"screenshot_{timestamp}.png"

        # Take a screenshot
        screenshot = pyautogui.screenshot()

        # Save the screenshot
        screenshot.save(file_name)

        messagebox.showinfo("Screenshot", f"Screenshot saved as {file_name}")

    def start_recording(self):
        self.record_button.config(state=tk.DISABLED)
        self.stop_button.config(state=tk.NORMAL)

        # Specify the codec and create a VideoWriter object
        codec = cv2.VideoWriter_fourcc(*"XVID")
        self.output = cv2.VideoWriter("screen_record.avi", codec, 10.0, pyautogui.size())

        # Start the recording thread
        self.recording_thread = Thread(target=self.record_screen)
        self.recording_thread.start()

    def stop_recording(self):
        self.record_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.DISABLED)

        # Stop the recording thread
        self.recording = False
        self.recording_thread.join()

        # Release the VideoWriter
        self.output.release()

        tk.messagebox.showinfo("Recording", "Screen recording stopped. Video saved as screen_record.avi")

    def record_screen(self):
        self.recording = True
        while self.recording:
            # Capture the screen image
            img = pyautogui.screenshot()

            # Convert the image to a format suitable for OpenCV
            frame = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)

            # Write the frame to the video file
            self.output.write(frame)

    def on_close(self):
        # Stop the recording thread before closing the app
        if hasattr(self, "recording_thread"):
            self.recording = False
            self.recording_thread.join()

        self.master.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = ScreenApp(root)
    root.protocol("WM_DELETE_WINDOW", app.on_close)
    root.mainloop()
