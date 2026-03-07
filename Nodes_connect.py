def maximum_saving(input_network: str) -> int:
    rows = input_network.strip().split()
    matrix = []

    for row in rows:
        line = []
        for val in row.split(','):
            val = val.strip()
            if val == '-' or val == '':
                line.append(None)
            else:
                line.append(int(val))
        matrix.append(line)

    n = len(matrix)
    print(matrix)

    total_cost = 0
    edges = []

    for i in range(n):
        for j in range(i + 1, n):
            if matrix[i][j] != None:
                weight = (matrix[i][j])
                total_cost += weight
                edges.append((weight, i , j))

    edges.sort()

    parent = list(range(n))
    rank = [0] * n
    # print(rank)

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]
    
    def union(x, y):
        root_x = find(x)
        root_y = find(y)

        if root_x == root_y:
            return False
        
        # if rank[root_x] < rank[root_y]:
        parent[root_x] = root_y
        # else:
        #     parent[root_y] = root_x
        #     if rank[root_x] == rank[root_y]:
        #         rank[root_x] += 1

        return True
    
    mst_cost = 0
    edges_used = 0

    for weight, u, v in edges:
        if union(u, v):
            mst_cost += weight
            edges_used += 1
            # if edges_used == n - 1:
            #     break
    
    max_saving = total_cost - mst_cost
    return max_saving


input_network = '''
-,14,10,19,-,-,-
14,-,-,15,18,-,-
10,-,-,26,-,29,-
19,15,26,-,16,17,21
-,18,-,16,-,-,9
-,-,29,17,-,-,25
-,-,-,21,9,25,-
'''

max_saving = maximum_saving(input_network)
print(max_saving)