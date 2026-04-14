# ADSA Visualizer (Python)

A lightweight, ready-to-run Python project that visualizes sorting algorithms, searching algorithms, and basic tree traversals with step-by-step animation.

## Features included
- Sorting algorithms (generators): bubble, selection, insertion, merge, quick, heap
- Searching algorithms: linear, binary
- Tree visualizer: build complete binary tree and animate inorder/preorder/postorder visits
- Desktop GUI using Tkinter + matplotlib
- Empirical timing using `time.perf_counter()`
- Approximate memory measurement using `tracemalloc`
- Play / Pause / Step / Speed controls for sorting visualizer
- Simple input: type array, random generate

## Requirements
- Python 3.8+
- pip install -r requirements.txt

## Quick start
1. Create a virtual environment (recommended):
   ```
   python -m venv venv
   source venv/bin/activate   # or venv\Scripts\activate on Windows
   ```
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Run the desktop app:
   ```
   python run_desktop.py
   ```

This project is intended as a base — expand algorithms and add polish as you like.


## Added features
- Play/Pause toggle
- Step counter for comparisons & swaps
- Measure empirical time & memory (Measure button)
- Complexity panel showing theoretical Big-O for selected algorithm
