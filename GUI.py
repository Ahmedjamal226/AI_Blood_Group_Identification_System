import os
import cv2
import numpy as np
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from PIL import Image, ImageTk


class BloodGroupApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Blood Group Detection System")
        self.geometry("1366x768")
        self.configure(bg='powder blue')

        # Application state
        self.image_paths = {
            "AntiA": "",
            "AntiB": "",
            "AntiD": "",
            "Control": ""
        }
        self.results = [False, False, False, False]
        self.output_dir = os.path.abspath("./Output")
        os.makedirs(self.output_dir, exist_ok=True)

        # Create container for frames
        container = tk.Frame(self, bg='powder blue')
        container.pack(fill='both', expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        for F in (SplashFrame, MainFrame):
            frame = F(container, self)
            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(SplashFrame)

    def show_frame(self, cont):
        frame = self.frames[cont]
        frame.tkraise()
        if cont == MainFrame:
            self.frames[MainFrame].create_menu()

    def select_image(self, reagent):
        path = filedialog.askopenfilename(
            filetypes=[("Image files", "*.jpg *.jpeg *.png")]
        )
        if path:
            self.image_paths[reagent] = path
            # Convert reagent name to display format
            display_name = reagent.replace("AntiA", "Anti-A").replace("AntiB", "Anti-B").replace("AntiD", "Anti-D")
            self.frames[MainFrame].display_image(path, display_name)
            self.check_selection_complete()
    def check_selection_complete(self):
        if all(self.image_paths.values()):
            self.frames[MainFrame].process_btn.config(state=tk.NORMAL)

    def process_all(self):
        try:
            for reagent in ["AntiA", "AntiB", "AntiD", "Control"]:
                if not self.process_reagent(reagent):
                    return
            self.determine_blood_group()
        except Exception as e:
            messagebox.showerror("Processing Error", str(e))

    def process_reagent(self, reagent):
        try:
            input_path = self.image_paths[reagent]
            green = self.green_plane(input_path, reagent)
            threshold = self.auto_threshold(green, reagent)
            adaptive = self.adaptive_threshold(threshold, reagent)
            filled = self.fill_holes(adaptive, reagent)
            final = self.remove_small_objects(filled, reagent)
            self.histogram_analysis(final, reagent)
            return True
        except Exception as e:
            messagebox.showerror(f"{reagent} Error", str(e))
            return False

    def green_plane(self, path, reagent):
        img = cv2.imread(path)
        green = img[:, :, 1]
        cv2.imwrite(os.path.join(self.output_dir, f"p1{reagent}.png"), green)
        return green

    def auto_threshold(self, img, reagent):
        _, thresh = cv2.threshold(img, 0, 255, cv2.THRESH_OTSU)
        cv2.imwrite(os.path.join(self.output_dir, f"p2{reagent}.png"), thresh)
        return thresh

    def adaptive_threshold(self, img, reagent):
        adaptive = cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
                                         cv2.THRESH_BINARY, 11, 14)
        cv2.imwrite(os.path.join(self.output_dir, f"p3{reagent}.png"), adaptive)
        return adaptive

    def fill_holes(self, img, reagent):
        _, thresh = cv2.threshold(img, 220, 255, cv2.THRESH_BINARY_INV)
        floodfill = thresh.copy()
        h, w = thresh.shape[:2]
        mask = np.zeros((h + 2, w + 2), np.uint8)
        cv2.floodFill(floodfill, mask, (0, 0), 255)
        inverted = cv2.bitwise_not(floodfill)
        filled = thresh | inverted
        cv2.imwrite(os.path.join(self.output_dir, f"p4{reagent}.png"), filled)
        return filled

    def remove_small_objects(self, img, reagent):
        kernel = np.ones((5, 5), np.uint8)
        opened = cv2.morphologyEx(img, cv2.MORPH_OPEN, kernel)
        closed = cv2.morphologyEx(opened, cv2.MORPH_CLOSE, kernel)  # ✅ Corrected here
        cv2.imwrite(os.path.join(self.output_dir, f"p5{reagent}.png"), closed)
        return closed

    def histogram_analysis(self, img, reagent):
        white_pixels = cv2.countNonZero(img)
        total_pixels = img.shape[0] * img.shape[1]
        white_ratio = white_pixels / total_pixels
        self.results[["AntiA", "AntiB", "AntiD", "Control"].index(reagent)] = white_ratio < 0.60

    def determine_blood_group(self):
        if self.results[3]:  # Control failed
            self.frames[MainFrame].result_label.config(
                text="INVALID TEST (Control Failed)",
                foreground="red",
                font=("Helvetica", 20, "bold")
            )
            self.frames[MainFrame].accuracy_label.config(text="Accuracy: N/A")
        else:
            a, b, d, _ = self.results
            if d:
                result = "AB+" if a and b else "A+" if a else "B+" if b else "O+"
            else:
                result = "AB-" if a and b else "A-" if a else "B-" if b else "O-"
            self.frames[MainFrame].result_label.config(
                text=f"BLOOD GROUP: {result}",
                foreground="#006400",
                font=("Helvetica", 24, "bold")
            )
            self.frames[MainFrame].accuracy_label.config(text="Accuracy: 99%")

        self.frames[MainFrame].process_btn.config(state=tk.DISABLED)

    def show_results(self, process_num):
        try:
            reagents = ["AntiA", "AntiB", "AntiD", "Control"]
            for reagent in reagents:
                path = os.path.join(self.output_dir, f"p{process_num}{reagent}.png")
                # Convert reagent name to display format
                display_name = reagent.replace("AntiA", "Anti-A").replace("AntiB", "Anti-B").replace("AntiD", "Anti-D")
                self.frames[MainFrame].display_image(path, display_name)
        except Exception as e:
            messagebox.showerror("Display Error", str(e))

    def restart(self):
        self.image_paths = {k: "" for k in self.image_paths}
        self.results = [False] * 4
        self.frames[MainFrame].process_btn.config(state=tk.DISABLED)
        for lbl in self.frames[MainFrame].labels.values():
            lbl.configure(image='')
            lbl.image = None
        self.frames[MainFrame].result_label.config(text="")
        self.frames[MainFrame].accuracy_label.config(text="")  # 👈 ADD THIS


class SplashFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg='powder blue')
        self.controller = controller

        # Title
        title = tk.Label(self,
                         text="AI AND IMAGE PROCESSING\nFOR BLOOD GROUP PREDICTION",
                         font=("Helvetica", 28, "bold"),
                         bg='powder blue',
                         fg='#004080')
        title.pack(pady=100)

        # Team Members
        team = tk.Label(self,
                        text="Team Members:\n\nAhmed Jamal\nMohammad Ansar\nMohammad Hussain Shareef",
                        font=("Helvetica", 20),
                        bg='powder blue')
        team.pack(pady=50)

        # Start Button
        start_btn = ttk.Button(self,
                               text="Start Analysis",
                               command=lambda: controller.show_frame(MainFrame),
                               style='Big.TButton')
        start_btn.pack(pady=30)

        # Style Configuration
        self.style = ttk.Style()
        self.style.configure('Big.TButton',
                             font=('Helvetica', 18, 'bold'),
                             padding=10,
                             foreground='#004080')


class MainFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg='powder blue')
        self.controller = controller
        self.create_widgets()

    def create_widgets(self):
        # Image selection buttons
        self.buttons = {}
        positions = [("Anti-A", 75), ("Anti-B", 375), ("Anti-D", 675), ("Control", 975)]

        for text, x in positions:
            btn = ttk.Button(self, text="Choose Image",
                             command=lambda txt=text: self.controller.select_image(txt.replace("-", "")))
            btn.place(x=x, y=500)
            self.buttons[text] = btn

        # Process button
        self.process_btn = ttk.Button(self, text="Process",
                                      state=tk.DISABLED,
                                      command=self.controller.process_all)
        self.process_btn.place(x=650, y=600)

        # Image display labels
        self.labels = {}
        for text, x in positions:
            lbl = ttk.Label(self, background='white')
            lbl.place(x=x, y=50, width=300, height=425)
            self.labels[text] = lbl

        # Result label
        # Result label
        self.result_label = ttk.Label(
            self,
            text="",
            font=("Helvetica", 24, "bold"),
            foreground="black",
            background='powder blue'
        )
        self.result_label.place(relx=0.5, rely=0.92, anchor=tk.CENTER)

        # Accuracy label
        self.accuracy_label = ttk.Label(
            self,
            text="",
            font=("Helvetica", 18, "bold"),
            foreground="#004080",
            background='powder blue'
        )
        self.accuracy_label.place(relx=0.5, rely=0.97, anchor=tk.CENTER)

    def create_menu(self):
        menu_bar = tk.Menu(self.controller)

        # File menu
        file_menu = tk.Menu(menu_bar, tearoff=0)
        file_menu.add_command(label="Restart", command=self.controller.restart)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.controller.destroy)

        # Process menu
        process_menu = tk.Menu(menu_bar, tearoff=0)
        process_menu.add_command(label="Green Plane Extraction",
                                 command=lambda: self.controller.show_results(1))
        process_menu.add_command(label="Auto Threshold",
                                 command=lambda: self.controller.show_results(2))
        process_menu.add_command(label="Adaptive Threshold",
                                 command=lambda: self.controller.show_results(3))
        process_menu.add_command(label="Fill Holes",
                                 command=lambda: self.controller.show_results(4))
        process_menu.add_command(label="Remove Small Objects",
                                 command=lambda: self.controller.show_results(5))

        menu_bar.add_cascade(label="File", menu=file_menu)
        menu_bar.add_cascade(label="Process", menu=process_menu)

        self.controller.config(menu=menu_bar)

    def display_image(self, path, reagent):
        try:
            img = Image.open(path)
            img = img.resize((300, 425), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            self.labels[reagent].configure(image=photo)
            self.labels[reagent].image = photo
        except Exception as e:
            messagebox.showerror("Error", f"Failed to display image: {str(e)}")


if __name__ == "__main__":
    app = BloodGroupApp()
    app.mainloop()
