#!/usr/bin/env python3
"""Run a simple Tkinter desktop app that uses matplotlib for sorting and tree visualizers.
This is a minimal, extendable launcher.
"""
import tkinter as tk
from tkinter import ttk, messagebox
import random
import threading
import tracemalloc
import time

from adsa.visualizers.sorting_gui import SortingGUI
from adsa.visualizers.tree_gui import TreeGUI

def main():
    root = tk.Tk()
    root.title('ADSA Visualizer - Desktop')

    notebook = ttk.Notebook(root)
    notebook.pack(fill='both', expand=True)

    sort_frame = ttk.Frame(notebook)
    tree_frame = ttk.Frame(notebook)

    notebook.add(sort_frame, text='Sorting')
    notebook.add(tree_frame, text='Trees')

    SortingGUI(sort_frame)
    TreeGUI(tree_frame)

    root.mainloop()

if __name__ == '__main__':
    main()
