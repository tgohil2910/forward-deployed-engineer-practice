from typing import Callable, Dict


class MiniStateGraph:
    def __init__(self):
        self.nodes: Dict[str, Callable] = {}
        self.edges: Dict[str, str] = {}
        self.cond_edges: Dict[str, Callable[[dict], str]] = {}

    def add_node(self, name: str, fn: Callable) -> None:
        self.nodes[name] = fn

    def add_edge(self, src: str, dst: str) -> None:
        self.edges[src] = dst

    def add_conditional_edges(self, src: str, router: Callable[[dict], str]) -> None:
        self.cond_edges[src] = router

    def invoke(self, state: dict, entry: str, max_hops: int = 12) -> dict:
        curr, hops = entry, 0
        while curr != "__END__" and hops < max_hops:
            state = self.nodes[curr](state)
            curr = self.cond_edges[curr](state) if curr in self.cond_edges else self.edges.get(curr, "__END__")
            hops += 1
        return state
