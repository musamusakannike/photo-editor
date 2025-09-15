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

def apply_filter(filter_name):
	global working_image
	if working_image:
		if filter_name == "Blur":
			working_image = working_image.filter(ImageFilter.BLUR)
		elif filter_name == "Contour":
			working_image = working_image.filter(ImageFilter.CONTOUR)
		elif filter_name == "Detail":
			working_image = working_image.filter(ImageFilter.DETAIL)
		elif filter_name == "Edge_enhance":
			working_image = working_image.filter(ImageFilter.EDGE_ENHANCE)
		elif filter_name == "Edge_enhance_more":
			working_image = working_image.filter(ImageFilter.EDGE_ENHANCE_MORE)
		elif filter_name == "Emboss":
			working_image = working_image.filter(ImageFilter.EMBOSS)
		elif filter_name == "Sharpen":
			working_image = working_image.filter(ImageFilter.SHARPEN)
		elif filter_name == "Smooth":
			working_image = working_image.filter(ImageFilter.SMOOTH)
		elif filter_name == "Smooth_more":
			working_image = working_image.filter(ImageFilter.SMOOTH_MORE)
			# Add more filters here if needed

		display_image(working_image)

root = tk.Tk()
root.title("Image filter")
root.geometry("600x500")
menu = tk.Menu(root)
root.config(menu=menu)

file_menu = tk.Menu(menu, tearoff=False)
menu.add_cascade(label="File", menu=file_menu)
file_menu.add_command(label="Open", accelerator="Ctrl+O", command=open_image)
file_menu.add_command(label="Save", accelerator="Ctrl+S", command=save_image)
file_menu.add_command(label="Reset", accelerator="Ctrl+R", command=reset_edit)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.destroy)

filter_menu = tk.Menu(menu, tearoff=False)
menu.add_cascade(label="Filters", menu=filter_menu)
filter_menu.add_command(label="Blur", command=lambda: apply_filter("Blur"))
filter_menu.add_command(label="Contour", command=lambda: apply_filter("Contour"))
filter_menu.add_command(label="Detail", command=lambda: apply_filter("Detail"))
filter_menu.add_command(label="Edge_enhance", command=lambda: apply_filter("Edge_enhance"))
filter_menu.add_command(label="Edge_enhance_more", command=lambda: apply_filter("Edge_enhance_more"))
filter_menu.add_command(label="Emboss", command=lambda: apply_filter("Emboss"))
filter_menu.add_command(label="Sharpen", command=lambda: apply_filter("Sharpen"))
filter_menu.add_command(label="Smooth", command=lambda: apply_filter("Smooth"))
filter_menu.add_command(label="Smooth more", command=lambda: apply_filter("Smooth_more"))

# Add some shortcuts
root.bind("<Control-o>", open_image_shortcut)
root.bind("<Control-s>", save_image_shortcut)
root.bind("<Control-r>", reset_edit_shortcut)

# Declare global variables
image = None
working_image = None
background = "#323332"

root.config(background=background) # Changing screen background

# Draw items on the screen
image_container = tk.Label(root, bg=background)
image_container.pack()

root.mainloop()