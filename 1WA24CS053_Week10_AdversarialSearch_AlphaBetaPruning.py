def max_value(depth, node_index, alpha, beta, values, max_depth):
    if depth == max_depth:
        return values[node_index]

    v = float('-inf')
    for i in range(2):
        child = node_index * 2 + i
        val = min_value(depth + 1, child, alpha, beta, values, max_depth)
        v = max(v, val)
        if v >= beta:
            print(f"Pruned at MAX node (depth={depth}, index={node_index}) since v={v} >= beta={beta}")
            return v
        alpha = max(alpha, v)
    return v


def min_value(depth, node_index, alpha, beta, values, max_depth):
    if depth == max_depth:
        return values[node_index]

    v = float('inf')
    for i in range(2):
        child = node_index * 2 + i
        val = max_value(depth + 1, child, alpha, beta, values, max_depth)
        v = min(v, val)
        if v <= alpha:
            print(f"Pruned at MIN node (depth={depth}, index={node_index}) since v={v} <= alpha={alpha}")
            return v
        beta = min(beta, v)
    return v


def alpha_beta_search(values, max_depth):
    return max_value(0, 0, float('-inf'), float('inf'), values, max_depth)


leaf_values = [10, 9, 14, 18, 5, 4, 50, 3]
tree_depth = 3

print("Leaf values:", leaf_values)
optimal_value = alpha_beta_search(leaf_values, tree_depth)
print("Optimal value at root node:", optimal_value)
