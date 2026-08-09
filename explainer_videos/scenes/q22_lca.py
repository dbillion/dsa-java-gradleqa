"""
Q22: Lowest Common Ancestor -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java lowestCommonAncestor() (real, verbatim).
Sample test: tree 1(2(4,5),3); LCA(4,5) == 2  (AlgorithmsTest.Q22_lca)
Shape: default (cube row for the answer, sphere tree for the structure).
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, ACCENT, GOOD, SCENE_SHIFT, fixed_title, code_panel, make_highlight
from graph_tree_style import make_tree

# REAL test sample values (AlgorithmsTest.java)
positions = {1: (0, 2, 0), 2: (-1.4, 0.6, 0), 3: (1.4, 0.6, 0),
             4: (-2.2, -0.8, 0), 5: (-0.6, -0.8, 0)}
edges = [(1, 2), (1, 3), (2, 4), (2, 5)]
P, Q, EXPECTED_LCA = 4, 5, 2

CODE = """public static TreeNode lowestCommonAncestor(TreeNode root, TreeNode p, TreeNode q) {
    if (root == null || root == p || root == q) return root;
    var left = lowestCommonAncestor(root.left, p, q);
    var right = lowestCommonAncestor(root.right, p, q);
    return left == null ? right : (right == null ? left : root);
}"""


class Q22LcaWalkthrough(ThreeDScene):
    def construct(self):
        """
        Present a visual walkthrough of the recursive lowest common ancestor algorithm for nodes 4 and 5, including its execution and complexity.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Lowest Common Ancestor")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[-3, 3, 1], y_range=[-2, 3, 1],
                          z_range=[-3, 3, 1], x_length=6.0, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        self.play(Create(axes), run_time=1)

        # Act 1 -- cold open: the tree, with p and q marked
        nodes, lines = make_tree(axes, positions, edges)
        self.play(LaggedStart(*[FadeIn(nodes[n]) for n in nodes], lag_ratio=0.12))
        self.play(Create(lines), run_time=0.8)
        self.play(nodes[P][0].animate.set_fill(ACCENT, opacity=1.0),
                  nodes[Q][0].animate.set_fill(ACCENT, opacity=1.0), run_time=0.6)
        pq = Text("p = 4,  q = 5", color=ACCENT).scale(0.42)
        self.add_fixed_in_frame_mobjects(pq)
        pq.to_edge(DOWN)
        self.play(Write(pq))
        self.wait(0.5)
        self.play(FadeOut(pq))

        # Act 2 -- walkthrough with real source
        label, code = code_panel(self, CODE, "lowestCommonAncestor()", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 1, GOOD)
        self.play(Create(hl))

        # descend from root, then report back up
        descend = [(1, 1), (2, 2), (4, 1), (5, 1)]
        for nid, line_idx in descend:
            self.play(hl.animate.move_to(code.code_lines[line_idx]),
                      nodes[nid][0].animate.set_fill(GOOD, opacity=0.9), run_time=0.5)
            self.wait(0.15)

        # right subtree returns null
        self.play(hl.animate.move_to(code.code_lines[3]),
                  nodes[3][0].animate.set_fill(GRAY, opacity=0.5), run_time=0.5)
        null_note = Text("right subtree -> null", color=GRAY).scale(0.36)
        self.add_fixed_in_frame_mobjects(null_note)
        null_note.to_edge(DOWN)
        self.play(Write(null_note))
        self.wait(0.5)
        self.play(FadeOut(null_note))

        # both sides non-null at node 2 -> that's the answer
        self.play(hl.animate.move_to(code.code_lines[4]).set_color(ACCENT), run_time=0.4)
        self.play(nodes[EXPECTED_LCA][0].animate.set_fill(ACCENT, opacity=1.0),
                  Flash(nodes[EXPECTED_LCA][0].get_center(), color=ACCENT), run_time=0.8)
        self.wait(0.4)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        # Act 3 -- key property
        insight = Text("The first node where left and right both return non-null is the LCA",
                       color=WHITE).scale(0.38)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("LCA(4, 5) = 2  --  O(n) one post-order pass", color=ACCENT).scale(0.48)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q22_lca",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='tree', fallback_output='ancestor',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n)", time_to=r"O(n)", space_from=r"O(h)", space_to=r"O(h)", why_time_from="climb/recurse", why_time_to="recurse", why_space_from="parent refs", why_space_to="parent refs", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(lines), FadeOut(title), FadeOut(result),
                  *[FadeOut(nodes[n]) for n in nodes])
