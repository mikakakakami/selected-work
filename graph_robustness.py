"""Check exact graph robustness by enumeration on small undirected graphs."""

from itertools import combinations


def exact_robustness(vertex_count: int, edges: list[tuple[int, int]]) -> int:
    """Return the largest r for which the graph is r-robust."""
    if vertex_count < 2:
        raise ValueError("This example requires at least two vertices")

    neighbors: list[set[int]] = [set() for _ in range(vertex_count)]
    for left, right in edges:
        if left == right or not (0 <= left < vertex_count and 0 <= right < vertex_count):
            raise ValueError(f"Invalid edge: {(left, right)}")
        neighbors[left].add(right)
        neighbors[right].add(left)

    full_mask = (1 << vertex_count) - 1

    # Cache each set's largest external degree.
    external_degree: dict[int, int] = {}
    for mask in range(1, full_mask):
        members = {vertex for vertex in range(vertex_count) if mask & (1 << vertex)}
        external_degree[mask] = max(len(neighbors[vertex] - members) for vertex in members)

    # Visit each pair of disjoint nonempty sets exactly once.
    robustness = vertex_count
    for left, left_degree in external_degree.items():
        complement = full_mask ^ left
        right = complement
        while right > left:
            robustness = min(robustness, max(left_degree, external_degree[right]))
            if robustness == 0:
                return 0
            right = (right - 1) & complement

    return robustness


def main() -> None:
    examples = (
        ("Two disconnected pairs", [(0, 1), (2, 3)]),
        ("Four-vertex path", [(0, 1), (1, 2), (2, 3)]),
        ("Four-vertex complete graph", list(combinations(range(4), 2))),
    )
    for name, edges in examples:
        print(f"{name:<28} r = {exact_robustness(4, edges)}")


if __name__ == "__main__":
    main()
