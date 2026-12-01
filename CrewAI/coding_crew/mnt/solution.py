import heapq
from collections import defaultdict

def has_negative_edge(edges):
    """Return True if any edge has a negative weight, False otherwise."""
    for u, v, weight in edges:
        if weight < 0:
            return True
    return False

def shortest_paths(edges, source):
    """
    Compute shortest distances from source to every reachable node using Dijkstra's algorithm.
    edges: list of (u, v, weight) tuples
    source: starting node
    Returns a dict of {node: shortest_distance}
    """
    # Build adjacency list
    graph = defaultdict(list)
    nodes = set()
    for u, v, weight in edges:
        graph[u].append((v, weight))
        nodes.add(u)
        nodes.add(v)
    
    # Priority queue stores tuples of (current_distance, node)
    pq = [(0, source)]
    distances = {source: 0}
    
    while pq:
        current_dist, u = heapq.heappop(pq)
        
        # If a shorter distance to u has already been found, skip
        if current_dist > distances.get(u, float('inf')):
            continue
            
        for v, weight in graph[u]:
            distance = current_dist + weight
            
            # If found a shorter path to v
            if distance < distances.get(v, float('inf')):
                distances[v] = distance
                heapq.heappush(pq, (distance, v))
                
    return distances

def main():
    # Edges: A->B(4), A->C(1), C->B(2), B->D(1), C->D(5), D->E(3), B->E(7)
    edges = [
        ('A', 'B', 4),
        ('A', 'C', 1),
        ('C', 'B', 2),
        ('B', 'D', 1),
        ('C', 'D', 5),
        ('D', 'E', 3),
        ('B', 'E', 7)
    ]
    
    source = 'A'
    
    if has_negative_edge(edges):
        print("INVALID GRAPH")
        return
        
    distances = shortest_paths(edges, source)
    
    # Print sorted "NODE: DISTANCE" lines
    max_dist = -1
    for node in sorted(distances.keys()):
        dist = distances[node]
        print(f"{node}: {dist}")
        if dist > max_dist:
            max_dist = dist
            
    print(f"MAX: {max_dist}")

if __name__ == "__main__":
    main()
