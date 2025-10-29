graph = {
    1: [2, 5],
    2: [1, 3, 4, 5],
    3: [2, 4, 6],
    4: [2, 3, 5, 6],
    5: [1, 2, 4, 6],
    6: [3, 4, 5]
}

all_colors = ['Red', 'Orange', 'Yellow', 'Green', 'Blue', 'Violet']
color_assignment = {}

def is_valid(node, color):
    for neighbor in graph[node]:
        if neighbor in color_assignment and color_assignment[neighbor] == color:
            return False
    return True

def backtrack(node_index, nodes, colors):
    if node_index == len(nodes):
        return True

    node = nodes[node_index]
    for color in colors:
        if is_valid(node, color):
            color_assignment[node] = color
            if backtrack(node_index + 1, nodes, colors):
                return True
            color_assignment.pop(node)
    return False

nodes = list(graph.keys())
solution_found = False

for num_colors in range(1, len(all_colors) + 1):
    color_assignment.clear()
    colors = all_colors[:num_colors]
    print(f"Trying with {num_colors} color(s): {colors}")

    if backtrack(0, nodes, colors):
        solution_found = True
        print("\n Solution found using", num_colors, "color(s):")
        for node in sorted(color_assignment.keys()):
            print(f"Node {node} = {color_assignment[node]}")
        break
    else:
        print(" No solution with", num_colors, "color(s).\n")

if not solution_found:
    print("No solution found even with all available colors.")
