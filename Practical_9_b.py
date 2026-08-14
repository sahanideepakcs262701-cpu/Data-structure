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
            self.graph[vertex1].append(vertex2)
            self.graph[vertex2].append(vertex1)

    def bfs_tree(self, start):
        visited = set()
        bfs_tree = defaultdict(list)
        queue = deque([start])
        visited.add(start)

        while queue:
            current = queue.popleft()

            for neighbor in self.graph[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    bfs_tree[current].append(neighbor)
                    queue.append(neighbor)

        return bfs_tree

    def display(self):
        for vertex, edges in self.graph.items():
            print(f"{vertex}: {edges}")


def print_bfs_tree(bfs_tree, start):
    print(f"\nBreadth-First Tree starting from {start}:")

    for vertex, edges in bfs_tree.items():
        print(f"{vertex}: {edges}")


def draw_bfs_tree(bfs_tree, start):
    positions = {
        'A': (0, 3),
        'B': (-1.5, 2),
        'C': (1.5, 2),
        'D': (-2, 1),
        'E': (-1, 1),
        'F': (1.5, 1)
    }

    plt.figure(figsize=(8, 6))

    for parent, children in bfs_tree.items():
        for child in children:
            x1, y1 = positions[parent]
            x2, y2 = positions[child]

            plt.plot(
                [x1, x2],
                [y1, y2],
                linewidth=2
            )

    for vertex, (x, y) in positions.items():
        if vertex == start:
            plt.scatter(x, y, s=2000)
        else:
            plt.scatter(x, y, s=1500)

        plt.text(
            x,
            y,
            vertex,
            ha="center",
            va="center",
            fontsize=14,
            fontweight="bold"
        )

    plt.title("Breadth-First Search Tree")
    plt.axis("off")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    g = Graph()

    for v in ['A', 'B', 'C', 'D', 'E', 'F']:
        g.add_vertex(v)

    g.add_edge('A', 'B')
    g.add_edge('A', 'C')
    g.add_edge('B', 'D')
    g.add_edge('B', 'E')
    g.add_edge('C', 'F')

    print("Graph:")
    g.display()

    start_vertex = 'A'

    bfs_tree = g.bfs_tree(start_vertex)

    print_bfs_tree(bfs_tree, start_vertex)

    draw_bfs_tree(bfs_tree, start_vertex)
