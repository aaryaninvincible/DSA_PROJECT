# utils/visualization.py
import matplotlib.pyplot as plt
import streamlit as st

def visualize_tree_operations(tree, data, operation):
    # This function would create more sophisticated tree visualizations
    # For now, we'll use the text-based visualization
    st.subheader("Tree Structure")
    tree_visual = tree.visualize()
    st.text(tree_visual)
    
    # Show traversal results
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.write("In-order:", tree.inorder_traversal())
    with col2:
        st.write("Pre-order:", tree.preorder_traversal())
    with col3:
        st.write("Post-order:", tree.postorder_traversal())