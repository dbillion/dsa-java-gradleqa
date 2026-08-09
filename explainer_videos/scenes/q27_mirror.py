"""
Q27: Mirror a binary tree -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java mirror() (real, verbatim).
Sample test: TreeNode(1) with left=2, right=3 -> left.val==3, right.val==2
             (AlgorithmsTest.Q27_mirror)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, ACCENT, GOOD, SCENE_SHIFT, fixed_title, code_panel, make_highlight
from graph_tree_style import make_tree

# Real test sample: r = TreeNode(1); r.left = TreeNode(2); r.right = TreeNode(3)
root_val = 1
left_val = 2
right_val = 3

CODE = """public static void mirror(TreeNode n) {
    if (n == null) return;
    var t = n.left; n.left = n.right; n.right = t;
    mirror(n.left); mirror(n.right);
}"""


class Q27MirrorWalkthrough(ThreeDScene):
    def construct(self):
        """
        Visualize the recursive process of mirroring a binary tree, including its test verification and complexity analysis.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Mirror a Binary Tree")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[-3, 3, 1], y_range=[-3, 3, 1],
                          z_range=[-3, 3, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)

        positions = {root_val: (0, 1.4, 0), left_val: (-1.4, -0.6, 0), right_val: (1.4, -0.6, 0)}
        edges = [(root_val, left_val), (root_val, right_val)]
        nodes, lines = make_tree(axes, positions, edges)

        # Act 1 -- cold open: the tree as it comes in
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(nodes[k], shift=UP * 0.3) for k in nodes], lag_ratio=0.15))
        self.play(Create(lines), run_time=0.6)
        self.wait(0.3)

        # Act 2 -- the walkthrough
        label, code = code_panel(self, CODE, "mirror()", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 1, GOOD)
        self.play(Create(hl))
        self.wait(0.3)

        # the swap line
        self.play(hl.animate.move_to(code.code_lines[2]), run_time=0.4)
        left_pos = nodes[left_val].get_center()
        right_pos = nodes[right_val].get_center()
        self.play(nodes[left_val].animate.move_to(right_pos),
                  nodes[right_val].animate.move_to(left_pos),
                  run_time=1.2)
        self.wait(0.3)

        # recurse into the (now swapped) children -- both are leaves here
        self.play(hl.animate.move_to(code.code_lines[3]), run_time=0.4)
        self.play(Indicate(nodes[right_val], color=ACCENT, scale_factor=1.2), run_time=0.5)
        self.play(Indicate(nodes[left_val], color=ACCENT, scale_factor=1.2), run_time=0.5)
        self.play(hl.animate.move_to(code.code_lines[1]).set_color(ACCENT), run_time=0.3)
        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        # Act 3 -- key property
        insight = Text("Key property: swap children at every node, then recurse -- each node visited once",
                       color=WHITE).scale(0.34)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("left=3, right=2  --  O(n) time, O(h) stack", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q27_mirror",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='tree', fallback_output='mirrored',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n)", time_to=r"O(n)", space_from=r"O(h)", space_to=r"O(h)", why_time_from="recurse", why_time_to="visit each", why_space_from="stack", why_space_to="stack", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(lines), FadeOut(title), FadeOut(result),
                  *[FadeOut(nodes[k]) for k in nodes])
