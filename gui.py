import tkinter as tk
import subprocess

def run_c_program(program_name, output_widget):
    try:
        result = subprocess.run(
            [program_name],
            capture_output=True,
            text=True
        )
        output_widget.delete("1.0", tk.END)
        output_widget.insert(tk.END, result.stdout)
        if result.stderr:
            output_widget.insert(tk.END, f"\nErrors:\n{result.stderr}")
    except FileNotFoundError:
        output_widget.delete("1.0", tk.END)
        output_widget.insert(tk.END, f"Error: Program '{program_name}' not found")
    except Exception as e:
        output_widget.delete("1.0", tk.END)
        output_widget.insert(tk.END, f"Error: {str(e)}")

# Window
root = tk.Tk()
root.title("C + Python GUI Example")
root.geometry("500x700")

# Create output boxes FIRST
output_box1 = tk.Text(root, height=8, width=55)
output_box2 = tk.Text(root, height=8, width=55)

# Program 1 section
program1_label = tk.Label(root, text="Program 1", font=("Arial", 12, "bold"))
program1_label.pack(pady=(10, 5))

run_button1 = tk.Button(
    root, 
    text="Run C Program 1", 
    command=lambda: run_c_program("backend1", output_box1)
)
run_button1.pack(pady=5)

output_box1.pack(pady=5)

# Add some spacing between sections
spacer1 = tk.Frame(root, height=20)
spacer1.pack()

# Separator
separator = tk.Frame(root, height=2, bd=1, relief=tk.SUNKEN)
separator.pack(fill="x", padx=10, pady=5)

spacer2 = tk.Frame(root, height=20)
spacer2.pack()

# Program 2 section
program2_label = tk.Label(root, text="Program 2", font=("Arial", 12, "bold"))
program2_label.pack(pady=(5, 5))

run_button2 = tk.Button(
    root, 
    text="Run C Program 2", 
    command=lambda: run_c_program("backend2", output_box2)
)
run_button2.pack(pady=5)

output_box2.pack(pady=5)

root.mainloop()