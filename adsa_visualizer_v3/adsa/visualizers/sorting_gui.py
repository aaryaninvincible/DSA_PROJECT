import tkinter as tk
from tkinter import ttk, simpledialog, messagebox
import matplotlib
matplotlib.use('TkAgg')
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import threading, time, tracemalloc
import numpy as np
import statistics

from adsa.sorting.generators import *
from adsa.searching.searches import linear_search_steps, binary_search_steps

COMPLEXITIES = {
    'bubble': {'best':'O(n)', 'avg':'O(n^2)', 'worst':'O(n^2)', 'space':'O(1)'},
    'selection': {'best':'O(n^2)', 'avg':'O(n^2)', 'worst':'O(n^2)', 'space':'O(1)'},
    'insertion': {'best':'O(n)', 'avg':'O(n^2)', 'worst':'O(n^2)', 'space':'O(1)'},
    'merge': {'best':'O(n log n)', 'avg':'O(n log n)', 'worst':'O(n log n)', 'space':'O(n)'},
    'quick': {'best':'O(n log n)', 'avg':'O(n log n)', 'worst':'O(n^2)', 'space':'O(log n)'},
    'heap': {'best':'O(n log n)', 'avg':'O(n log n)', 'worst':'O(n log n)', 'space':'O(1)'},
}

class SortingGUI:
    def __init__(self, parent):
        self.parent = parent
        frm = ttk.Frame(parent)
        frm.pack(fill='both', expand=True, padx=8, pady=8)

        control_frame = ttk.Frame(frm)
        control_frame.pack(side='top', fill='x')

        ttk.Label(control_frame, text='Algorithm:').pack(side='left')
        self.alg_var = tk.StringVar(value='insertion')
        alg_menu = ttk.Combobox(control_frame, textvariable=self.alg_var, values=['bubble','selection','insertion','merge','quick','heap'], state='readonly', width=12)
        alg_menu.pack(side='left', padx=4)

        ttk.Label(control_frame, text='Array:').pack(side='left', padx=(10,0))
        self.entry = ttk.Entry(control_frame, width=30)
        self.entry.pack(side='left', padx=4)
        self.entry.insert(0, '5,3,8,1,2')

        ttk.Button(control_frame, text='Random', command=self.randomize).pack(side='left', padx=4)
        self.play_btn = ttk.Button(control_frame, text='Play', command=self.play_pause)
        self.play_btn.pack(side='left', padx=4)
        ttk.Button(control_frame, text='Step', command=self.step_once).pack(side='left', padx=4)
        ttk.Button(control_frame, text='Reset', command=self.reset).pack(side='left', padx=4)
        ttk.Button(control_frame, text='Measure', command=self.measure).pack(side='left', padx=4)

        ttk.Label(control_frame, text='Speed(ms):').pack(side='left', padx=(10,0))
        self.speed = tk.IntVar(value=200)
        ttk.Scale(control_frame, from_=20, to=1000, variable=self.speed, orient='horizontal').pack(side='left', padx=4)

        # Info frame
        info = ttk.Frame(frm)
        info.pack(side='top', fill='x', pady=(6,0))
        self.comp_var = tk.StringVar(value='Comparisons: 0')
        self.swap_var = tk.StringVar(value='Swaps: 0')
        self.time_var = tk.StringVar(value='Time(ms): -')
        self.mem_var = tk.StringVar(value='Mem(kiB): -')
        self.complexity_var = tk.StringVar(value='Complexity: -')

        ttk.Label(info, textvariable=self.comp_var).pack(side='left', padx=8)
        ttk.Label(info, textvariable=self.swap_var).pack(side='left', padx=8)
        ttk.Label(info, textvariable=self.time_var).pack(side='left', padx=8)
        ttk.Label(info, textvariable=self.mem_var).pack(side='left', padx=8)
        ttk.Label(info, textvariable=self.complexity_var).pack(side='left', padx=8)

        # Matplotlib figure
        fig, self.ax = plt.subplots(figsize=(6,3))
        self.fig = fig
        self.canvas = FigureCanvasTkAgg(fig, master=frm)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)

        self.steps = []
        self.step_index = 0
        self.running = False
        self.thread = None
        self.comparisons = 0
        self.swaps = 0

    def parse_array(self):
        text = self.entry.get().strip()
        if not text:
            return []
        try:
            return [int(x) for x in text.split(',') if x!='']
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
        if not arr:
            messagebox.showinfo('Input required', 'Please provide an array (comma separated integers).')
            return
        gen = self.get_generator(self.alg_var.get(), arr)
        # reset counters
        self.comparisons = 0
        self.swaps = 0
        # materialize steps
        self.steps = list(gen)
        self.step_index = 0
        self.update_complexity_display()
        self.draw_current()

    def update_complexity_display(self):
        alg = self.alg_var.get()
        c = COMPLEXITIES.get(alg, {})
        text = f"{alg}: best {c.get('best','-')}, avg {c.get('avg','-')}, worst {c.get('worst','-')} | space {c.get('space','-')}"
        self.complexity_var.set('Complexity: ' + text)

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
        # highlight indices and update counters heuristically
        if state.get('type') == 'compare':
            self.comparisons += 1
        if state.get('type') == 'swap' or state.get('type')=='move' or state.get('type')=='insert':
            self.swaps += 1
        # show counters
        self.comp_var.set(f'Comparisons: {self.comparisons}')
        self.swap_var.set(f'Swaps/Moves: {self.swaps}')
        # highlight indices
        if 'i' in state:
            i = state['i']
            if 0 <= i < len(bars): bars[i].set_color('C1')
        if 'j' in state:
            j = state['j']
            if 0 <= j < len(bars): bars[j].set_color('C2')
        self.canvas.draw_idle()

    def play_pause(self):
        if not self.steps:
            self.prepare_steps()
            if not self.steps:
                return
        if self.running:
            # pause
            self.running = False
            self.play_btn.config(text='Play')
            return
        # start
        self.running = True
        self.play_btn.config(text='Pause')
        def run():
            while self.running and self.step_index < len(self.steps)-1:
                time.sleep(self.speed.get()/1000.0)
                self.step_index += 1
                self.draw_current()
            self.running = False
            self.play_btn.config(text='Play')
        self.thread = threading.Thread(target=run, daemon=True)
        self.thread.start()

    def step_once(self):
        if not self.steps:
            self.prepare_steps()
            if not self.steps:
                return
        if self.step_index < len(self.steps)-1:
            self.step_index += 1
            self.draw_current()

    def reset(self):
        self.running = False
        self.steps = []
        self.step_index = 0
        self.comparisons = 0
        self.swaps = 0
        self.comp_var.set('Comparisons: 0')
        self.swap_var.set('Swaps/Moves: 0')
        self.time_var.set('Time(ms): -')
        self.mem_var.set('Mem(kiB): -')
        self.ax.clear()
        self.canvas.draw_idle()

    def measure(self):
        # run algorithm on a copy without animation and measure time & memory
        arr = self.parse_array()
        if not arr:
            messagebox.showinfo('Input required', 'Please provide an array (comma separated integers).')
            return
        alg = self.alg_var.get()
        func = self.get_generator(alg, arr)
        # some generators are stateful; to measure, call algorithm implementation function directly by name
        # we'll run the generator fully and measure time and memory allocations
        tracemalloc.start()
        times = []
        mems = []
        for _ in range(3):
            tracemalloc.reset_peak()
            t0 = time.perf_counter()
            # materialize generator fully
            steps = list(self.get_generator(alg, arr))
            t1 = time.perf_counter()
            snapshot = tracemalloc.take_snapshot()
            peak = tracemalloc.get_traced_memory()[1]
            times.append((t1-t0)*1000.0)
            mems.append(peak/1024.0)
        tracemalloc.stop()
        self.time_var.set(f'Time(ms): {statistics.median(times):.2f}')
        self.mem_var.set(f'Mem(kiB): {statistics.median(mems):.1f}')
