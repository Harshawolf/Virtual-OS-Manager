import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import subprocess
import threading
import os
import sys
from ml import model_predictor  


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CPP_DIR = os.path.abspath(os.path.join(BASE_DIR, '..', 'cpp'))

exe_map = {
    "FIFO": os.path.join(CPP_DIR, "fifo"),
    "LRU": os.path.join(CPP_DIR, "lru"),
    "Optimal": os.path.join(CPP_DIR, "optimal")
}

class VirtualMemoryManagerApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Virtual Memory Manager with Page Replacement + ML")
        self.geometry("850x650")
        self.configure(bg="#2c3e50")

        self.create_widgets()

    def create_widgets(self):
        # Title label
        title = tk.Label(self, text="Virtual Memory Manager", font=("Helvetica", 20, "bold"),
                         bg="#34495e", fg="white", pady=10)
        title.pack(fill=tk.X, padx=10, pady=(10, 5))

        # Input Frame
        input_frame = tk.Frame(self, bg="#2c3e50")
        input_frame.pack(pady=10, padx=10, fill=tk.X)

        # Page Reference Input
        tk.Label(input_frame, text="Page Reference String (space separated):",
                 bg="#2c3e50", fg="white", font=("Helvetica", 12)).grid(row=0, column=0, sticky="w")
        self.pages_entry = tk.Entry(input_frame, font=("Helvetica", 12), width=40)
        self.pages_entry.grid(row=0, column=1, padx=10, pady=5, sticky="w")

        # Memory Capacity Input
        tk.Label(input_frame, text="Memory Capacity:",
                 bg="#2c3e50", fg="white", font=("Helvetica", 12)).grid(row=1, column=0, sticky="w")
        self.capacity_entry = tk.Entry(input_frame, font=("Helvetica", 12), width=10)
        self.capacity_entry.grid(row=1, column=1, padx=10, pady=5, sticky="w")

        # Algorithm Selection
        tk.Label(input_frame, text="Select Page Replacement Algorithm:",
                 bg="#2c3e50", fg="white", font=("Helvetica", 12)).grid(row=2, column=0, sticky="w")
        self.algo_choice = ttk.Combobox(input_frame, values=["FIFO", "LRU", "Optimal"], font=("Helvetica", 12), state="readonly")
        self.algo_choice.current(0)
        self.algo_choice.grid(row=2, column=1, padx=10, pady=5, sticky="w")

        # Run Button
        run_button = tk.Button(self, text="Run Algorithm & Predict", font=("Helvetica", 14, "bold"),
                               bg="#27ae60", fg="white", command=self.run_algorithm_thread)
        run_button.pack(pady=15)

        # Output Frame
        output_frame = tk.LabelFrame(self, text="Algorithm Output", bg="#34495e", fg="white", font=("Helvetica", 14))
        output_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0,10))

        self.output_text = scrolledtext.ScrolledText(output_frame, font=("Consolas", 11), bg="#ecf0f1", fg="#2c3e50", wrap=tk.WORD)
        self.output_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Prediction Frame
        predict_frame = tk.Frame(self, bg="#2c3e50")
        predict_frame.pack(fill=tk.X, padx=10, pady=(0,10))

        self.pred_label = tk.Label(predict_frame, text="", font=("Helvetica", 14, "bold"), fg="#f39c12", bg="#2c3e50")
        self.pred_label.pack()

    def validate_inputs(self):
        pages_str = self.pages_entry.get().strip()
        capacity_str = self.capacity_entry.get().strip()

        if not pages_str:
            messagebox.showerror("Input Error", "Please enter page reference string.")
            return None, None
        if not capacity_str.isdigit():
            messagebox.showerror("Input Error", "Memory capacity must be a positive integer.")
            return None, None

        pages = pages_str.split()
        try:
            pages = list(map(int, pages))
        except ValueError:
            messagebox.showerror("Input Error", "Page reference string must contain integers separated by spaces.")
            return None, None

        capacity = int(capacity_str)
        if capacity <= 0:
            messagebox.showerror("Input Error", "Memory capacity must be greater than zero.")
            return None, None

        if capacity > len(pages):
            messagebox.showwarning("Input Warning", "Memory capacity greater than number of pages. This may not be meaningful.")

        return pages, capacity

    def run_algorithm_thread(self):
        # Run in separate thread to keep GUI responsive
        threading.Thread(target=self.run_algorithm).start()

    def run_algorithm(self):
        self.output_text.delete('1.0', tk.END)
        self.pred_label.config(text="")
        pages, capacity = self.validate_inputs()
        if pages is None or capacity is None:
            return

        algo = self.algo_choice.get()
        exe_path = exe_map.get(algo)

        if not exe_path or not os.path.isfile(exe_path):
            messagebox.showerror("Execution Error", f"Executable for {algo} algorithm not found.\nPlease compile the C++ code.")
            return

        # Prepare input string for C++ executable
        input_str = f"{len(pages)}\n{' '.join(map(str, pages))}\n{capacity}\n"

        try:
            # Run C++ executable with input, capture output
            process = subprocess.Popen(exe_path, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            out, err = process.communicate(input=input_str, timeout=10)
            if err:
                self.output_text.insert(tk.END, f"Error: {err}\n")
            else:
                self.output_text.insert(tk.END, out)

            # Predict page faults with ML model
            algo_index = {"FIFO":0, "LRU":1, "Optimal":2}[algo]
            predicted_faults = model_predictor.predict_page_faults(len(pages), capacity, algo_index)

            # <---- THIS IS THE KEY LINE TO SHOW ML PREDICTION IN GUI ---->
            self.output_text.insert(tk.END, f"\nML Predicted Page Faults: {predicted_faults}\n")

        except subprocess.TimeoutExpired:
            messagebox.showerror("Timeout", "Execution timed out. Please try again with smaller input.")
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred:\n{str(e)}")

if __name__ == "__main__":
    os.chdir(BASE_DIR)
    app = VirtualMemoryManagerApp()
    app.mainloop()
