import tkinter as tk
from tkinter import ttk
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import networkx as nx
import time
from adsa.trees.binary import build_complete_from_list, inorder_steps, preorder_steps, postorder_steps

class TreeGUI:
    def __init__(self, parent):
        self.parent = parent
        frm = ttk.Frame(parent)
        frm.pack(fill='both', expand=True, padx=8, pady=8)

        control = ttk.Frame(frm)
        control.pack(side='top', fill='x')
        ttk.Label(control, text='Nodes (comma):').pack(side='left')
        self.entry = ttk.Entry(control, width=30)
        self.entry.pack(side='left', padx=4)
        self.entry.insert(0, '8,4,12,2,6,10,14')

        ttk.Button(control, text='Inorder', command=lambda: self.visualize('inorder')).pack(side='left', padx=4)
        ttk.Button(control, text='Preorder', command=lambda: self.visualize('preorder')).pack(side='left', padx=4)
        ttk.Button(control, text='Postorder', command=lambda: self.visualize('postorder')).pack(side='left', padx=4)

        fig, self.ax = plt.subplots(figsize=(6,4))
        self.canvas = FigureCanvasTkAgg(fig, master=frm)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        self.fig = fig
        self.ax = self.fig.axes[0]

    def parse(self):
        txt = self.entry.get().strip()
        if not txt: return []
        try:
            return [int(x) for x in txt.split(',')]
        except:
            return []

    def build_graph(self, arr):
        root = build_complete_from_list(arr)
        G = nx.DiGraph()
        pos = {}
        if root is None:
            return G, pos, None
        # BFS to collect positions
        q = [(root, 0, 0.0)]
        seen = []
        while q:
            node, depth, x = q.pop(0)
            seen.append(node)
            G.add_node(node.val)
            pos[node.val] = (x, -depth)
            if node.left:
                G.add_edge(node.val, node.left.val)
                q.append((node.left, depth+1, x-1/(2**(depth+1))))
            if node.right:
                G.add_edge(node.val, node.right.val)
                q.append((node.right, depth+1, x+1/(2**(depth+1))))
        return G, pos, root

    def visualize(self, mode):
        arr = self.parse()
        if not arr:
            return
        G, pos, root = self.build_graph(arr)
        steps = []
        if mode == 'inorder':
            steps = list(inorder_steps(root))
        elif mode == 'preorder':
            steps = list(preorder_steps(root))
        else:
            steps = list(postorder_steps(root))
        self.ax.clear()
        nx.draw(G, pos=pos, with_labels=True, node_color='lightblue', ax=self.ax)
        self.canvas.draw_idle()
        for s in steps:
            if s['type']=='visit':
                node = s['node']
                # redraw with highlight
                self.ax.clear()
                colors = []
                for n in G.nodes():
                    colors.append('orange' if n==node else 'lightblue')
                nx.draw(G, pos=pos, with_labels=True, node_color=colors, ax=self.ax)
                self.canvas.draw_idle()
                time.sleep(0.7)
        # final redraw
        self.ax.clear()
        nx.draw(G, pos=pos, with_labels=True, node_color='lightgreen', ax=self.ax)
        self.canvas.draw_idle()
