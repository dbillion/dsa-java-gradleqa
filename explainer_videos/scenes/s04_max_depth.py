"""
Q23: Max Depth of Binary Tree -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java maxDepth() (real, verbatim).
Sample test: root=1(left=2(left=4), right=3) -> depth 3  (AlgorithmsTest.Q23_maxDepth)
Solid: tree layout (nodes + edges, root at top), per single-path skill vocab.
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, ACCENT, GOOD, SCENE_SHIFT, fixed_title, code_panel, make_highlight
from graph_tree_style import make_graph

# tree: 1 -> (2, 3); 2 -> (4)
positions = {1: (1, 3, 0), 2: (0, 1.5, 0), 3: (2, 1.5, 0), 4: (0, 0, 0)}
edges = [(1, 2), (1, 3), (2, 4)]
children = {1: [2, 3], 2: [4], 3: [], 4: []}

CODE = """public static int maxDepth(TreeNode root) {
    return root == null
        ? 0
        : 1 + Math.max(maxDepth(root.left), maxDepth(root.right));
}"""


class MaxDepthWalkthrough(ThreeDScene):
    def construct(self):
        """
        Constructs the animated walkthrough of binary-tree maximum depth, including the recursive calculation, verified test output, and complexity analysis.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Max Depth of a Binary Tree")
        self.play(Write(title))
        self.set_camera_orientation(phi=60 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[-1, 3, 1], y_range=[-1, 4, 1], z_range=[-3, 3, 1],
                           x_length=5, y_length=5, z_length=3)
        axes.shift(SCENE_SHIFT)
        nodes, lines = make_graph(axes, positions, edges)

        self.play(Create(axes), run_time=0.8)
        self.play(Create(lines), run_time=0.8)
        self.play(*[FadeIn(n) for n in nodes.values()])
        self.wait(0.3)

        # Act 2 -- the walkthrough (post-order recursion, deepest first)
        label, code = code_panel(self, CODE, "maxDepth()", GOOD)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 3, GOOD)
        self.play(Create(hl))

        depths = {}
        depth_labels = []

        def visit(node):
            """
            Compute and display the depth of a tree node and its descendants.
            
            Parameters:
            	node: The node whose subtree depth is being calculated.
            
            Returns:
            	int: The maximum depth of the subtree rooted at the node.
            """
            self.play(nodes[node][0].animate.set_color(ACCENT),
                       hl.animate.move_to(code.code_lines[1]), run_time=0.3)
            kids = children[node]
            if not kids:
                depths[node] = 1
            else:
                sub = [visit(k) for k in kids]
                depths[node] = 1 + max(sub)
            self.play(hl.animate.move_to(code.code_lines[3]), run_time=0.2)
            lbl = Text(f"depth {depths[node]}", color=ACCENT).scale(0.28)
            lbl.rotate(90 * DEGREES, axis=RIGHT)
            lbl.next_to(nodes[node][0], DOWN, buff=0.15)
            depth_labels.append(lbl)
            self.play(FadeIn(lbl), run_time=0.2)
            return depths[node]

        visit(1)

        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        # Act 3 -- key property
        insight = Text("Key property: a subtree's depth is 1 + the deeper of its two children -- base case is null",
                        color=WHITE).scale(0.32)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text(f"max depth = {depths[1]}  --  O(n)", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q23_maxDepth",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='tree', fallback_output='3',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n)", time_to=r"O(n)", space_from=r"O(h)", space_to=r"O(h)", why_time_from="recurse", why_time_to="visit each", why_space_from="stack", why_space_to="stack", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(lines), *[FadeOut(n) for n in nodes.values()],
                   *[FadeOut(l) for l in depth_labels], FadeOut(title), FadeOut(result))
