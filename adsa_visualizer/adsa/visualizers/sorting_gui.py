import tkinter as tk
from tkinter import ttk, simpledialog
import matplotlib
matplotlib.use('TkAgg')
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import threading, time, tracemalloc
import numpy as np

from adsa.sorting.generators import *
from adsa.searching.searches import linear_search_steps, binary_search_steps

class SortingGUI:
    def __init__(self, parent):
        self.parent = parent
        frm = ttk.Frame(parent)
        frm.pack(fill='both', expand=True, padx=8, pady=8)

        control_frame = ttk.Frame(frm)
        control_frame.pack(side='top', fill='x')

        ttk.Label(control_frame, text='Algorithm:').pack(side='left')
        self.alg_var = tk.StringVar(value='insertion')
        alg_menu = ttk.Combobox(control_frame, textvariable=self.alg_var, values=['bubble','selection','insertion','merge','quick','heap'])
        alg_menu.pack(side='left', padx=4)

        ttk.Label(control_frame, text='Array:').pack(side='left', padx=(10,0))
        self.entry = ttk.Entry(control_frame, width=30)
        self.entry.pack(side='left', padx=4)
        self.entry.insert(0, '5,3,8,1,2')

        ttk.Button(control_frame, text='Random', command=self.randomize).pack(side='left', padx=4)
        ttk.Button(control_frame, text='Start', command=self.start).pack(side='left', padx=4)
        ttk.Button(control_frame, text='Step', command=self.step_once).pack(side='left', padx=4)
        ttk.Button(control_frame, text='Reset', command=self.reset).pack(side='left', padx=4)

        ttk.Label(control_frame, text='Speed(ms):').pack(side='left', padx=(10,0))
        self.speed = tk.IntVar(value=200)
        ttk.Scale(control_frame, from_=20, to=1000, variable=self.speed, orient='horizontal').pack(side='left', padx=4)

        # Matplotlib figure
        fig, self.ax = plt.subplots(figsize=(6,3))
        self.fig = fig
        self.canvas = FigureCanvasTkAgg(fig, master=frm)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)

        self.steps = []
        self.step_index = 0
        self.running = False
        self.thread = None

    def parse_array(self):
        text = self.entry.get().strip()
        if not text:
            return []
        try:
            return [int(x) for x in text.split(',')]
        except:
            return []

    def randomize(self):
        arr = list(np.random.choice(range(1,101), 10, replace=False))
        self.entry.delete(0, 'end')
        self.entry.insert(0, ','.join(map(str,arr)))

    def get_generator(self, alg_name, arr):
        if alg_name == 'bubble': return bubble_sort_steps(arr)
        if alg_name == 'selection': return selection_sort_steps(arr)
        if alg_name == 'insertion': return insertion_sort_steps(arr)
        if alg_name == 'merge': return merge_sort_steps(arr)
        if alg_name == 'quick': return quick_sort_steps(arr)
        if alg_name == 'heap': return heap_sort_steps(arr)
        return insertion_sort_steps(arr)

    def prepare_steps(self):
        arr = self.parse_array()
        gen = self.get_generator(self.alg_var.get(), arr)
        self.steps = list(gen)
        self.step_index = 0
        self.draw_current()

    def draw_current(self):
        self.ax.clear()
        if not self.steps:
            self.canvas.draw_idle()
            return
        state = self.steps[self.step_index]
        arr = state['array']
        bars = self.ax.bar(range(len(arr)), arr, align='edge')
        title = state.get('desc','')
        self.ax.set_title(f"Step {self.step_index}/{len(self.steps)-1}: {title}")
        # highlight indices
        if 'i' in state:
            i = state['i']
            if 0 <= i < len(bars): bars[i].set_color('C1')
        if 'j' in state:
            j = state['j']
            if 0 <= j < len(bars): bars[j].set_color('C2')
        self.canvas.draw_idle()

    def start(self):
        if not self.steps:
            self.prepare_steps()
        if self.running:
            return
        self.running = True
        def run():
            while self.running and self.step_index < len(self.steps)-1:
                time.sleep(self.speed.get()/1000.0)
                self.step_index += 1
                self.draw_current()
            self.running = False
        self.thread = threading.Thread(target=run, daemon=True)
        self.thread.start()

    def step_once(self):
        if not self.steps:
            self.prepare_steps()
        if self.step_index < len(self.steps)-1:
            self.step_index += 1
            self.draw_current()

    def reset(self):
        self.running = False
        self.steps = []
        self.step_index = 0
        self.ax.clear()
        self.canvas.draw_idle()
