import tkinter as tk
from tkinter import filedialog


def run_app():
    root = tk.Tk()
    root.title("Muscle Map")
    root.geometry("900x580")

    selected_input_path = tk.StringVar(value="No input folder selected")
    selected_output_path = tk.StringVar(value="No output folder selected")


    def choose_input_directory():
        path = filedialog.askdirectory(parent=root)
        if path:
            selected_input_path.set(path)

    def choose_output_directory():
        path = filedialog.askdirectory(parent=root)
        if path:
            selected_output_path.set(path)

    tk.Label(root, text="Choose the folder that contains your dcm MRI files:").pack(pady=(20, 8))
    tk.Button(root, text="Browse…", command=choose_input_directory).pack()
    tk.Label(root, textvariable=selected_input_path, wraplength=460).pack(pady=12)

    tk.Label(root, text="Choose an output folder:").pack(pady=(20, 8))
    tk.Button(root, text="Browse...", command=choose_output_directory).pack()
    tk.Label(root, textvariable=selected_output_path, wraplength=460).pack(pady=12)    

    root.mainloop()