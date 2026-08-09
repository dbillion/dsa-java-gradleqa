"""
Q26: Tree Diameter -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java diameter() (real, verbatim).
Sample test: 1(2(4), 3(_,5)) -> diameter 4  (path 4->2->1->3->5)
(AlgorithmsTest.Q26_diameter)
Shape: default (cube row for depths, sphere tree for structure).
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, ACCENT, GOOD, SCENE_SHIFT, make_cube_row,
                       fixed_title, code_panel, make_highlight)
from graph_tree_style import make_tree

# REAL test sample values (AlgorithmsTest.java)
positions = {1: (0, 2.0, 0), 2: (-1.5, 0.6, 0), 3: (1.5, 0.6, 0),
             4: (-2.4, -0.8, 0), 5: (2.4, -0.8, 0)}
edges = [(1, 2), (1, 3), (2, 4), (3, 5)]
diameter_path = [4, 2, 1, 3, 5]
depths = [1, 2, 2, 1]  # depth contributions gathered post-order
EXPECTED = 4

CODE = """public static int diameter(TreeNode root) {
    int[] best = {0};
    depthForDiameter(root, best);
    return best[0];
}"""


class Q26DiameterWalkthrough(ThreeDScene):
    def construct(self):
        """
        Builds and animates a 3D walkthrough of the binary-tree diameter algorithm, including its post-order computation, diameter path, result, test replay, and complexity analysis.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Tree Diameter")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[-3, 3, 1], y_range=[-2, 3, 1],
                          z_range=[-3, 3, 1], x_length=6.0, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        self.play(Create(axes), run_time=1)

        # Act 1 -- cold open: the tree
        nodes, lines = make_tree(axes, positions, edges)
        self.play(LaggedStart(*[FadeIn(nodes[n]) for n in nodes], lag_ratio=0.12))
        self.play(Create(lines), run_time=0.8)
        self.wait(0.3)

        # Act 2 -- walkthrough with real source
        label, code = code_panel(self, CODE, "diameter()", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 1, GOOD)
        self.play(Create(hl))

        best_tag = Text("best = 0", color=GOOD).scale(0.4)
        self.add_fixed_in_frame_mobjects(best_tag)
        best_tag.to_edge(DOWN)
        self.play(Write(best_tag))
        self.wait(0.3)

        # post-order depth accumulation: leaves first, then up to the root
        self.play(hl.animate.move_to(code.code_lines[2]), run_time=0.3)
        post_order = [(4, 1), (2, 2), (5, 1), (3, 2), (1, 4)]
        for nid, best_val in post_order:
            new_tag = Text("best = " + str(best_val), color=GOOD).scale(0.4)
            self.add_fixed_in_frame_mobjects(new_tag)
            new_tag.to_edge(DOWN)
            self.play(nodes[nid][0].animate.set_fill(GOOD, opacity=1.0),
                      Transform(best_tag, new_tag), run_time=0.45)
            self.wait(0.1)

        # light up the diameter path
        self.play(hl.animate.move_to(code.code_lines[3]).set_color(ACCENT), run_time=0.3)
        self.play(*[nodes[n][0].animate.set_fill(ACCENT, opacity=1.0) for n in diameter_path],
                  lines.animate.set_color(ACCENT), run_time=0.9)
        self.wait(0.4)

        # depth contributions as a cube row
        depth_axes = ThreeDAxes(x_range=[0, 4, 1], y_range=[0, 4, 1],
                                z_range=[-2, 2, 1], x_length=3.5, y_length=2.5, z_length=2)
        depth_axes.shift(SCENE_SHIFT + DOWN * 2.4)
        cubes, cube_labels = make_cube_row(depth_axes, depths, height_scale=0.5)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cubes], lag_ratio=0.15))
        self.play(LaggedStart(*[FadeIn(l) for l in cube_labels], lag_ratio=0.15))
        self.wait(0.5)

        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(best_tag))

        # Act 3 -- key property
        insight = Text("At each node the diameter candidate is leftDepth + rightDepth",
                       color=WHITE).scale(0.38)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("diameter = 4  (4->2->1->3->5)  --  O(n)", color=ACCENT).scale(0.48)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q26_diameter",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='tree', fallback_output='diam',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n)", time_to=r"O(n)", space_from=r"O(h)", space_to=r"O(h)", why_time_from="DFS height", why_time_to="visit each", why_space_from="stack", why_space_to="stack", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(depth_axes), FadeOut(lines), FadeOut(cubes),
                  FadeOut(cube_labels), FadeOut(title), FadeOut(result),
                  *[FadeOut(nodes[n]) for n in nodes])
