def maximum_saving(input_network: str) -> int:
    # Parse the input network matrix
    lines = input_network.strip().split('\n')
    matrix = []
    for line in lines:
        row = []
        for val in line.split(','):
            val = val.strip()
            if val == '-' or val == '':
                row.append(None)
            else:
                row.append(int(val))
        matrix.append(row)
        # print(matrix)
    n = len(matrix)

    # Calculate total cost of the network
    total_cost = 0
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            if matrix[i][j] is not None:
                total_cost += matrix[i][j]
                edges.append((matrix[i][j], i, j))
                print(edges)


    # Use Kruskal's algorithm to find minimum spanning tree
    edges.sort()
    print("\n",edges)

    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        px, py = find(x), find(y)
        if px == py:
            return False
        parent[px] = py
        return True

    mst_cost = 0
    for cost, u, v in edges:
        if union(u, v):
            mst_cost += cost

    max_saving = total_cost - mst_cost
    return max_saving

input_network = '''
-,14,10,19,-,-,-
14,-,-,15,18,-,-
10,-,-,26,,29,-
19,15,26,-,16,17,21
-,18,-,16,-,-,9
-,-,29,17,-,-,25
-,-,-,21,9,25,-
'''

max_saving = maximum_saving(input_network)
print(max_saving)