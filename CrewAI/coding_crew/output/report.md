A summary of what you did to achieve the assignment and the final result:

1. **Created `solution.py`**:
   - Implemented `has_negative_edge(edges)` to check if any edge in the graph has a negative weight.
   - Implemented `shortest_paths(edges, source)` using Dijkstra's algorithm with Python's built-in `heapq` module and standard library collections (`defaultdict`).
   - Hardcoded the specified graph (`A->B(4), A->C(1), C->B(2), B->D(1), C->D(5), D->E(3), B->E(7)`).
   - Added validation check: if `has_negative_edge` is `True`, it prints `"INVALID GRAPH"` and terminates; otherwise, it computes distances from source `'A'`, prints them in sorted `NODE: DISTANCE` format, and outputs `MAX: <largest distance>`.

2. **Ran the Python File & Checked Output**:
   Executed the script in the sandbox and obtained the correct expected output:
   ```
   A: 0
   B: 3
   C: 1
   D: 4
   E: 7
   MAX: 7
   ```

3. **Reasoning on Weight Change (C->D from 5 to 0)**:
   - *Current paths & distances*:
     - `A -> C`: weight 1
     - `C -> B`: weight 2 (Path to B: A->C->B = 1 + 2 = 3)
     - `B -> D`: weight 1 (Path to D via B: A->C->B->D = 1 + 2 + 1 = 4)
     - Direct `C -> D`: weight 5 (Path to D via C: A->C->D = 1 + 5 = 6, which is suboptimal compared to 4)
   - *If C->D changes weight from 5 to 0*:
     - The path `A -> C -> D` would have a total weight of $1 + 0 = 1$.
     - Previously, the shortest path to `D` was `A -> C -> B -> D` with distance $4$. Now, going directly from `C` to `D` with weight $0$ gives `D` a distance of $1$.
     - Furthermore, `D -> E` has weight $3$, so the path to `E` via `D` (`A -> C -> D -> E`) would become $1 + 0 + 3 = 4$, which is shorter than the previous shortest path to `E` ($7$).
     - Therefore, **yes, shortest paths to both D and E would change**.