import os
import subprocess
import sys
from pathlib import Path
import tkinter as tk
from tkinter import ttk, messagebox
import threading

def find_game_py_in_drivers(drivers_path):
    """
    Recursively search for Game.py files in the drivers directory
    Returns a dictionary mapping driver name to Game.py path
    """
    driver_game_map = {}
    drivers_path = Path(drivers_path)
    
    if not drivers_path.exists():
        return driver_game_map
    
    # Look for directories in the drivers path
    for item in sorted(drivers_path.iterdir()):
        if item.is_dir():
            # Search for Game.py in this driver directory
            game_py_path = item / "Game.py"
            if game_py_path.exists():
                driver_game_map[item.name] = str(game_py_path)
    
    return driver_game_map

def run_game_py(game_py_path):
    """
    Runs the Game.py file in a terminal
    """
    if not os.path.exists(game_py_path):
        print(f"Error: Game.py not found at {game_py_path}")
        return False
    
    try:
        if sys.platform == "win32":
            # Windows
            subprocess.Popen(f'start cmd /k cd /d "{os.path.dirname(game_py_path)}" && python Game.py', shell=True)
        elif sys.platform == "darwin":
            # macOS
            subprocess.Popen(f"open -a Terminal <<< 'cd \"{os.path.dirname(game_py_path)}\" && python Game.py'", shell=True)
        else:
            # Linux
            subprocess.Popen(["gnome-terminal", "--", "bash", "-c", f"cd '{os.path.dirname(game_py_path)}' && python Game.py"])
        
        print(f"Running {game_py_path} in terminal...")
        return True
    except Exception as e:
        print(f"Error: Failed to run Game.py: {str(e)}")
        return False

def show_tutorial():
    """Show a tutorial window on how to use the application"""
    tutorial_window = tk.Toplevel()
    tutorial_window.title("📚 Tutorial - How to Use Driver Launcher")
    tutorial_window.geometry("750x700")
    tutorial_window.resizable(True, True)
    
    # Center tutorial window
    tutorial_window.update_idletasks()
    width = tutorial_window.winfo_width()
    height = tutorial_window.winfo_height()
    x = (tutorial_window.winfo_screenwidth() // 2) - (width // 2)
    y = (tutorial_window.winfo_screenheight() // 2) - (height // 2)
    tutorial_window.geometry(f'{width}x{height}+{x}+{y}')
    
    # Create main frame for content
    main_frame = tk.Frame(tutorial_window, bg="white")
    main_frame.pack(fill="both", expand=True)
    
    # Create canvas and scrollbar
    canvas = tk.Canvas(main_frame, bg="white", highlightthickness=0)
    scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
    
    # Create scrollable frame
    scrollable_frame = tk.Frame(canvas, bg="white")
    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )
    
    # Add frame to canvas
    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)
    
    # Enable mousewheel scrolling
    def _on_mousewheel(event):
        canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    
    canvas.bind_all("<MouseWheel>", _on_mousewheel)
    
    # Title
    title = tk.Label(
        scrollable_frame,
        text="📚 How to Use Driver Launcher",
        font=("Arial", 16, "bold"),
        bg="white",
        fg="#333"
    )
    title.pack(pady=20, padx=20)
    
    # Step 1
    step1_frame = tk.Frame(scrollable_frame, bg="#e8f5e9", relief=tk.SOLID, bd=1)
    step1_frame.pack(fill="x", padx=15, pady=10)
    
    tk.Label(
        step1_frame,
        text="Step 1: Understand Your Directory Structure",
        font=("Arial", 12, "bold"),
        bg="#e8f5e9",
        fg="#2e7d32"
    ).pack(anchor="w", padx=15, pady=(10, 5))
    
    tk.Label(
        step1_frame,
        text="Your drivers should be organized like this:",
        font=("Arial", 10),
        bg="#e8f5e9",
        fg="#333"
    ).pack(anchor="w", padx=15, pady=(0, 5))
    
    code1 = tk.Text(step1_frame, height=7, width=65, font=("Courier", 9), bg="#f5f5f5", relief=tk.FLAT, bd=0)
    code1.pack(padx=15, pady=(0, 10))
    code1.insert(tk.END, """drivers/
  ├── Driver1/
  │   ├── Game.py
  │   └── other_files.py
  ├── Driver2/
  │   ├── Game.py
  │   └── other_files.py
  └── Driver3/
      ├── Game.py
      └── other_files.py""")
    code1.config(state=tk.DISABLED)
    
    # Step 2
    step2_frame = tk.Frame(scrollable_frame, bg="#e3f2fd", relief=tk.SOLID, bd=1)
    step2_frame.pack(fill="x", padx=15, pady=10)
    
    tk.Label(
        step2_frame,
        text="Step 2: Find Your Driver Directory Path",
        font=("Arial", 12, "bold"),
        bg="#e3f2fd",
        fg="#1565c0"
    ).pack(anchor="w", padx=15, pady=(10, 5))
    
    tk.Label(
        step2_frame,
        text="Get the full path to your driver folder:",
        font=("Arial", 10),
        bg="#e3f2fd",
        fg="#333"
    ).pack(anchor="w", padx=15, pady=(0, 10))
    
    # Windows path example
    tk.Label(
        step2_frame,
        text="🪟 On Windows:",
        font=("Arial", 10, "bold"),
        bg="#e3f2fd",
        fg="#1565c0"
    ).pack(anchor="w", padx=15, pady=(0, 2))
    
    tk.Label(
        step2_frame,
        text="1. Open File Explorer\n2. Navigate to your driver folder\n3. Right-click on the folder\n4. Select 'Copy as path'\n5. Paste it in the text field\n\nExample: C:\\Users\\YourName\\drivers\\Driver1",
        font=("Arial", 9),
        bg="#e3f2fd",
        fg="#333",
        justify=tk.LEFT
    ).pack(anchor="w", padx=35, pady=(0, 10))
    
    # Linux/Mac path example
    tk.Label(
        step2_frame,
        text="🐧 On Linux/macOS:",
        font=("Arial", 10, "bold"),
        bg="#e3f2fd",
        fg="#1565c0"
    ).pack(anchor="w", padx=15, pady=(0, 2))
    
    tk.Label(
        step2_frame,
        text="1. Open terminal\n2. Navigate to your driver folder\n3. Type: pwd\n4. Copy the path shown\n5. Paste it in the text field\n\nExample: /home/user/drivers/Driver1",
        font=("Arial", 9),
        bg="#e3f2fd",
        fg="#333",
        justify=tk.LEFT
    ).pack(anchor="w", padx=35, pady=(0, 10))
    
    # Step 3
    step3_frame = tk.Frame(scrollable_frame, bg="#fff3e0", relief=tk.SOLID, bd=1)
    step3_frame.pack(fill="x", padx=15, pady=10)
    
    tk.Label(
        step3_frame,
        text="Step 3: Paste Path into Driver Launcher",
        font=("Arial", 12, "bold"),
        bg="#fff3e0",
        fg="#e65100"
    ).pack(anchor="w", padx=15, pady=(10, 5))
    
    tk.Label(
        step3_frame,
        text="1. Click in the 'Driver Directory Path' text field\n2. Paste your path (Ctrl+V or Cmd+V)\n3. Press Enter to load the driver\n4. If Game.py is found, you'll see a success message\n5. The 'Run Game' button will turn green and activate",
        font=("Arial", 10),
        bg="#fff3e0",
        fg="#333",
        justify=tk.LEFT
    ).pack(anchor="w", padx=15, pady=(0, 10))
    
    # Step 4
    step4_frame = tk.Frame(scrollable_frame, bg="#f3e5f5", relief=tk.SOLID, bd=1)
    step4_frame.pack(fill="x", padx=15, pady=10)
    
    tk.Label(
        step4_frame,
        text="Step 4: Run Your Game",
        font=("Arial", 12, "bold"),
        bg="#f3e5f5",
        fg="#6a1b9a"
    ).pack(anchor="w", padx=15, pady=(10, 5))
    
    tk.Label(
        step4_frame,
        text="1. Once a driver is loaded (shown in the blue box)\n2. Click the '▶ Run Game.py' button\n3. A new terminal window will open\n4. Your game will start running\n5. Keep this window open to run other games",
        font=("Arial", 10),
        bg="#f3e5f5",
        fg="#333",
        justify=tk.LEFT
    ).pack(anchor="w", padx=15, pady=(0, 10))
    
    # Button Guide
    button_frame = tk.Frame(scrollable_frame, bg="#fce4ec", relief=tk.SOLID, bd=1)
    button_frame.pack(fill="x", padx=15, pady=10)
    
    tk.Label(
        button_frame,
        text="📌 Button Guide",
        font=("Arial", 12, "bold"),
        bg="#fce4ec",
        fg="#c2185b"
    ).pack(anchor="w", padx=15, pady=(10, 5))
    
    tk.Label(
        button_frame,
        text="📚 Tutorial\nShows this help guide\n\n▶ Run Game.py\nLaunches your game in a terminal (only works after loading a driver)\n\n↻ Reset\nClears the path and starts over\n\n✕ Cancel\nCloses the application",
        font=("Arial", 9),
        bg="#fce4ec",
        fg="#333",
        justify=tk.LEFT
    ).pack(anchor="w", padx=15, pady=(0, 10))
    
    # Tips
    tips_frame = tk.Frame(scrollable_frame, bg="#ffebee", relief=tk.SOLID, bd=1)
    tips_frame.pack(fill="x", padx=15, pady=10)
    
    tk.Label(
        tips_frame,
        text="💡 Helpful Tips",
        font=("Arial", 12, "bold"),
        bg="#ffebee",
        fg="#c62828"
    ).pack(anchor="w", padx=15, pady=(10, 5))
    
    tips_text = tk.Text(tips_frame, height=7, width=65, font=("Arial", 9), bg="#fff5f5", relief=tk.FLAT, bd=0, wrap=tk.WORD)
    tips_text.pack(padx=15, pady=(0, 10), fill="both", expand=True)
    tips_text.insert(tk.END, """✓ The directory path MUST contain a 'Game.py' file at the root level
✓ You can use ~ (tilde) for home directory on Linux/macOS
✓ Use forward slashes (/) or backslashes (\\) - both work on Windows
✓ Once you load a driver, you can run it multiple times without reloading
✓ Use Reset to select a different driver
✓ Game.py will open in a new terminal window automatically
✓ Keep the Game Launcher window open to run more games""")
    tips_text.config(state=tk.DISABLED)
    
    # Troubleshooting
    trouble_frame = tk.Frame(scrollable_frame, bg="#f1f8e9", relief=tk.SOLID, bd=1)
    trouble_frame.pack(fill="x", padx=15, pady=10)
    
    tk.Label(
        trouble_frame,
        text="🔧 Troubleshooting",
        font=("Arial", 12, "bold"),
        bg="#f1f8e9",
        fg="#558b2f"
    ).pack(anchor="w", padx=15, pady=(10, 5))
    
    tk.Label(
        trouble_frame,
        text="Problem: 'Directory not found' error\nSolution: Check the path is correct and copy it exactly\n\nProblem: 'Game.py not found' error\nSolution: Make sure Game.py is in the main directory (not in a subfolder)\n\nProblem: Game won't start\nSolution: Make sure Python is installed and in your PATH",
        font=("Arial", 9),
        bg="#f1f8e9",
        fg="#333",
        justify=tk.LEFT
    ).pack(anchor="w", padx=15, pady=(0, 10))
    
    # Close button
    close_btn_frame = tk.Frame(scrollable_frame, bg="white")
    close_btn_frame.pack(pady=20)
    
    tk.Button(
        close_btn_frame,
        text="✓ Close Tutorial",
        command=tutorial_window.destroy,
        font=("Arial", 11, "bold"),
        bg="#333",
        fg="white",
        padx=30,
        pady=10,
        cursor="hand2",
        relief=tk.RAISED,
        bd=2
    ).pack()
    
    # Pack canvas and scrollbar
    canvas.pack(side="left", fill="both", expand=True, padx=0, pady=0)
    scrollbar.pack(side="right", fill="y", padx=0, pady=0)

def on_directory_entry(event, root, directory_entry, status_label, selected_game_label, run_button):
    """Handle when user presses Enter in the directory entry field"""
    directory_path = directory_entry.get().strip()
    
    if not directory_path or directory_path == "Type path here...":
        status_label.config(text="❌ Please enter a directory path", fg="red")
        return
    
    # Expand user path (handle ~ for home directory)
    directory_path = os.path.expanduser(directory_path)
    
    # Check if directory exists
    if not os.path.isdir(directory_path):
        status_label.config(text=f"❌ Directory not found: {directory_path}", fg="red")
        return
    
    # Look for Game.py in that directory
    game_py_path = os.path.join(directory_path, "Game.py")
    
    if not os.path.exists(game_py_path):
        status_label.config(text=f"❌ Game.py not found in: {directory_path}", fg="red")
        return
    
    # Success - show the selected file
    status_label.config(text=f"✓ Game.py found - Ready to run", fg="#4CAF50")
    selected_game_label.config(text=f"Selected: {game_py_path}", fg="#4CAF50")
    run_button.config(state=tk.NORMAL, command=lambda: on_run_clicked(root, game_py_path, status_label, selected_game_label))
    directory_entry.config(state=tk.DISABLED)  # Disable entry after successful selection

def on_run_clicked(root, game_py_path, status_label, selected_game_label):
    """Handle the Run button click"""
    status_label.config(text=f"✓ Running Game.py...", fg="#4CAF50")
    
    # Run in a separate thread so the GUI doesn't freeze
    thread = threading.Thread(target=run_game_py, args=(game_py_path,))
    thread.daemon = True
    thread.start()

def main():
    """Main function - Create GUI"""
    
    # Create main window
    root = tk.Tk()
    root.title("🎮 Driver Launcher")
    root.geometry("600x420")
    root.resizable(False, False)
    
    # Center window on screen
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    # Title Label
    title_label = tk.Label(root, text="🎮 Driver Launcher", font=("Arial", 18, "bold"), fg="#333")
    title_label.pack(pady=15)
    
    # Instructions Label
    instructions_label = tk.Label(
        root, 
        text="Step 1: Enter the directory path containing Game.py\nStep 2: Press Enter to load the driver\nStep 3: Click 'Run Game' to start", 
        font=("Arial", 10), 
        fg="#666",
        justify=tk.CENTER
    )
    instructions_label.pack(pady=10)
    
    # Separator
    separator = ttk.Separator(root, orient="horizontal")
    separator.pack(fill="x", pady=10)
    
    # Directory Input Frame
    input_frame = tk.Frame(root, bg="#f9f9f9")
    input_frame.pack(pady=15, padx=20, fill="x")
    
    directory_label = tk.Label(input_frame, text="Driver Directory Path:", font=("Arial", 11, "bold"), bg="#f9f9f9")
    directory_label.pack(side=tk.LEFT, padx=(0, 10))
    
    # Directory entry field
    directory_entry = tk.Entry(
        input_frame, 
        font=("Arial", 11), 
        width=45,
        relief=tk.SOLID,
        bd=1
    )
    directory_entry.pack(side=tk.LEFT, fill="x", expand=True, padx=5)
    directory_entry.insert(0, "Type path here...")  # Placeholder text
    
    # Clear placeholder on focus
    def on_focus_in(event):
        if directory_entry.get() == "Type path here...":
            directory_entry.delete(0, tk.END)
            directory_entry.config(fg="black")
    
    def on_focus_out(event):
        if directory_entry.get() == "":
            directory_entry.insert(0, "Type path here...")
            directory_entry.config(fg="gray")
    
    directory_entry.bind("<FocusIn>", on_focus_in)
    directory_entry.bind("<FocusOut>", on_focus_out)
    directory_entry.config(fg="gray")
    
    # Selected Driver Display Frame
    selected_frame = tk.Frame(root, bg="#e3f2fd", relief=tk.SUNKEN, bd=1)
    selected_frame.pack(pady=15, padx=20, fill="x")
    
    selected_game_label = tk.Label(
        selected_frame, 
        text="No driver loaded yet", 
        font=("Arial", 11, "bold"), 
        fg="#999",
        bg="#e3f2fd",
        pady=10,
        wraplength=500,
        justify=tk.LEFT
    )
    selected_game_label.pack(fill="x", padx=10)
    
    # Status Label
    status_label = tk.Label(
        root, 
        text="Enter a directory path and press Enter", 
        font=("Arial", 9), 
        fg="#999"
    )
    status_label.pack(pady=5)
    
    # Button Frame
    button_frame = tk.Frame(root)
    button_frame.pack(pady=15)
    
    # Tutorial Button
    tutorial_button = tk.Button(
        button_frame, 
        text="📚 Tutorial", 
        command=show_tutorial,
        font=("Arial", 11, "bold"), 
        bg="#FF9800", 
        fg="white", 
        padx=20, 
        pady=10,
        cursor="hand2",
        relief=tk.RAISED,
        bd=2
    )
    tutorial_button.pack(side=tk.LEFT, padx=5)
    
    # Run Button - Disabled by default
    run_button = tk.Button(
        button_frame, 
        text="▶ Run Game.py", 
        font=("Arial", 11, "bold"), 
        bg="#4CAF50", 
        fg="white", 
        padx=20, 
        pady=10,
        cursor="hand2",
        relief=tk.RAISED,
        bd=2,
        state=tk.DISABLED  # Disabled until a directory is selected
    )
    run_button.pack(side=tk.LEFT, padx=5)
    
    # Reset Button
    def on_reset_clicked():
        directory_entry.config(state=tk.NORMAL)
        directory_entry.delete(0, tk.END)
        directory_entry.insert(0, "Type path here...")
        directory_entry.config(fg="gray")
        status_label.config(text="Enter a directory path and press Enter", fg="#999")
        selected_game_label.config(text="No driver loaded yet", fg="#999")
        run_button.config(state=tk.DISABLED)
    
    reset_button = tk.Button(
        button_frame, 
        text="↻ Reset", 
        command=on_reset_clicked,
        font=("Arial", 11), 
        bg="#2196F3", 
        fg="white", 
        padx=20, 
        pady=10,
        cursor="hand2",
        relief=tk.RAISED,
        bd=2
    )
    reset_button.pack(side=tk.LEFT, padx=5)
    
    # Cancel Button
    cancel_button = tk.Button(
        button_frame, 
        text="✕ Cancel", 
        command=root.destroy, 
        font=("Arial", 11), 
        bg="#f44336", 
        fg="white", 
        padx=20, 
        pady=10,
        cursor="hand2",
        relief=tk.RAISED,
        bd=2
    )
    cancel_button.pack(side=tk.LEFT, padx=5)
    
    # Bind Enter key to directory entry
    directory_entry.bind("<Return>", lambda e: on_directory_entry(e, root, directory_entry, status_label, selected_game_label, run_button))
    
    # Add hover effects
    def on_tutorial_hover(e):
        tutorial_button.config(bg="#F57C00")
    
    def on_tutorial_leave(e):
        tutorial_button.config(bg="#FF9800")
    
    def on_run_hover(e):
        if run_button.cget("state") == tk.NORMAL:
            run_button.config(bg="#45a049")
    
    def on_run_leave(e):
        if run_button.cget("state") == tk.NORMAL:
            run_button.config(bg="#4CAF50")
    
    def on_reset_hover(e):
        reset_button.config(bg="#0b7dda")
    
    def on_reset_leave(e):
        reset_button.config(bg="#2196F3")
    
    def on_cancel_hover(e):
        cancel_button.config(bg="#da190b")
    
    def on_cancel_leave(e):
        cancel_button.config(bg="#f44336")
    
    tutorial_button.bind("<Enter>", on_tutorial_hover)
    tutorial_button.bind("<Leave>", on_tutorial_leave)
    run_button.bind("<Enter>", on_run_hover)
    run_button.bind("<Leave>", on_run_leave)
    reset_button.bind("<Enter>", on_reset_hover)
    reset_button.bind("<Leave>", on_reset_leave)
    cancel_button.bind("<Enter>", on_cancel_hover)
    cancel_button.bind("<Leave>", on_cancel_leave)
    
    # Info Label
    info_label = tk.Label(
        root, 
        text="Need help? Click the 📚 Tutorial button", 
        font=("Arial", 8), 
        fg="#bbb"
    )
    info_label.pack(pady=(0, 10))
    
    root.mainloop()

if __name__ == "__main__":
    main()