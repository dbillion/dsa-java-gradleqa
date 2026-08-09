"""
Shared helpers for the single-path (non-comparison) DSA videos, built on the
manim-dsa-single-path skill. Adds graph/tree node-and-edge helpers on top of
dsa_style's array (cube-row) helpers, which this module also re-exports.
"""
from manim import *
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight)

NODE_COLOR = "#3a3f4b"


def make_graph(axes, positions, edges):
    """
    Create labeled 3D graph nodes and lines connecting the specified node pairs.
    
    Parameters:
        axes: Coordinate system used to place the graph elements.
        positions (dict): Maps node identifiers to their 3D coordinate positions.
        edges (list): Pairs of node identifiers defining the connections.
    
    Returns:
        tuple: A node dictionary and a VGroup containing the connecting lines.
    """
    nodes = {}
    for nid, pos in positions.items():
        dot = Sphere(radius=0.18, fill_color=NODE_COLOR, fill_opacity=0.95, resolution=(8, 8))
        dot.move_to(axes.c2p(*pos))
        lbl = Text(str(nid), color=WHITE).scale(0.32)
        lbl.rotate(90 * DEGREES, axis=RIGHT)
        lbl.move_to(axes.c2p(*pos) + OUT * 0.35)
        nodes[nid] = VGroup(dot, lbl)
    lines = VGroup()
    for a, b in edges:
        line = Line3D(nodes[a][0].get_center(), nodes[b][0].get_center(),
                      color=WHITE, thickness=0.01)
        lines.add(line)
    return nodes, lines


def make_tree(axes, tree_positions, edges):
    """
    Create a labeled 3D tree graph from node positions and edges.
    
    Parameters:
        tree_positions (dict): Mapping of node identifiers to 3D coordinates, with the root at the highest y-coordinate.
        edges (iterable): Pairs of node identifiers specifying the tree connections.
    
    Returns:
        tuple: A node dictionary and a group of connecting edges.
    """
    return make_graph(axes, tree_positions, edges)


def make_vertical_stack(axes, values, cube_size=0.5):
    """
    Create a vertically oriented stack of labeled cubes.
    
    Parameters:
        axes: Coordinate axes used to position the stack.
        values: Values displayed beside the cubes from bottom to top.
        cube_size (float): Side length of each cube.
    
    Returns:
        tuple: A pair containing the cube group and the corresponding label group.
    """
    cubes = VGroup()
    labels = VGroup()
    for i, v in enumerate(values):
        c = Cube(side_length=cube_size, fill_color=CUBE_COLOR, fill_opacity=0.9, stroke_color=WHITE)
        c.move_to(axes.c2p(0, i, 0))
        lbl = Text(str(v), color=WHITE).scale(0.3)
        lbl.rotate(90 * DEGREES, axis=RIGHT)
        lbl.next_to(c, RIGHT, buff=0.15)
        cubes.add(c)
        labels.add(lbl)
    return cubes, labels
