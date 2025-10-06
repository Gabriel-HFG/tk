import tkinter as tk

# Create a main window
root = tk.Tk()
root.title("Hello Tkinter")

# Add a label
label = tk.Label(root, text="Hello, world!")
label.pack()

# Start the app
root.mainloop()