import tkinter as tk
from tkinter import messagebox

class HashTableGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Hash Table")
        self.root.geometry("600x500")

        self.size = 10
        self.table = [None] * self.size

        tk.Label(root, text="HASH TABLE", font=("Arial", 20, "bold")).pack(pady=15)

        frame = tk.Frame(root)
        frame.pack(pady=10)

        tk.Label(frame, text="Key:", font=("Arial", 12)).grid(row=0, column=0, padx=5)
        self.key_entry = tk.Entry(frame, width=20)
        self.key_entry.grid(row=0, column=1, padx=5)

        tk.Label(frame, text="Value:", font=("Arial", 12)).grid(row=1, column=0, padx=5, pady=10)
        self.value_entry = tk.Entry(frame, width=20)
        self.value_entry.grid(row=1, column=1, padx=5)

        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Insert", width=12, command=self.insert).grid(row=0, column=0, padx=5)
        tk.Button(button_frame, text="Delete", width=12, command=self.delete).grid(row=0, column=1, padx=5)
        tk.Button(button_frame, text="Traverse", width=12, command=self.traverse).grid(row=0, column=2, padx=5)
        tk.Button(button_frame, text="Clear", width=12, command=self.clear).grid(row=0, column=3, padx=5)

        self.output = tk.Text(root, width=65, height=18, font=("Courier New", 11))
        self.output.pack(pady=15)

        self.traverse()

    def hash_function(self, key):
        return key % self.size

    def insert(self):
        try:
            key = int(self.key_entry.get())
            value = self.value_entry.get()

            if value == "":
                messagebox.showerror("Error", "Please enter a value")
                return

            index = self.hash_function(key)

            if self.table[index] is not None:
                messagebox.showerror("Collision", "Position already occupied")
                return

            self.table[index] = (key, value)
            messagebox.showinfo("Success", "Data inserted successfully")

            self.key_entry.delete(0, tk.END)
            self.value_entry.delete(0, tk.END)

            self.traverse()

        except ValueError:
            messagebox.showerror("Error", "Key must be an integer")

    def delete(self):
        try:
            key = int(self.key_entry.get())
            index = self.hash_function(key)

            if self.table[index] is not None and self.table[index][0] == key:
                self.table[index] = None
                messagebox.showinfo("Success", "Data deleted successfully")
                self.key_entry.delete(0, tk.END)
                self.traverse()
            else:
                messagebox.showerror("Error", "Key not found")

        except ValueError:
            messagebox.showerror("Error", "Enter a valid key")

    def traverse(self):
        self.output.delete("1.0", tk.END)

        self.output.insert(tk.END, "Index\tKey\tValue\n")
        self.output.insert(tk.END, "-" * 45 + "\n")

        for i in range(self.size):
            if self.table[i] is None:
                self.output.insert(tk.END, f"{i}\t-\t-\n")
            else:
                key, value = self.table[i]
                self.output.insert(tk.END, f"{i}\t{key}\t{value}\n")

    def clear(self):
        self.table = [None] * self.size
        self.key_entry.delete(0, tk.END)
        self.value_entry.delete(0, tk.END)
        self.traverse()
        messagebox.showinfo("Success", "Hash table cleared")


root = tk.Tk()
app = HashTableGUI(root)
root.mainloop()
