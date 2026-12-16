# Smart Dependency and Project Execution Manager

Schedules tasks based on their dependencies using topological sorting, and detects circular dependencies.

## Problem statement

Develop a project dependency management system that schedules tasks based on their dependencies and execution order. Tasks are vertices and dependencies are directed edges. Implement topological sorting using BFS (Kahn's Algorithm) and DFS, identify cycles, and analyse the performance of both approaches.

## Features

- Add tasks and dependencies
- Find a valid execution order with Kahn's Algorithm or DFS
- Detect circular dependencies
- Compare both algorithms on graphs of 100 to 5,000 tasks
- Command-line version in Python and a visual version in the browser

## Files

| File | Description |
|---|---|
| `dependency_manager.py` | Python command-line application |
| `dependency_ui.html` | Browser UI, with the same algorithms written in JavaScript |
| `README.md` | Project documentation |

## How to run

**Python version** (Python 3.7+, no libraries needed)

```bash
python3 dependency_manager.py
```

On Windows, use `python` instead of `python3`.

**UI version**

Double-click `dependency_ui.html` to open it in a browser. No installation needed.

## Usage (Python menu)

| Option | Action |
|---|---|
| 1 | Add a task |
| 2 | Add a dependency |
| 3 | View tasks and dependencies |
| 4 | Find execution order / check for cycles |
| 5 | Load sample project |
| 6 | Load sample project with a cycle |
| 7 | Compare performance |
| 8 | Clear all |
| 0 | Exit |

## Example

```
Requirements -> Design -> Frontend --+
                   |                 +--> Testing -> Deployment
                   +----> Backend ---+
```

- **Kahn's:** Requirements -> Design -> Frontend -> Backend -> Testing -> Deployment
- **DFS:** Requirements -> Design -> Backend -> Frontend -> Testing -> Deployment

Both orders are valid, because Frontend and Backend do not depend on each other.

If `Testing -> Design` is added, DFS reports: `Design -> Frontend -> Testing -> Design`

## Algorithms

### Kahn's Algorithm (BFS)

1. Count the incoming edges (indegree) of every task.
2. Put all tasks with indegree 0 in a queue.
3. Remove a task from the queue, add it to the order, and decrease the indegree of the tasks that depend on it.
4. Add any task whose indegree becomes 0 to the queue.
5. If some tasks are never processed, the graph has a cycle.

### DFS

1. Mark every task as unvisited.
2. Start a DFS from each unvisited task and mark it as in progress.
3. Reaching a task that is still in progress means there is a cycle.
4. When all of a task's neighbours are finished, mark it as done and append it to a list.
5. Reverse the list to get the execution order.

## Performance analysis

V = number of tasks, E = number of dependencies.

| | Kahn's (BFS) | DFS |
|---|---|---|
| Time | O(V + E) | O(V + E) |
| Extra space | O(V) | O(V) |
| Data structure | Queue + indegree map | Recursion stack + state map |
| Cycle output | Tasks that cannot be scheduled (including those downstream of a cycle) | One actual cycle path |

Both scale linearly. Measured times depend on the machine; use option 7 to run the comparison.

## Limitations

- Data is not saved after the program or page is closed.
- The Python DFS is recursive, so extremely long dependency chains can hit the recursion limit.
- DFS stops at the first cycle it finds.
