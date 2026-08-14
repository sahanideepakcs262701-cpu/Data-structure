import matplotlib.pyplot as plt
import networkx as nx
from collections import defaultdict


class Graph:
    def __init__(self):
        self.graph = defaultdict(list)

    def add_vertex(self, vertex):
        if vertex not in self.graph:
            self.graph[vertex] = []

    def add_edge(self, vertex1, vertex2):
        if vertex1 in self.graph and vertex2 in self.graph:
            self.graph[vertex1].append(vertex2)
            self.graph[vertex2].append(vertex1)

    def dfs_tree(self, start):
        visited = set()
        dfs_tree = defaultdict(list)

        def dfs(vertex):
            visited.add(vertex)

            for neighbor in self.graph[vertex]:
                if neighbor not in visited:
                    dfs_tree[vertex].append(neighbor)
                    dfs(neighbor)

        dfs(start)
        return dfs_tree

    def display(self):
        for vertex, edges in self.graph.items():
            print(f"{vertex}: {edges}")

    def visualize(self, dfs_tree):
        graph = nx.Graph()

        for vertex in self.graph:
            graph.add_node(vertex)

        for vertex in self.graph:
            for neighbor in self.graph[vertex]:
                graph.add_edge(vertex, neighbor)

        tree = nx.DiGraph()

        for vertex in dfs_tree:
            for neighbor in dfs_tree[vertex]:
                tree.add_edge(vertex, neighbor)

        graph_pos = nx.spring_layout(graph, seed=42)
        tree_pos = nx.spring_layout(tree, seed=42)

        plt.figure(figsize=(12, 6))

        plt.subplot(1, 2, 1)

        nx.draw(
            graph,
            graph_pos,
            with_labels=True,
            node_color="lightblue",
            edge_color="gray",
            node_size=1500,
            font_size=15,
            font_weight="bold"
        )

        plt.title("Original Graph")

        plt.subplot(1, 2, 2)

        nx.draw(
            tree,
            tree_pos,
            with_labels=True,
            node_color="lightgreen",
            edge_color="blue",
            node_size=1500,
            font_size=15,
            font_weight="bold",
            arrows=True,
            arrowsize=20
        )

        plt.title("DFS Tree")

        plt.tight_layout()
        plt.show()


if __name__ == "__main__":
    g = Graph()

    for vertex in ["A", "B", "C", "D", "E", "F"]:
        g.add_vertex(vertex)

    g.add_edge("A", "B")
    g.add_edge("A", "C")
    g.add_edge("B", "D")
    g.add_edge("B", "E")
    g.add_edge("C", "F")

    print("Graph:")
    g.display()

    start_vertex = "A"

    dfs_tree = g.dfs_tree(start_vertex)

    print("\nDepth-First Tree:")
    for vertex, edges in dfs_tree.items():
        print(f"{vertex}: {edges}")

    g.visualize(dfs_tree)
