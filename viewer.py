import tkinter as tk
from tkinter import filedialog, messagebox
import customtkinter
import os
import PIL as pillow
from PIL import Image

customtkinter.set_appearance_mode("dark")
customtkinter.set_default_color_theme("red.json")

def open_image():
	global all_images, file_path, parent_folder
	file_path = filedialog.askopenfilename(title="Select Image", filetype=(('PNG file', '*.png'), ('JPG file', '*.jpg'), ('All files', '*.*')))
	if file_path:
		parent_folder = os.path.dirname(file_path)
		all_files = os.listdir(parent_folder)
		all_images = []
		for file in all_files:
			if file.endswith('.png') or file.endswith('.jpg'):
				all_images.append(file)
		try:
			global image, working_image
			image = Image.open(file_path)
			working_image = image
			# Resize image for display
			display_image(working_image)
		except pillow.UnidentifiedImageError:
			messagebox.showerror("Open Error", "Error opening this file.")

def display_image(img):
	photo = customtkinter.CTkImage(img, size=(400,400))
	image_container.configure(image=photo)
	image_container.image = photo
	image_container.pack(padx=20, pady=20)

def previous_image():
	global file_path
	working_image_index = all_images.index(os.path.basename(file_path))
	if working_image_index > 0:
		working_image_index -= 1		
		file_path = f"{parent_folder}/{all_images[working_image_index]}"
		image = Image.open(file_path)
		working_image = image
		display_image(working_image)

def next_image():
	global file_path
	working_image_index = all_images.index(os.path.basename(file_path))
	if working_image_index < len(all_images)-1:
		working_image_index += 1
		file_path = f"{parent_folder}/{all_images[working_image_index]}"
		image = Image.open(file_path)
		working_image = image
		display_image(working_image)

def on_screen_resize():
	global screen_width, screen_height
	screen_width = root.winfo_width()
	screen_height = root.winfo_height()

root = customtkinter.CTk()
root.title("Image Viewer")
root.geometry("500x580")
root.resizable(True, True)
root.bind("<Configure>", lambda event:on_screen_resize())

screen_width = root.winfo_width()
screen_height = root.winfo_height()

# Draw the UI
# -----fonts-----
button_font = customtkinter.CTkFont(family="Trebuchet MS", size=20, weight="bold")
# -----container for the image container-----
main_frame = customtkinter.CTkFrame(root, width=0, height=0)
main_frame.pack()
# -----image container-----
image_container = customtkinter.CTkLabel(main_frame, text="")
# ------ buttons container-----
buttons_frame = customtkinter.CTkFrame(root, width=screen_width-50)
buttons_frame.pack(side="bottom", pady=10)
previous_image_button = customtkinter.CTkButton(buttons_frame, text="PREVIOUS", font=button_font, command=previous_image)
open_image_button = customtkinter.CTkButton(buttons_frame, text="OPEN", font=button_font, command=open_image)
next_image_button = customtkinter.CTkButton(buttons_frame, text="NEXT", font=button_font, command=next_image)

previous_image_button.grid(row=0, column=0, padx=10, pady=10)
open_image_button.grid(row=0, column=1, padx=10, pady=10)
next_image_button.grid(row=0, column=2, padx=10, pady=10)

root.mainloop()