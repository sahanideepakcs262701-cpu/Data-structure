import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt


def linear_probing_insert(hash_size, data):
    hash_table = [None] * hash_size

    for value in data:
        hash_index = value % hash_size
        original_index = hash_index

        while hash_table[hash_index] is not None:
            hash_index = (hash_index + 1) % hash_size

            if hash_index == original_index:
                return None

        hash_table[hash_index] = value

    return hash_table


def generate_hash():
    try:
        hash_size = int(size_entry.get())
        data = list(map(int, data_entry.get().split()))

        if hash_size <= 0:
            messagebox.showerror("Error", "Hash table size must be greater than 0.")
            return

        final_table = linear_probing_insert(hash_size, data)

        if final_table is None:
            messagebox.showerror("Error", "Hash table is full!")
            return

        for item in table_frame.winfo_children():
            item.destroy()

        tk.Label(
            table_frame,
            text="Index",
            font=("Arial", 11, "bold"),
            width=12,
            relief="solid"
        ).grid(row=0, column=0)

        tk.Label(
            table_frame,
            text="Value",
            font=("Arial", 11, "bold"),
            width=12,
            relief="solid"
        ).grid(row=0, column=1)

        for i, value in enumerate(final_table):
            tk.Label(
                table_frame,
                text=str(i),
                font=("Arial", 11),
                width=12,
                relief="solid"
            ).grid(row=i + 1, column=0)

            tk.Label(
                table_frame,
                text=str(value) if value is not None else "Empty",
                font=("Arial", 11),
                width=12,
                relief="solid"
            ).grid(row=i + 1, column=1)

        show_graph(final_table)

    except ValueError:
        messagebox.showerror(
            "Error",
            "Please enter valid numbers."
        )


def show_graph(hash_table):
    indices = list(range(len(hash_table)))
    values = [0 if value is None else value for value in hash_table]

    plt.figure(figsize=(9, 5))
    plt.bar(indices, values)

    plt.title("Linear Probing Hash Table")
    plt.xlabel("Hash Table Index")
    plt.ylabel("Value")
    plt.xticks(indices)

    for i, value in enumerate(hash_table):
        if value is not None:
            plt.text(
                i,
                value,
                str(value),
                ha="center",
                va="bottom"
            )

    plt.tight_layout()
    plt.show()


root = tk.Tk()
root.title("Linear Probing Hash Table")
root.geometry("600x650")
root.resizable(False, False)

title = tk.Label(
    root,
    text="LINEAR PROBING HASH TABLE",
    font=("Arial", 20, "bold")
)
title.pack(pady=20)

input_frame = tk.Frame(root)
input_frame.pack(pady=10)

tk.Label(
    input_frame,
    text="Hash Table Size:",
    font=("Arial", 12)
).grid(row=0, column=0, padx=10, pady=10)

size_entry = tk.Entry(
    input_frame,
    font=("Arial", 12),
    width=20
)
size_entry.grid(row=0, column=1, padx=10, pady=10)

tk.Label(
    input_frame,
    text="Enter Data:",
    font=("Arial", 12)
).grid(row=1, column=0, padx=10, pady=10)

data_entry = tk.Entry(
    input_frame,
    font=("Arial", 12),
    width=20
)
data_entry.grid(row=1, column=1, padx=10, pady=10)

generate_button = tk.Button(
    root,
    text="Generate Hash Table",
    font=("Arial", 12, "bold"),
    command=generate_hash,
    padx=20,
    pady=8
)
generate_button.pack(pady=15)

table_frame = tk.Frame(root)
table_frame.pack(pady=10)

root.mainloop()
