# Graph Coloring using Backtracking 

import os

class GraphColoring:
    def __init__(self, V, K, edges):
        self.V = V
        self.K = K
        self.graph = [[0]*V for _ in range(V)]
        self.color = [0]*V

        # build adjacency matrix from edge list
        for u, v in edges:
            self.graph[u][v] = 1
            self.graph[v][u] = 1

    def is_safe(self, v, c):
        for i in range(self.V):
            if self.graph[v][i] == 1 and self.color[i] == c:
                return False
        return True

    def solve(self, v):
        if v == self.V:
            return True

        for c in range(1, self.K + 1):
            if self.is_safe(v, c):
                self.color[v] = c

                if self.solve(v + 1):
                    return True

                self.color[v] = 0

        return False

    def get_solution(self):
        if self.solve(0):
            return True, self.color
        else:
            return False, []


def run_case(case_no, V, M, K, edges):
    gc = GraphColoring(V, K, edges)
    possible, colors = gc.get_solution()

    print(f"Case#{case_no} Output:")
    if possible:
        print(f"Coloring Possible with {K} Colors")
        print(f"Color Assignment: {colors}")
    else:
        print(f"Coloring Not Possible with {K} Colors")
    print()


def main():
    file_path = os.path.join(os.path.dirname(__file__), "input.txt")

    with open(file_path, "r") as f:
        lines = f.readlines()

    i = 0
    case_no = 1

    while i < len(lines):
        if lines[i].strip() == "":
            i += 1
            continue

        V, M, K = map(int, lines[i].split())
        i += 1

        edges = []
        for _ in range(M):
            u, v = map(int, lines[i].split())
            edges.append((u, v))
            i += 1

        run_case(case_no, V, M, K, edges)
        case_no += 1


if __name__ == "__main__":
    main()
