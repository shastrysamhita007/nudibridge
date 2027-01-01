from collections import deque


def collect_with_prerequisites(target_terms: list[str], prereq_map: dict) -> set[str]:
    """Pulls in any missing foundation concepts needed for the target terms."""
    needed = set()
    stack = list(target_terms)

    while stack:
        term = stack.pop()
        if term in needed:
            continue
        needed.add(term)
        for parent in prereq_map.get(term, []):
            if parent not in needed:
                stack.append(parent)
    return needed


def order_concepts(target_terms: list[str], prereq_map: dict) -> list[str]:
    """Sorts concepts from basic to advanced using topological sort."""
    nodes = collect_with_prerequisites(target_terms, prereq_map)
    in_degree = {node: 0 for node in nodes}
    children = {node: [] for node in nodes}

    for node in nodes:
        for parent in prereq_map.get(node, []):
            if parent in nodes:
                children[parent].append(node)
                in_degree[node] += 1

    queue = deque(sorted(n for n, deg in in_degree.items() if deg == 0))
    ordered = []

    while queue:
        current = queue.popleft()
        ordered.append(current)
        for nxt in sorted(children[current]):
            in_degree[nxt] -= 1
            if in_degree[nxt] == 0:
                queue.append(nxt)

    if len(ordered) != len(nodes):
        raise ValueError("Cycle detected in prerequisites.json! Fix the loop.")

    return ordered