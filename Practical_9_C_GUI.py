import tkinter as tk
from tkinter import messagebox
from collections import defaultdict
import matplotlib.pyplot as plt
import networkx as nx


class Graph:
    def __init__(self):
        self.graph = defaultdict(list)

    def add_vertex(self, vertex):
        if vertex not in self.graph:
            self.graph[vertex] = []

    def add_edge(self, vertex1, vertex2):
        if vertex1 in self.graph and vertex2 in self.graph:
            if vertex2 not in self.graph[vertex1]:
                self.graph[vertex1].append(vertex2)

            if vertex1 not in self.graph[vertex2]:
                self.graph[vertex2].append(vertex1)

    def dfs_tree(self, start):
        visited = set()
        tree = defaultdict(list)

        def dfs(vertex):
            visited.add(vertex)

            for neighbor in self.graph[vertex]:
                if neighbor not in visited:
                    tree[vertex].append(neighbor)
                    dfs(neighbor)

        dfs(start)
        return tree


graph = Graph()


def add_vertex():
    vertex = vertex_entry.get().strip().upper()

    if not vertex:
        messagebox.showerror("Error", "Enter a vertex.")
        return

    if len(vertex) != 1:
        messagebox.showerror("Error", "Enter only one character.")
        return

    graph.add_vertex(vertex)
    vertex_entry.delete(0, tk.END)
    display_graph()


def add_edge():
    v1 = vertex1_entry.get().strip().upper()
    v2 = vertex2_entry.get().strip().upper()

    if not v1 or not v2:
        messagebox.showerror("Error", "Enter both vertices.")
        return

    if v1 not in graph.graph or v2 not in graph.graph:
        messagebox.showerror(
            "Error",
            "Add both vertices first."
        )
        return

    if v1 == v2:
        messagebox.showerror(
            "Error",
            "A vertex cannot connect to itself."
        )
        return

    graph.add_edge(v1, v2)

    vertex1_entry.delete(0, tk.END)
    vertex2_entry.delete(0, tk.END)

    display_graph()


def display_graph():
    graph_output.delete("1.0", tk.END)

    if not graph.graph:
        graph_output.insert(tk.END, "No vertices added.")
        return

    for vertex, edges in graph.graph.items():
        graph_output.insert(
            tk.END,
            f"{vertex} -> {edges}\n"
        )


def run_dfs():
    start = start_entry.get().strip().upper()

    if not start:
        messagebox.showerror(
            "Error",
            "Enter starting vertex."
        )
        return

    if start not in graph.graph:
        messagebox.showerror(
            "Error",
            "Starting vertex does not exist."
        )
        return

    tree = graph.dfs_tree(start)

    dfs_output.delete("1.0", tk.END)

    dfs_output.insert(
        tk.END,
        f"DFS Tree starting from {start}\n\n"
    )

    for vertex, edges in tree.items():
        dfs_output.insert(
            tk.END,
            f"{vertex} -> {edges}\n"
        )

    draw_graph(tree, start)


def draw_graph(tree, start):
    original_graph = nx.Graph()

    for vertex in graph.graph:
        original_graph.add_node(vertex)

    for vertex in graph.graph:
        for neighbor in graph.graph[vertex]:
            original_graph.add_edge(vertex, neighbor)

    dfs_graph = nx.DiGraph()

    for vertex, children in tree.items():
        for child in children:
            dfs_graph.add_edge(vertex, child)

    if start not in dfs_graph:
        dfs_graph.add_node(start)

    original_pos = nx.spring_layout(
        original_graph,
        seed=42
    )

    dfs_pos = nx.spring_layout(
        dfs_graph,
        seed=42
    )

    plt.figure(figsize=(12, 6))

    plt.subplot(1, 2, 1)

    nx.draw(
        original_graph,
        original_pos,
        with_labels=True,
        node_color="lightblue",
        edge_color="gray",
        node_size=1600,
        font_size=14,
        font_weight="bold"
    )

    plt.title("Original Graph")

    plt.subplot(1, 2, 2)

    nx.draw(
        dfs_graph,
        dfs_pos,
        with_labels=True,
        node_color="lightgreen",
        edge_color="blue",
        node_size=1600,
        font_size=14,
        font_weight="bold",
        arrows=True,
        arrowsize=20
    )

    plt.title(f"DFS Tree - Start: {start}")

    plt.tight_layout()
    plt.show()


def clear_all():
    graph.graph.clear()

    vertex_entry.delete(0, tk.END)
    vertex1_entry.delete(0, tk.END)
    vertex2_entry.delete(0, tk.END)
    start_entry.delete(0, tk.END)

    graph_output.delete("1.0", tk.END)
    dfs_output.delete("1.0", tk.END)


root = tk.Tk()
root.title("DFS Graph - Classic GUI")
root.geometry("800x700")
root.resizable(False, False)


title = tk.Label(
    root,
    text="DEPTH-FIRST SEARCH",
    font=("Arial", 22, "bold")
)
title.pack(pady=20)


vertex_frame = tk.Frame(root)
vertex_frame.pack(pady=5)

tk.Label(
    vertex_frame,
    text="Vertex:",
    font=("Arial", 12)
).grid(row=0, column=0, padx=10)

vertex_entry = tk.Entry(
    vertex_frame,
    width=15,
    font=("Arial", 12)
)
vertex_entry.grid(row=0, column=1, padx=10)

tk.Button(
    vertex_frame,
    text="Add Vertex",
    width=14,
    font=("Arial", 11, "bold"),
    command=add_vertex
).grid(row=0, column=2, padx=10)


edge_frame = tk.Frame(root)
edge_frame.pack(pady=10)

tk.Label(
    edge_frame,
    text="Vertex 1:",
    font=("Arial", 12)
).grid(row=0, column=0, padx=5)

vertex1_entry = tk.Entry(
    edge_frame,
    width=10,
    font=("Arial", 12)
)
vertex1_entry.grid(row=0, column=1, padx=5)

tk.Label(
    edge_frame,
    text="Vertex 2:",
    font=("Arial", 12)
).grid(row=0, column=2, padx=5)

vertex2_entry = tk.Entry(
    edge_frame,
    width=10,
    font=("Arial", 12)
)
vertex2_entry.grid(row=0, column=3, padx=5)

tk.Button(
    edge_frame,
    text="Add Edge",
    width=14,
    font=("Arial", 11, "bold"),
    command=add_edge
).grid(row=0, column=4, padx=10)


start_frame = tk.Frame(root)
start_frame.pack(pady=10)

tk.Label(
    start_frame,
    text="Start Vertex:",
    font=("Arial", 12)
).grid(row=0, column=0, padx=10)

start_entry = tk.Entry(
    start_frame,
    width=15,
    font=("Arial", 12)
)
start_entry.grid(row=0, column=1, padx=10)

tk.Button(
    start_frame,
    text="Run DFS",
    width=14,
    font=("Arial", 11, "bold"),
    command=run_dfs
).grid(row=0, column=2, padx=10)

tk.Button(
    start_frame,
    text="Clear",
    width=14,
    font=("Arial", 11, "bold"),
    command=clear_all
).grid(row=0, column=3, padx=10)


output_frame = tk.Frame(root)
output_frame.pack(pady=20)

tk.Label(
    output_frame,
    text="Graph",
    font=("Arial", 14, "bold")
).grid(row=0, column=0, padx=30)

tk.Label(
    output_frame,
    text="DFS Tree",
    font=("Arial", 14, "bold")
).grid(row=0, column=1, padx=30)


graph_output = tk.Text(
    output_frame,
    width=32,
    height=16,
    font=("Courier New", 11)
)
graph_output.grid(row=1, column=0, padx=15)


dfs_output = tk.Text(
    output_frame,
    width=32,
    height=16,
    font=("Courier New", 11)
)
dfs_output.grid(row=1, column=1, padx=15)


root.mainloop()
