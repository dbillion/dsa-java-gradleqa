"""
Q19: Reverse a Singly Linked List -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java reverseList() (real, verbatim).
Sample test: 1->2->3 becomes 3->2->1  (AlgorithmsTest.Q19_reverseList)
Solid: cube row + floating "current" pointer + growing second row, per single-path skill vocab.
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT, fixed_title, code_panel, make_highlight

values = [1, 2, 3]

CODE = """public static ListNode reverseList(ListNode head) {
    ListNode prev = null;
    while (head != null) {
        var next = head.next;
        head.next = prev;
        prev = head;
        head = next;
    }
    return prev;
}"""


class ReverseListWalkthrough(ThreeDScene):
    def construct(self):
        """
        Visualize reversing a singly linked list in one pass, including pointer updates, test verification, and complexity analysis.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, f"Reverse a Linked List  {' -> '.join(map(str, values))}")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, 4, 1], y_range=[-2, 3, 1], z_range=[-4, 4, 1],
                           x_length=6, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)

        top_row = VGroup()
        for i, v in enumerate(values):
            c = Cube(side_length=0.5, fill_color=CUBE_COLOR, fill_opacity=0.9, stroke_color=WHITE)
            c.move_to(axes.c2p(i, 1.5, 0))
            lbl = Text(str(v), color=WHITE).scale(0.32).rotate(90 * DEGREES, axis=RIGHT)
            lbl.move_to(c.get_center() + OUT * 0.4)
            top_row.add(VGroup(c, lbl))
        arrows = VGroup(*[Arrow3D(top_row[i][0].get_center(), top_row[i + 1][0].get_center(),
                                   color=WHITE, thickness=0.01) for i in range(len(values) - 1)])

        self.play(Create(axes), run_time=0.6)
        self.play(FadeIn(top_row), Create(arrows))
        self.wait(0.3)

        # Act 2 -- the walkthrough: pointer flips, reversed row grows below
        label, code = code_panel(self, CODE, "reverseList()", GOOD)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 3, GOOD)
        self.play(Create(hl))

        reversed_row = VGroup()
        for i, v in enumerate(values):
            self.play(hl.animate.move_to(code.code_lines[3]), run_time=0.2)
            if i < len(arrows):
                self.play(FadeOut(arrows[i]), run_time=0.15)
            self.play(hl.animate.move_to(code.code_lines[4]), run_time=0.2)
            new_cube = top_row[i].copy().set_color(ACCENT)
            self.play(new_cube.animate.move_to(axes.c2p(len(values) - 1 - i, -1, 0)),
                       hl.animate.move_to(code.code_lines[5]), run_time=0.4)
            if len(reversed_row) > 0:
                arr = Arrow3D(new_cube.get_center(), reversed_row[-1].get_center(),
                              color=ACCENT, thickness=0.01)
                self.play(Create(arr), run_time=0.2)
            reversed_row.add(new_cube)

        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        # Act 3 -- key property
        insight = Text("Key property: only one pointer flip per node -- the whole list reverses in one pass",
                        color=WHITE).scale(0.36)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text(f"{' -> '.join(map(str, reversed(values)))}  --  O(n)", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q19_reverseList",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='[1,2,3,4,5]', fallback_output='[5,4,3,2,1]',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n)", time_to=r"O(n)", space_from=r"O(1)", space_to=r"O(1)", why_time_from="traverse", why_time_to="single pass", why_space_from="pointer", why_space_to="in place", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(top_row), FadeOut(reversed_row), FadeOut(title), FadeOut(result))
