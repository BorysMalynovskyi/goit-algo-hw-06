import matplotlib.pyplot as plt
import networkx as nx


class TransportNetwork:
    """Reusable transport network graph and utilities."""

    def __init__(self) -> None:
        self.graph = nx.Graph()
        self._build_default_routes()

    def _build_default_routes(self) -> None:
        routes = [
            ("Center", "Central Station", 8),
            ("Center", "University", 6),
            ("Center", "Park", 5),
            ("Central Station", "Market", 7),
            ("Market", "Park", 4),
            ("Market", "Stadium", 10),
            ("University", "Park", 3),
            ("University", "Hospital", 9),
            ("Park", "Residential", 6),
            ("Residential", "Stadium", 5),
            ("Hospital", "Stadium", 8),
            ("Hospital", "Lake", 7),
            ("Lake", "Residential", 6),
        ]
        self.graph.add_weighted_edges_from(routes)

    def degree_stats(self) -> tuple[dict[str, int], float]:
        degrees = dict(self.graph.degree())
        node_count = self.graph.number_of_nodes()
        avg_degree = (sum(degrees.values()) / node_count) if node_count else 0.0
        return degrees, avg_degree

    def print_summary(self) -> None:
        degrees, avg_degree = self.degree_stats()

        print("Basic characteristics of the transport network")
        print("-" * 50)
        print(f"Number of stops (nodes): {self.graph.number_of_nodes()}")
        print(f"Number of connections (edges): {self.graph.number_of_edges()}")
        print(f"Average node degree: {avg_degree:.2f}")
        print("Node degrees:")
        for node, deg in sorted(degrees.items(), key=lambda item: item[1], reverse=True):
            print(f"  {node}: {deg}")

    def draw(self) -> None:
        """Visualize the graph with node labels and edge weights."""
        pos = nx.spring_layout(self.graph, seed=42)
        plt.figure(figsize=(9, 7))
        nx.draw_networkx_nodes(self.graph, pos, node_color="#2b8cbe", node_size=1200, alpha=0.9)
        nx.draw_networkx_edges(self.graph, pos, width=2, edge_color="#a1dab4")
        nx.draw_networkx_labels(self.graph, pos, font_size=10, font_color="white")

        edge_labels = {(u, v): f"{d['weight']} min" for u, v, d in self.graph.edges(data=True)}
        nx.draw_networkx_edge_labels(self.graph, pos, edge_labels=edge_labels, font_color="#555555")

        plt.title("City Transport Network", fontsize=14)
        plt.axis("off")
        plt.tight_layout()
        plt.show()
