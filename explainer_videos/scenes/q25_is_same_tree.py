"""
Q25: Same Tree -- single-path walkthrough (manim-dsa-single-path skill, 4 acts).
Cube nodes (default shape vocabulary), two trees side by side in depth.
Source: dsa-java-gradleqa/Algorithms.java isSameTree() (real, verbatim).
Sample test: a = 1 with left 2, b = 1 with left 2  =>  true
(AlgorithmsTest.Q25_isSameTree)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight)
from shapes3d import make_cone_pointer

# tree p: root 1, left 2   |   tree q: root 1, left 2
p_values = [1, 2]
q_values = [1, 2]
ROOT, LEFT = 0, 1

CODE = """public static boolean isSameTree(TreeNode p, TreeNode q) {
    if (p == null || q == null) return p == q;
    return p.val == q.val && isSameTree(p.left, q.left) && isSameTree(p.right, q.right);
}"""


class Q25IssametreeWalkthrough(ThreeDScene):
    def construct(self):
        """Constructs an animated walkthrough of the recursive same-tree comparison algorithm, including its verified result and complexity."""
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Same Tree")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, 4, 1], y_range=[0, 6, 2],
                           z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)

        p_cubes, p_labels = make_cube_row(axes, p_values, height_scale=0.35)
        q_cubes, q_labels = make_cube_row(axes, q_values, height_scale=0.35)

        p_pos = {ROOT: axes.c2p(1.0, 0, 1.6), LEFT: axes.c2p(0.3, 0, 0.2)}
        q_pos = {ROOT: axes.c2p(3.0, 0, 1.6), LEFT: axes.c2p(2.3, 0, 0.2)}
        for k in (ROOT, LEFT):
            p_cubes[k].move_to(p_pos[k])
            p_labels[k].next_to(p_cubes[k], DOWN, buff=0.12)
            q_cubes[k].move_to(q_pos[k])
            q_labels[k].next_to(q_cubes[k], DOWN, buff=0.12)

        edges = VGroup(
            Line3D(p_pos[ROOT], p_pos[LEFT], color=WHITE, thickness=0.01),
            Line3D(q_pos[ROOT], q_pos[LEFT], color=WHITE, thickness=0.01),
        )

        # ACT 1 -- cold open: two candidate trees
        self.play(Create(axes), run_time=1)
        self.play(FadeIn(p_cubes[ROOT], shift=UP * 0.3), FadeIn(q_cubes[ROOT], shift=UP * 0.3))
        self.play(Create(edges),
                   FadeIn(p_cubes[LEFT], shift=UP * 0.3), FadeIn(q_cubes[LEFT], shift=UP * 0.3))
        self.play(*[FadeIn(l) for l in p_labels], *[FadeIn(l) for l in q_labels])
        tag_p = Text("p", color=WHITE).scale(0.4)
        tag_q = Text("q", color=WHITE).scale(0.4)
        self.add_fixed_in_frame_mobjects(tag_p, tag_q)
        tag_p.to_corner(DR).shift(UP * 0.6)
        tag_q.to_corner(DR)
        self.play(FadeIn(tag_p), FadeIn(tag_q))
        self.wait(0.3)

        # ACT 2 -- walkthrough: lockstep recursive comparison
        label, code = code_panel(self, CODE, "isSameTree()", GOOD, scale=0.5)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 1, GOOD)
        self.play(Create(hl))

        p_cursor = make_cone_pointer(p_cubes[ROOT].get_top() + UP * 0.5, color=ACCENT)
        q_cursor = make_cone_pointer(q_cubes[ROOT].get_top() + UP * 0.5, color=ACCENT)
        self.play(FadeIn(p_cursor), FadeIn(q_cursor))

        same = True
        for k in (ROOT, LEFT):
            self.play(hl.animate.move_to(code.code_lines[1]),
                       p_cursor.animate.move_to(p_cubes[k].get_top() + UP * 0.5),
                       q_cursor.animate.move_to(q_cubes[k].get_top() + UP * 0.5),
                       run_time=0.5)
            equal = p_values[k] == q_values[k]
            same = same and equal
            col = GOOD if equal else ACCENT
            self.play(hl.animate.move_to(code.code_lines[2]),
                       p_cubes[k].animate.set_color(col),
                       q_cubes[k].animate.set_color(col), run_time=0.45)

        # both right children are null -> base case returns p == q
        self.play(hl.animate.move_to(code.code_lines[1]).set_color(ACCENT), run_time=0.4)
        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl),
                   FadeOut(p_cursor), FadeOut(q_cursor), FadeOut(tag_p), FadeOut(tag_q))

        # ACT 3 -- key property
        insight = Text("Key property: structure and values must agree at every position, nulls included",
                        color=WHITE).scale(0.35)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # ACT 4 -- payoff
        result = Text(f"isSameTree = {str(same).lower()}  --  O(n)", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q25_isSameTree",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='two trees', fallback_output='true',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n)", time_to=r"O(n)", space_from=r"O(h)", space_to=r"O(h)", why_time_from="recurse both", why_time_to="visit each", why_space_from="stack", why_space_to="stack", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(p_cubes), FadeOut(q_cubes),
                   FadeOut(p_labels), FadeOut(q_labels), FadeOut(edges),
                   FadeOut(title), FadeOut(result))
