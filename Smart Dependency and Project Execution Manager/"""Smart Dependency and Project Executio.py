"""Smart Dependency and Project Execution Manager
Run: python dependency_manager.py   (Python 3.7+, no libraries needed)
"""
import random
import sys
import time
from collections import deque

sys.setrecursionlimit(20000)


class Graph:
    def __init__(self):
        self.adj = {}  # task -> list of tasks that depend on it

    def add_task(self, task):
        self.adj.setdefault(task, [])

    def add_dependency(self, before, after):
        self.add_task(before)
        self.add_task(after)
        if after not in self.adj[before]:
            self.adj[before].append(after)

    def kahn(self):
        """BFS topological sort. Returns (order, tasks blocked by a cycle)."""
        indegree = {t: 0 for t in self.adj}
        for t in self.adj:
            for nxt in self.adj[t]:
                indegree[nxt] += 1

        queue = deque(t for t in self.adj if indegree[t] == 0)
        order = []
        while queue:
            t = queue.popleft()
            order.append(t)
            for nxt in self.adj[t]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    queue.append(nxt)

        blocked = [t for t in self.adj if indegree[t] > 0]
        return order, blocked

    def dfs(self):
        """DFS topological sort. Returns (order, cycle). cycle is None if valid."""
        WHITE, GRAY, BLACK = 0, 1, 2  # unvisited, in progress, finished
        color = {t: WHITE for t in self.adj}
        path, order = [], []

        def visit(t):
            color[t] = GRAY
            path.append(t)
            for nxt in self.adj[t]:
                if color[nxt] == GRAY:  # back edge = cycle
                    return path[path.index(nxt):] + [nxt]
                if color[nxt] == WHITE:
                    cycle = visit(nxt)
                    if cycle:
                        return cycle
            path.pop()
            color[t] = BLACK
            order.append(t)
            return None

        for t in self.adj:
            if color[t] == WHITE:
                cycle = visit(t)
                if cycle:
                    return [], cycle
        return order[::-1], None


def show_results(g):
    if not g.adj:
        print("No tasks yet.")
        return
    order, blocked = g.kahn()
    print("\n--- Kahn's Algorithm (BFS) ---")
    if blocked:
        print("Cycle detected. Tasks that cannot be scheduled:", ", ".join(blocked))
    else:
        print("Execution order:", " -> ".join(order))

    order, cycle = g.dfs()
    print("\n--- DFS ---")
    if cycle:
        print("Cycle detected:", " -> ".join(cycle))
    else:
        print("Execution order:", " -> ".join(order))


def sample(with_cycle=False):
    g = Graph()
    edges = [("Requirements", "Design"), ("Design", "Frontend"),
             ("Design", "Backend"), ("Frontend", "Testing"),
             ("Backend", "Testing"), ("Testing", "Deployment")]
    if with_cycle:
        edges.append(("Testing", "Design"))
    for a, b in edges:
        g.add_dependency(a, b)
    return g


def benchmark():
    random.seed(42)
    print(f"\n{'Tasks':>6} {'Edges':>7} {'Kahn (ms)':>11} {'DFS (ms)':>10}")
    for n in (100, 500, 1000, 2500, 5000):
        g = Graph()
        for i in range(n):
            g.add_task(i)
        for i in range(n - 1):  # edges only go low -> high, so no cycles
            for _ in range(3):
                g.add_dependency(i, random.randint(i + 1, min(n - 1, i + 50)))
        times = []
        for algo in (g.kahn, g.dfs):
            start = time.perf_counter()
            for _ in range(10):
                algo()
            times.append((time.perf_counter() - start) * 100)  # avg ms
        edges = sum(len(v) for v in g.adj.values())
        print(f"{n:>6} {edges:>7} {times[0]:>11.3f} {times[1]:>10.3f}")
    print("\nBoth are O(V + E) time and O(V) extra space.")


def main():
    g = Graph()
    while True:
        print("""
===== Project Dependency Manager =====
1. Add task
2. Add dependency
3. View tasks and dependencies
4. Find execution order / check for cycles
5. Load sample project
6. Load sample project with a cycle
7. Compare performance
8. Clear all
0. Exit""")
        choice = input("Choice: ").strip()
        if choice == "1":
            name = input("Task name: ").strip()
            if name:
                g.add_task(name)
                print("Added.")
            else:
                print("Name cannot be empty.")
        elif choice == "2":
            a = input("Task that must happen first: ").strip()
            b = input("Task that depends on it: ").strip()
            if a and b:
                g.add_dependency(a, b)
                print(f"Added: {a} -> {b}")
            else:
                print("Names cannot be empty.")
        elif choice == "3":
            if not g.adj:
                print("No tasks yet.")
            for t, nxt in g.adj.items():
                print(f"{t} -> {', '.join(nxt) if nxt else '(nothing)'}")
        elif choice == "4":
            show_results(g)
        elif choice == "5":
            g = sample()
            print("Sample loaded.")
        elif choice == "6":
            g = sample(with_cycle=True)
            print("Sample with cycle loaded.")
        elif choice == "7":
            benchmark()
        elif choice == "8":
            g = Graph()
            print("Cleared.")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()