import tkinter as tk
from tkinter import filedialog, messagebox
import PIL as pillow
from PIL import Image, ImageFilter, ImageTk

def open_image():
	file_path = filedialog.askopenfilename()
	if file_path:
		try:
			global image, working_image
			image = Image.open(file_path)
			image.thumbnail((500, 500))
			working_image = image
			# Resize image for display
			display_image(working_image)
		except pillow.UnidentifiedImageError:
			messagebox.showerror("Open Error", "Error opening this file.")

def open_image_shortcut(Event):
	open_image()

def save_image():
	global working_image
	if image:
		try:
			file_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpeg"), ("All files", "*.*")])
			if file_path:
				working_image.save(file_path)
				messagebox.showinfo("Save successful", "Image saved successfully")
		except AttributeError:
			messagebox.showerror("Save Error", "You did not open any Image")
		except Exception as e:
			raise e

def save_image_shortcut(Event):
	save_image()

def reset_edit():
	global image, working_image
	if image:
		working_image = image
		display_image(working_image)

def reset_edit_shortcut(Event):
	reset_edit()

def display_image(img):
	img.thumbnail((400, 400))# Resize image for display
	photo = ImageTk.PhotoImage(img)
	image_container.config(image=photo)
	image_container.image = photo

def rotate_image(rotation_angle):
	global working_image
	if working_image:
		if rotation_angle == "horizontal_flip":
			 working_image = working_image.transpose(Image.FLIP_LEFT_RIGHT)
		elif rotation_angle == "vertical_flip":
			working_image = working_image.transpose(Image.FLIP_TOP_BOTTOM)
		elif rotation_angle == 90:
			working_image = working_image.transpose(Image.ROTATE_90)
		elif rotation_angle == 45:
			working_image = working_image.rotate(45)
		elif rotation_angle == "free_range":
			entry_bar = tk.Entry(root, bg="#555", fg="#fff", font=("sans-serif", 20), relief="solid")
			entry_bar.pack(pady=20)

			def apply_free_range(Event):
				global working_image
				angle = entry_bar.get()
				try:
					free_angle = float(angle)
				except ValueError:
					messagebox.showerror("Value error", "A number was expected, not a letter")
				else:
					working_image = working_image.rotate(free_angle)
					entry_bar.pack_forget()
					display_image(working_image)

			entry_bar.bind("<Return>", apply_free_range)

		display_image(working_image)

root = tk.Tk()
root.title("Rotate and Flip")
root.geometry("500x500")

menu = tk.Menu(root)
root.config(menu=menu)

file_menu = tk.Menu(menu, tearoff=False)
menu.add_cascade(label="File", menu=file_menu)
file_menu.add_command(label="Open", accelerator="Ctrl+O", command=open_image)
file_menu.add_command(label="Save", accelerator="Ctrl+S", command=save_image)
file_menu.add_command(label="Reset", accelerator="Ctrl+R", command=reset_edit)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.destroy)

rotate_menu = tk.Menu(menu, tearoff=False)
menu.add_cascade(label="Rotate", menu=rotate_menu)
rotate_menu.add_command(label="Horizontal flip", command=lambda: rotate_image("horizontal_flip"))
rotate_menu.add_command(label="Vertical flip", command=lambda: rotate_image("vertical_flip"))
rotate_menu.add_command(label="Rotate 90 degrees", command=lambda: rotate_image(90))
rotate_menu.add_command(label="Rotate 45 degrees", command=lambda: rotate_image(45))
rotate_menu.add_command(label="Input angle", command=lambda: rotate_image("free_range"))

# declare global variables
image = None
working_image = None
background = "#323332"
root.config(background=background)

# Add some shortcuts
root.bind("<Control-o>", open_image_shortcut)
root.bind("<Control-s>", save_image_shortcut)
root.bind("<Control-r>", reset_edit_shortcut)

# Draw items on the screen
image_container = tk.Label(root, bg="#555")
image_container.pack(padx=15, pady=15)

root.mainloop()