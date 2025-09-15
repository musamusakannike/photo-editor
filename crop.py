import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk

class ImageCropper:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Cropper")

        self.image_path = None
        self.original_image = None
        self.current_image = None

        self.thumbnail_size = (800, 600)  # Thumbnail size

        self.canvas = tk.Canvas(self.root, cursor="cross")
        self.canvas.pack(expand=True, fill="both")

        # Menu Bar
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)

        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Open Image", command=self.open_image)
        file_menu.add_command(label="Crop Image", command=self.crop_image_coordinates)
        menubar.add_cascade(label="File", menu=file_menu)

        self.crop_start_x = None
        self.crop_start_y = None

        # Bindings
        self.canvas.bind("<ButtonPress-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)

    def open_image(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.png;*.jpg;*.jpeg;*.gif")])
        if file_path:
            self.image_path = file_path
            self.original_image = Image.open(self.image_path)

            # Create a thumbnail
            self.original_image.thumbnail(self.thumbnail_size)

            self.current_image = ImageTk.PhotoImage(self.original_image)
            self.canvas.config(width=self.current_image.width(), height=self.current_image.height())
            self.canvas.create_image(0, 0, anchor=tk.NW, image=self.current_image)

    def on_press(self, event):
        self.crop_start_x = self.canvas.canvasx(event.x)
        self.crop_start_y = self.canvas.canvasy(event.y)

    def on_drag(self, event):
        x = self.canvas.canvasx(event.x)
        y = self.canvas.canvasy(event.y)

        if self.crop_start_x is not None and self.crop_start_y is not None:
            self.canvas.delete("crop_rectangle")
            self.canvas.create_rectangle(
                self.crop_start_x,
                self.crop_start_y,
                x,
                y,
                outline="red",
                tags="crop_rectangle"
            )

    def on_release(self, event):
        x = self.canvas.canvasx(event.x)
        y = self.canvas.canvasy(event.y)

        if self.crop_start_x is not None and self.crop_start_y is not None:
            self.crop_image_coordinates(x, y)

            # Reset crop start coordinates
            self.crop_start_x = None
            self.crop_start_y = None

    def crop_image_coordinates(self, x, y):
        # Convert coordinates to the original image size
        x1 = min(self.crop_start_x, x)
        y1 = min(self.crop_start_y, y)
        x2 = max(self.crop_start_x, x)
        y2 = max(self.crop_start_y, y)

        # Crop the image
        cropped_image = self.original_image.crop((x1, y1, x2, y2))

        # Display the cropped image
        cropped_tk_image = ImageTk.PhotoImage(cropped_image)
        self.canvas.config(width=cropped_tk_image.width(), height=cropped_tk_image.height())
        self.canvas.create_image(0, 0, anchor=tk.NW, image=cropped_tk_image)
        self.current_image = cropped_tk_image

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageCropper(root)
    root.mainloop()
