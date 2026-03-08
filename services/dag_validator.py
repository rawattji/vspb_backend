from collections import deque

# khan's algorithm

def extract_node_ids_from_nodes(nodes):
    return {str(node.get("id", "")) for node in nodes if node.get("id") is not None}


def build_adjacency_and_in_degree(nodes, edges):
    node_ids = extract_node_ids_from_nodes(nodes)
    adjacency = {node_id: [] for node_id in node_ids}
    in_degree = {node_id: 0 for node_id in node_ids}

    for edge in edges:
        source = edge.get("source")
        target = edge.get("target")
        if source is None or target is None:
            continue
        source_str = str(source)
        target_str = str(target)
        if source_str not in node_ids:
            node_ids.add(source_str)
            adjacency[source_str] = []
            in_degree[source_str] = 0
        if target_str not in node_ids:
            node_ids.add(target_str)
            adjacency[target_str] = []
            in_degree[target_str] = 0
        adjacency[source_str].append(target_str)
        in_degree[target_str] += 1

    return adjacency, in_degree, node_ids


def is_dag(nodes, edges):
    adjacency, in_degree, node_ids = build_adjacency_and_in_degree(nodes, edges)

    if not node_ids:
        return True

    queue = deque(node_id for node_id in node_ids if in_degree[node_id] == 0)
    processed_count = 0

    while queue:
        current = queue.popleft()
        processed_count += 1
        for neighbor in adjacency[current]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    return processed_count == len(node_ids)
