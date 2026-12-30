

class Graph:
    def __init__(self) -> None:
        self._adj: dict[str, list[str]] = {}

    def add_edge(self, hub_a: str, hub_b: str) -> None:
        if hub_a not in self._adj:
            self._adj[hub_a] = []
        self._adj[hub_a].append(hub_b)

    def neighbors(self, hub: str) -> list[str]:
        pass
