# app.py
import streamlit as st
import time
import random
import matplotlib.pyplot as plt
import numpy as np
from algorithms.sorting import *
from algorithms.searching import *
from algorithms.trees import *
from utils.visualization import *

# Configure the page
st.set_page_config(
    page_title="ADSA Visualization Tool",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .section-header {
        font-size: 1.8rem;
        color: #ff7f0e;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    .algorithm-info {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Header
    st.markdown('<h1 class="main-header">ADSA Algorithm Visualization Tool</h1>', unsafe_allow_html=True)
    
    # Sidebar for navigation
    st.sidebar.title("Navigation")
    app_mode = st.sidebar.selectbox("Choose Algorithm Category", 
                                    ["Sorting Algorithms", "Searching Algorithms", "Tree Operations"])
    
    # Input section
    st.sidebar.markdown("---")
    st.sidebar.header("Input Data")
    
    input_method = st.sidebar.radio("Input Method", 
                                   ["Manual Entry", "Random Generation", "Step-by-Step Input"])
    
    if input_method == "Manual Entry":
        input_data = st.sidebar.text_input("Enter numbers (comma separated)", "5, 2, 8, 1, 9, 3")
        data = [int(x.strip()) for x in input_data.split(",") if x.strip()]
    elif input_method == "Random Generation":
        size = st.sidebar.slider("Array Size", 5, 20, 10)
        data = random.sample(range(1, 100), size)
    else:  # Step-by-Step Input
        st.sidebar.info("Enter numbers one by one")
        num_count = st.sidebar.number_input("Number of elements", 1, 20, 5)
        data = []
        for i in range(num_count):
            num = st.sidebar.number_input(f"Element {i+1}", value=0)
            data.append(num)
    
    if not data:
        st.warning("Please provide input data")
        return
    
    st.sidebar.write("Current Data:", data)
    
    # Main content based on selection
    if app_mode == "Sorting Algorithms":
        show_sorting_algorithms(data)
    elif app_mode == "Searching Algorithms":
        show_searching_algorithms(data)
    elif app_mode == "Tree Operations":
        show_tree_operations(data)

def show_sorting_algorithms(data):
    st.markdown('<h2 class="section-header">Sorting Algorithms</h2>', unsafe_allow_html=True)
    
    # Algorithm selection
    sort_algo = st.selectbox("Select Sorting Algorithm", 
                            ["Bubble Sort", "Selection Sort", "Insertion Sort", 
                             "Merge Sort", "Quick Sort", "Heap Sort"])
    
    # Algorithm information
    show_algorithm_info(sort_algo, "sorting")
    
    # Visualization
    if st.button("Start Sorting"):
        sorting_placeholder = st.empty()
        chart_placeholder = st.empty()
        stats_placeholder = st.empty()
        
        # Create a copy to preserve original data
        arr = data.copy()
        
        # Initialize sorting algorithm
        if sort_algo == "Bubble Sort":
            generator = bubble_sort(arr)
        elif sort_algo == "Selection Sort":
            generator = selection_sort(arr)
        elif sort_algo == "Insertion Sort":
            generator = insertion_sort(arr)
        elif sort_algo == "Merge Sort":
            generator = merge_sort(arr)
        elif sort_algo == "Quick Sort":
            generator = quick_sort(arr)
        elif sort_algo == "Heap Sort":
            generator = heap_sort(arr)
        
        # Animation loop
        comparisons = 0
        swaps = 0
        start_time = time.time()
        
        for step_arr, comp, swap, description in generator:
            comparisons += comp
            swaps += swap
            
            # Update visualization
            with sorting_placeholder.container():
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("Current State")
                    st.write(step_arr)
                    
                with col2:
                    st.subheader("Step Description")
                    st.info(description)
            
            # Update chart
            fig, ax = plt.subplots(figsize=(10, 4))
            bars = ax.bar(range(len(step_arr)), step_arr, color='lightblue')
            
            # Highlight recently swapped elements
            if swap > 0:
                # This would need to be tracked in the algorithm
                pass
                
            ax.set_title(f"{sort_algo} - Step Visualization")
            ax.set_xlabel("Index")
            ax.set_ylabel("Value")
            chart_placeholder.pyplot(fig)
            plt.close(fig)
            
            # Update stats
            elapsed_time = time.time() - start_time
            with stats_placeholder.container():
                col1, col2, col3 = st.columns(3)
                col1.metric("Comparisons", comparisons)
                col2.metric("Swaps", swaps)
                col3.metric("Time (s)", f"{elapsed_time:.2f}")
            
            time.sleep(0.5)  # Control animation speed
        
        st.success("Sorting Completed!")
        st.balloons()

def show_searching_algorithms(data):
    st.markdown('<h2 class="section-header">Searching Algorithms</h2>', unsafe_allow_html=True)
    
    # Sort data first for binary search
    sorted_data = sorted(data.copy())
    st.write("Sorted Data (for Binary Search):", sorted_data)
    
    # Algorithm selection
    search_algo = st.selectbox("Select Searching Algorithm", 
                              ["Linear Search", "Binary Search"])
    
    # Target input
    target = st.number_input("Enter target value to search", value=data[0] if data else 0)
    
    show_algorithm_info(search_algo, "searching")
    
    if st.button("Start Searching"):
        search_placeholder = st.empty()
        chart_placeholder = st.empty()
        stats_placeholder = st.empty()
        
        comparisons = 0
        start_time = time.time()
        
        if search_algo == "Linear Search":
            generator = linear_search(data, target)
            search_data = data
        else:  # Binary Search
            generator = binary_search(sorted_data, target)
            search_data = sorted_data
        
        found_index = -1
        
        for current_index, comp, description in generator:
            comparisons += comp
            
            with search_placeholder.container():
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("Current State")
                    st.write(f"Searching in: {search_data}")
                    st.write(f"Current index: {current_index}")
                    
                with col2:
                    st.subheader("Step Description")
                    st.info(description)
            
            # Visualization
            fig, ax = plt.subplots(figsize=(10, 4))
            colors = ['lightblue'] * len(search_data)
            
            if current_index >= 0 and current_index < len(search_data):
                colors[current_index] = 'red'  # Highlight current element
                if search_data[current_index] == target:
                    colors[current_index] = 'green'  # Found element
                    found_index = current_index
            
            bars = ax.bar(range(len(search_data)), search_data, color=colors)
            ax.set_title(f"{search_algo} - Current Index: {current_index}")
            ax.set_xlabel("Index")
            ax.set_ylabel("Value")
            chart_placeholder.pyplot(fig)
            plt.close(fig)
            
            # Stats
            elapsed_time = time.time() - start_time
            with stats_placeholder.container():
                col1, col2 = st.columns(2)
                col1.metric("Comparisons", comparisons)
                col2.metric("Time (s)", f"{elapsed_time:.2f}")
            
            time.sleep(0.7)
        
        if found_index != -1:
            st.success(f"Target {target} found at index {found_index}!")
        else:
            st.error(f"Target {target} not found in the array")

def show_tree_operations(data):
    st.markdown('<h2 class="section-header">Tree Operations</h2>', unsafe_allow_html=True)
    
    tree_type = st.selectbox("Select Tree Type", 
                            ["Binary Search Tree", "AVL Tree", "Binary Tree"])
    
    show_algorithm_info(tree_type, "tree")
    
    # Tree operations
    operation = st.radio("Select Operation", 
                        ["Build Tree", "Traversal", "Insert Node", "Delete Node"])
    
    if operation == "Build Tree":
        if st.button("Build Tree"):
            tree = BinarySearchTree()
            for value in data:
                tree.insert(value)
            
            visualize_tree_operations(tree, data, "Build Tree")
    
    elif operation == "Traversal":
        traversal_type = st.selectbox("Select Traversal Type", 
                                     ["In-order", "Pre-order", "Post-order", "Level-order"])
        
        if st.button("Perform Traversal"):
            tree = BinarySearchTree()
            for value in data:
                tree.insert(value)
            
            result = []
            if traversal_type == "In-order":
                result = tree.inorder_traversal()
                description = "Left -> Root -> Right"
            elif traversal_type == "Pre-order":
                result = tree.preorder_traversal()
                description = "Root -> Left -> Right"
            elif traversal_type == "Post-order":
                result = tree.postorder_traversal()
                description = "Left -> Right -> Root"
            else:  # Level-order
                result = tree.levelorder_traversal()
                description = "Level by level from root"
            
            col1, col2 = st.columns(2)
            with col1:
                st.subheader(f"{traversal_type} Traversal")
                st.write(f"Order: {description}")
                st.write("Result:", result)
            
            with col2:
                # Simple tree visualization
                st.subheader("Tree Structure")
                tree_visual = tree.visualize()
                st.text(tree_visual)
    
    elif operation in ["Insert Node", "Delete Node"]:
        node_value = st.number_input("Enter node value", value=data[0] if data else 0)
        
        if st.button(f"{operation}"):
            tree = BinarySearchTree()
            for value in data:
                tree.insert(value)
            
            if operation == "Insert Node":
                tree.insert(node_value)
                st.success(f"Node {node_value} inserted successfully!")
            else:  # Delete Node
                if tree.delete(node_value):
                    st.success(f"Node {node_value} deleted successfully!")
                else:
                    st.error(f"Node {node_value} not found in tree!")
            
            st.subheader("Updated Tree Structure")
            tree_visual = tree.visualize()
            st.text(tree_visual)

def show_algorithm_info(algorithm_name, category):
    st.markdown('<div class="algorithm-info">', unsafe_allow_html=True)
    st.subheader(f"About {algorithm_name}")
    
    info = get_algorithm_info(algorithm_name, category)
    
    st.write(f"**Description:** {info['description']}")
    st.write(f"**Time Complexity:** {info['time_complexity']}")
    st.write(f"**Space Complexity:** {info['space_complexity']}")
    st.write(f"**Use Cases:** {info['use_cases']}")
    
    st.markdown('</div>', unsafe_allow_html=True)

def get_algorithm_info(algorithm_name, category):
    # This would return detailed information about each algorithm
    info = {
        "description": "",
        "time_complexity": "",
        "space_complexity": "",
        "use_cases": ""
    }
    
    if category == "sorting":
        if algorithm_name == "Bubble Sort":
            info = {
                "description": "Repeatedly steps through the list, compares adjacent elements and swaps them if they are in the wrong order.",
                "time_complexity": "O(n²) worst and average case, O(n) best case",
                "space_complexity": "O(1)",
                "use_cases": "Educational purposes, small datasets, nearly sorted data"
            }
        # Add info for other sorting algorithms...
    
    elif category == "searching":
        if algorithm_name == "Linear Search":
            info = {
                "description": "Sequentially checks each element of the list until a match is found.",
                "time_complexity": "O(n)",
                "space_complexity": "O(1)",
                "use_cases": "Small datasets, unsorted data"
            }
        # Add info for other searching algorithms...
    
    elif category == "tree":
        if algorithm_name == "Binary Search Tree":
            info = {
                "description": "A binary tree where for each node, all elements in the left subtree are less than the node, and all elements in the right subtree are greater.",
                "time_complexity": "O(h) for search/insert/delete where h is height (O(log n) balanced, O(n) worst case)",
                "space_complexity": "O(n)",
                "use_cases": "Database indexing, file systems, sorting"
            }
    
    return info

if __name__ == "__main__":
    main()