# Algorithm Complexity Analysis

| Function | Time Complexity | Space Complexity | Reason |
| :--- | :--- | :--- | :--- |
| `binary_search` | O(log n) | O(1) | Halves the search range on each iteration using only constant index variables. |
| `merge_sort` | O(n log n) | O(n) | Splits the list into log n levels and merges all n elements into new lists at each level. |
| `find_duplicates` | O(n + d log d) | O(n) | Scans n IDs once using O(1) set lookups, then sorts the d unique duplicate IDs. |
| `top_k_heaviest` | O(n log n) | O(n) | Sorts all n `(parcel_id, weight_kg)` pairs using `merge_sort` and slices the top k IDs. |
| `shortest_route` | O((V + E) log V) | O(V) | Dijkstra's algorithm with `heapq` pops each vertex and relaxes each road edge via a min-heap. |
