
# goit-algo-fp — Final Project Starter

## Setup
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Mac/Linux: source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Quick run
```bash
python -m tasks.task1_linked_list.demo
python -m tasks.task2_pythagoras_tree.demo --depth 7
python -m tasks.task3_dijkstra_heap.demo
python -m tasks.task4_heap_viz.demo
python -m tasks.task5_traversal_viz.demo --mode bfs
python -m tasks.task5_traversal_viz.demo --mode dfs
python -m tasks.task6_greedy_dp.demo --budget 100
python -m tasks.task7_monte_carlo.demo --trials 200000
```

Add screenshots of visualizations to `figures/` and extend conclusions for Task 7.


---

## Tests
Install deps (see above), then run:
```bash
python -m pip install -r requirements.txt
pytest -q
```

## Task mapping
- Task 1 — `tasks/task1_linked_list/` (reverse/sort/merge) + tests in `tests/test_task1.py`.
- Task 2 — `tasks/task2_pythagoras_tree/` (Pythagoras tree, `--depth`).
- Task 3 — `tasks/task3_dijkstra_heap/` (Dijkstra with binary heap) + `tests/test_dijkstra.py`.
- Task 4 — `tasks/task4_heap_viz/` (Binary heap visualization).
- Task 5 — `tasks/task5_traversal_viz/` (BFS/DFS visualization; stack/queue; no recursion).
- Task 6 — `tasks/task6_greedy_dp/` (greedy vs dynamic) with `demo.py`.
- Task 7 — `tasks/task7_monte_carlo/` (Monte Carlo vs theory) + `tests/test_montecarlo.py`.

> Add screenshots from visualization demos to `figures/` and summarize Task 7 conclusions in README.
