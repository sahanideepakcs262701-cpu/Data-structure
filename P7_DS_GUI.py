import heapq
from collections import Counter
import tkinter as tk
from tkinter import scrolledtext, messagebox
class Node:
    def __init__(self, char=None, freq=None):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None
    def __lt__(self, other):
        return self.freq < other.freq
def build_huffman_tree(frequencies):
    heap = [Node(char, freq) for char, freq in frequencies.items()]
    heapq.heapify(heap)
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = Node(freq=left.freq + right.freq)
        merged.left = left
        merged.right = right
        heapq.heappush(heap, merged)
    return heap[0]
def generate_codes(node, prefix="", codebook=None):
    if codebook is None:
        codebook = {}
    if node:
        if node.char is not None:
            codebook[node.char] = prefix if prefix else "0"
        generate_codes(node.left, prefix + "0", codebook)
        generate_codes(node.right, prefix + "1", codebook)
    return codebook
def huffman_encoding(data):
    frequencies = Counter(data)
    root = build_huffman_tree(frequencies)
    codebook = generate_codes(root)
    encoded_data = ''.join(codebook[char] for char in data)
    return encoded_data, codebook, frequencies
def huffman_decoding(encoded_data, codebook):
    reverse_codebook = {v: k for k, v in codebook.items()}
    decoded_data = ""
    current_code = ""
    for bit in encoded_data:
        current_code += bit
        if current_code in reverse_codebook:
            decoded_data += reverse_codebook[current_code]
            current_code = ""
    return decoded_data
def run_huffman():
    data = entry_text.get()
    if not data:
        messagebox.showwarning("Warning", "Please enter text.")
        return
    encoded_data, codebook, frequencies = huffman_encoding(data)
    decoded_data = huffman_decoding(encoded_data, codebook)
    output_box.delete(1.0, tk.END)
    output_box.insert(tk.END, "===== P7_DS Huffman Coding =====\n\n")
    output_box.insert(tk.END, f"Original Text: {data}\n\n")
    output_box.insert(tk.END, f"Character Frequencies:\n{dict(frequencies)}\n\n")
    output_box.insert(tk.END, f"Codebook:\n{codebook}\n\n")
    output_box.insert(tk.END, f"Encoded Data:\n{encoded_data}\n\n")
    output_box.insert(tk.END, f"Decoded Data:\n{decoded_data}\n\n")
    if data == decoded_data:
        output_box.insert(
            tk.END,
            "Success: Original and Decoded data match!"
        )
    else:
        output_box.insert(
            tk.END,
            "Error: Original and Decoded data do not match!"
        )
root = tk.Tk()
root.title("P7_DS - Huffman Coding GUI")
root.geometry("700x500")
title = tk.Label(
    root,
    text="P7_DS - Huffman Coding GUI Application",
    font=("Arial", 16, "bold")
)
title.pack(pady=10)
tk.Label(root, text="Enter Text:").pack()
entry_text = tk.Entry(root, width=60, font=("Arial", 12))
entry_text.pack(pady=5)
encode_btn = tk.Button(
    root,
    text="Encode & Decode",
    font=("Arial", 12),
    command=run_huffman
)
encode_btn.pack(pady=10)

output_box = scrolledtext.ScrolledText(
    root,
    width=80,
    height=20
)
output_box.pack(padx=10, pady=10)
root.mainloop()
