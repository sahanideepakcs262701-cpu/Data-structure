import tkinter as tk
from tkinter import messagebox
from collections import defaultdict, deque
import matplotlib.pyplot as plt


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

    def bfs_tree(self, start):
        visited = set()
        tree = defaultdict(list)
        queue = deque([start])
        visited.add(start)

        while queue:
            current = queue.popleft()

            for neighbor in self.graph[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    tree[current].append(neighbor)
                    queue.append(neighbor)

        return tree


graph = Graph()


def add_vertex():
    vertex = vertex_entry.get().strip().upper()

    if not vertex:
        messagebox.showerror("Error", "Please enter a vertex.")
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
        messagebox.showerror("Error", "Please enter both vertices.")
        return

    if v1 not in graph.graph or v2 not in graph.graph:
        messagebox.showerror(
            "Error",
            "Add both vertices before adding an edge."
        )
        return

    if v1 == v2:
        messagebox.showerror(
            "Error",
            "A vertex cannot be connected to itself."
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

    for vertex in graph.graph:
        graph_output.insert(
            tk.END,
            f"{vertex} -> {graph.graph[vertex]}\n"
        )


def run_bfs():
    start = start_entry.get().strip().upper()

    if not start:
        messagebox.showerror(
            "Error",
            "Please enter the starting vertex."
        )
        return

    if start not in graph.graph:
        messagebox.showerror(
            "Error",
            f"Vertex {start} does not exist."
        )
        return

    tree = graph.bfs_tree(start)

    bfs_output.delete("1.0", tk.END)

    bfs_output.insert(
        tk.END,
        f"BFS Tree starting from {start}\n\n"
    )

    for vertex in tree:
        bfs_output.insert(
            tk.END,
            f"{vertex} -> {tree[vertex]}\n"
        )

    draw_bfs_tree(tree, start)


def draw_bfs_tree(tree, start):
    levels = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for child in tree[current]:
            levels[child] = levels[current] + 1
            queue.append(child)

    level_nodes = defaultdict(list)

    for vertex, level in levels.items():
        level_nodes[level].append(vertex)

    positions = {}

    for level, nodes in level_nodes.items():
        count = len(nodes)

        for i, vertex in enumerate(nodes):
            x = (i - (count - 1) / 2) * 2.5
            y = -level * 2
            positions[vertex] = (x, y)

    plt.figure(figsize=(9, 6))

    for parent in tree:
        for child in tree[parent]:
            x1, y1 = positions[parent]
            x2, y2 = positions[child]

            plt.plot(
                [x1, x2],
                [y1, y2],
                linewidth=2
            )

    for vertex, (x, y) in positions.items():
        plt.scatter(
            x,
            y,
            s=1800
        )

        plt.text(
            x,
            y,
            vertex,
            ha="center",
            va="center",
            fontsize=14,
            fontweight="bold"
        )

    plt.title(
        f"Breadth-First Search Tree\nStarting Vertex: {start}",
        fontsize=15,
        fontweight="bold"
    )

    plt.axis("off")
    plt.tight_layout()
    plt.show()


def clear_all():
    graph.graph.clear()

    vertex_entry.delete(0, tk.END)
    vertex1_entry.delete(0, tk.END)
    vertex2_entry.delete(0, tk.END)
    start_entry.delete(0, tk.END)

    graph_output.delete("1.0", tk.END)
    bfs_output.delete("1.0", tk.END)


root = tk.Tk()
root.title("BFS Graph - Classic GUI")
root.geometry("800x700")
root.resizable(False, False)


title = tk.Label(
    root,
    text="BREADTH-FIRST SEARCH",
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
    text="Run BFS",
    width=14,
    font=("Arial", 11, "bold"),
    command=run_bfs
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
    text="BFS Tree",
    font=("Arial", 14, "bold")
).grid(row=0, column=1, padx=30)

graph_output = tk.Text(
    output_frame,
    width=32,
    height=16,
    font=("Courier New", 11)
)
graph_output.grid(row=1, column=0, padx=15)

bfs_output = tk.Text(
    output_frame,
    width=32,
    height=16,
    font=("Courier New", 11)
)
bfs_output.grid(row=1, column=1, padx=15)


root.mainloop()
