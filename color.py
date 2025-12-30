import tkinter as tk

root = tk.Tk()
root.title("Colour Changer")
root.geometry("400x300")

listbox = tk.Listbox(root)
listbox.pack(pady=10)

colours = ["red", "green", "blue", "yellow", "pink"]
for colour in colours:
    listbox.insert(tk.END, colour)


def change_bg(event):
    selected = listbox.get(listbox.curselection())
    root.configure(bg=selected)

listbox.bind("<<ListboxSelect>>", change_bg)

entry = tk.Entry(root)
entry.pack(pady=5)


def add_colour():
    colour = entry.get()
    if colour:
        listbox.insert(tk.END, colour)
        entry.delete(0, tk.END)

def remove_colour():
    selected = listbox.curselection()
    if selected:
        listbox.delete(selected)

add_button = tk.Button(root, text="Add Colour", command=add_colour)
add_button.pack(pady=5)

remove_button = tk.Button(root, text="Remove Selected Colour", command=remove_colour)
remove_button.pack(pady=5)

root.mainloop()
