# 32 Road Networks: Fastest Python Shortest Paths

[![make.fun](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/moraclem/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/moraclem/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Multi-source Dijkstra over up to 32 directed road maps per run, tuned for
least CPU time in pure Python. The input separators become commas so the
C scanner behind the standard library's JSON support parses every integer
in one pass (with a plain split-and-convert fallback). Roads are packed
into single integers and heap entries carry distance and node in one
integer, so relaxation is a single addition and comparison, using the C
heap implementation directly instead of compiling the Python heap module
on every run. Maps adapt to their shape: dense small maps keep only the
cheapest parallel road per ordered pair in a matrix, small-weight maps
use a circular bucket queue keyed by distance, all-zero maps are a plain
reachability walk, and everything else runs the packed binary heap. On
this machine the full process, startup included, runs the public practice
test in about 0.69x the time of a plain adjacency-list Dijkstra over the
Python heap module, and about 0.56x on a dense test of 60,000 roads.

Run it the way the grader does, with the input directory holding one `.in`
file and an output directory for the matching `.out` file:

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```
