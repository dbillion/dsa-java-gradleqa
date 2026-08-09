"""
Q23: Validate BST -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java isValidBST() (real, verbatim).
Sample test: 2(1,3) -> true;  5(6,7) -> false  (AlgorithmsTest.Q23_isValidBST)
Shape: default (cube row for the inorder sequence, sphere tree for structure).
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, ACCENT, GOOD, SCENE_SHIFT, make_cube_row,
                       fixed_title, code_panel, make_highlight)
from graph_tree_style import make_tree

# REAL test sample values (AlgorithmsTest.java)
good_positions = {2: (0, 1.6, 0), 1: (-1.4, 0.0, 0), 3: (1.4, 0.0, 0)}
good_edges = [(2, 1), (2, 3)]
good_inorder = [1, 2, 3]

bad_positions = {5: (0, 1.6, 0), 6: (-1.4, 0.0, 0), 7: (1.4, 0.0, 0)}
bad_edges = [(5, 6), (5, 7)]
bad_inorder = [6, 5, 7]

CODE = """public static boolean isValidBST(TreeNode root) {
    Integer[] prev = {null};
    return inorderValid(root, prev);
}"""


class Q23IsvalidbstWalkthrough(ThreeDScene):
    def construct(self):
        """
        Animate a walkthrough of validating binary search trees with inorder traversal, including valid and invalid examples, complexity analysis, and test verification.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Validate BST")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[-3, 3, 1], y_range=[-2, 3, 1],
                          z_range=[-3, 3, 1], x_length=6.0, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        self.play(Create(axes), run_time=1)

        # Act 1 -- cold open: the valid tree 2(1,3)
        nodes, lines = make_tree(axes, good_positions, good_edges)
        self.play(LaggedStart(*[FadeIn(nodes[n]) for n in nodes], lag_ratio=0.15))
        self.play(Create(lines), run_time=0.8)
        self.wait(0.3)

        # Act 2 -- walkthrough with real source
        label, code = code_panel(self, CODE, "isValidBST()", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 1, GOOD)
        self.play(Create(hl))

        prev_tag = Text("prev = null", color=GOOD).scale(0.38)
        self.add_fixed_in_frame_mobjects(prev_tag)
        prev_tag.to_edge(DOWN)
        self.play(Write(prev_tag))
        self.wait(0.3)

        self.play(hl.animate.move_to(code.code_lines[2]), run_time=0.3)
        for v in good_inorder:
            new_tag = Text("prev = " + str(v), color=GOOD).scale(0.38)
            self.add_fixed_in_frame_mobjects(new_tag)
            new_tag.to_edge(DOWN)
            self.play(nodes[v][0].animate.set_fill(GOOD, opacity=1.0),
                      Transform(prev_tag, new_tag), run_time=0.5)
            self.wait(0.15)

        # the inorder sequence as a cube row -- strictly increasing
        seq_axes = ThreeDAxes(x_range=[0, 3, 1], y_range=[0, 5, 1],
                              z_range=[-2, 2, 1], x_length=3.5, y_length=2.5, z_length=2)
        seq_axes.shift(SCENE_SHIFT + DOWN * 2.2)
        cubes, cube_labels = make_cube_row(seq_axes, good_inorder, height_scale=0.5)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cubes], lag_ratio=0.15))
        self.play(LaggedStart(*[FadeIn(l) for l in cube_labels], lag_ratio=0.15))
        self.wait(0.4)

        ok = Text("inorder 1 < 2 < 3  ->  true", color=GOOD).scale(0.42)
        self.add_fixed_in_frame_mobjects(ok)
        ok.to_edge(DOWN)
        self.play(Transform(prev_tag, ok))
        self.wait(0.8)

        # counter-example 5(6,7) -- inorder 6, 5, 7 breaks the order
        self.play(FadeOut(cubes), FadeOut(cube_labels), FadeOut(lines),
                  *[FadeOut(nodes[n]) for n in nodes])
        bad_nodes, bad_lines = make_tree(axes, bad_positions, bad_edges)
        self.play(LaggedStart(*[FadeIn(bad_nodes[n]) for n in bad_nodes], lag_ratio=0.15))
        self.play(Create(bad_lines), run_time=0.6)
        bad_cubes, bad_cube_labels = make_cube_row(seq_axes, bad_inorder, height_scale=0.3)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in bad_cubes], lag_ratio=0.15))
        self.play(LaggedStart(*[FadeIn(l) for l in bad_cube_labels], lag_ratio=0.15))
        bad_txt = Text("inorder 6 > 5  ->  false", color=ACCENT).scale(0.42)
        self.add_fixed_in_frame_mobjects(bad_txt)
        bad_txt.to_edge(DOWN)
        self.play(Transform(prev_tag, bad_txt),
                  bad_cubes[0].animate.set_fill(ACCENT, opacity=1.0),
                  bad_cubes[1].animate.set_fill(ACCENT, opacity=1.0), run_time=0.7)
        self.wait(0.9)

        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(prev_tag))

        # Act 3 -- key property
        insight = Text("A BST's inorder traversal must be strictly increasing -- track only prev",
                       color=WHITE).scale(0.38)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("O(n) time, O(h) stack -- no min/max bounds needed", color=ACCENT).scale(0.46)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q23_isValidBST",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='tree', fallback_output='true',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n)", time_to=r"O(n)", space_from=r"O(h)", space_to=r"O(h)", why_time_from="in-order check", why_time_to="visit each", why_space_from="stack", why_space_to="stack", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(seq_axes), FadeOut(bad_lines), FadeOut(bad_cubes),
                  FadeOut(bad_cube_labels), FadeOut(title), FadeOut(result),
                  *[FadeOut(bad_nodes[n]) for n in bad_nodes])
