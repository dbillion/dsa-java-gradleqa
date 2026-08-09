"""
Q21: Merge Two Sorted Lists -- single-path walkthrough
(manim-dsa-single-path skill, 4 acts).
Source: dsa-java-gradleqa/Algorithms.java mergeTwoLists() (real, verbatim).
Sample test: x = 1 -> 3, y = 2 -> 4  =>  1 -> 2 -> 3 -> 4
(AlgorithmsTest.Q21_mergeTwoLists)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight)

list_a = [1, 3]
list_b = [2, 4]

CODE = """public static ListNode mergeTwoLists(ListNode a, ListNode b) {
    if (a == null) return b;
    if (b == null) return a;
    if (a.val <= b.val) { a.next = mergeTwoLists(a.next, b); return a; }
    b.next = mergeTwoLists(a, b.next); return b;
}"""


class Q21MergetwolistsWalkthrough(ThreeDScene):
    def construct(self):
        """
        Visualize the recursive merging of two sorted linked lists and verify the result with a test.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Merge Two Sorted Lists")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, 5, 1], y_range=[0, 6, 2],
                           z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)

        # ACT 1 -- cold open: two sorted chains, separated in depth
        a_cubes, a_labels = make_cube_row(axes, list_a, height_scale=0.4)
        b_cubes, b_labels = make_cube_row(axes, list_b, height_scale=0.4)
        for m in list(a_cubes) + list(a_labels):
            m.shift(OUT * 1.0)
        for m in list(b_cubes) + list(b_labels):
            m.shift(IN * 1.0)

        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in a_cubes], lag_ratio=0.15),
                   LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in b_cubes], lag_ratio=0.15))
        self.play(*[FadeIn(l) for l in a_labels], *[FadeIn(l) for l in b_labels])
        self.wait(0.3)

        # ACT 2 -- walkthrough: recursive splice, smallest head wins each call
        label, code = code_panel(self, CODE, "mergeTwoLists()", GOOD, scale=0.5)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 1, GOOD)
        self.play(Create(hl))

        i, j, pos = 0, 0, 0
        while i < len(list_a) or j < len(list_b):
            if j >= len(list_b) or (i < len(list_a) and list_a[i] <= list_b[j]):
                cube, lbl, val, line = a_cubes[i], a_labels[i], list_a[i], 3
                i += 1
            else:
                cube, lbl, val, line = b_cubes[j], b_labels[j], list_b[j], 4
                j += 1
            h = max(abs(val) * 0.4, 0.25)
            dest = axes.c2p(pos + 0.5, 0, 0) + UP * h / 2
            self.play(hl.animate.move_to(code.code_lines[line]),
                       cube.animate.move_to(dest).set_color(GOOD),
                       lbl.animate.move_to(dest + DOWN * 0.6),
                       run_time=0.55)
            pos += 1

        self.play(hl.animate.move_to(code.code_lines[1]).set_color(ACCENT), run_time=0.3)
        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        # ACT 3 -- key property
        insight = Text("Key property: both lists are sorted, so only the two heads ever compete",
                        color=WHITE).scale(0.38)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # ACT 4 -- payoff
        result = Text("1 -> 2 -> 3 -> 4  --  O(n + m)", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q21_mergeTwoLists",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='[1,2,4],[1,3,5]', fallback_output='[1,1,2,3,4,5]',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n+m)", time_to=r"O(n+m)", space_from=r"O(1)", space_to=r"O(1)", why_time_from="walk both", why_time_to="single pass", why_space_from="pointer", why_space_to="in place", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(a_cubes), FadeOut(b_cubes),
                   FadeOut(a_labels), FadeOut(b_labels), FadeOut(title), FadeOut(result))
