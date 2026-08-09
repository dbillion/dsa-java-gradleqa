"""
Q22: Remove Nth Node From End of List -- single-path walkthrough
(manim-dsa-single-path skill, 4 acts).
Source: dsa-java-gradleqa/Algorithms.java removeNthFromEnd() (real, verbatim).
Sample test: h = 1 -> 2 -> 3, n = 2  =>  1 -> 3
(AlgorithmsTest.Q22_removeNthFromEnd)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight)
from shapes3d import make_cone_pointer

values = [1, 2, 3]
N = 2

CODE = """public static ListNode removeNthFromEnd(ListNode head, int n) {
    var dummy = new ListNode(0); dummy.next = head;
    var first = dummy; var second = dummy;
    for (int i = 0; i <= n; i++) first = first.next;
    while (first != null) { first = first.next; second = second.next; }
    second.next = second.next.next;
    return dummy.next;
}"""


class Q22RemoventhfromendWalkthrough(ThreeDScene):
    def construct(self):
        """
        Builds and plays the 3D walkthrough for removing the Nth node from the end of a linked list.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, f"Remove Nth Node From End  (n = {N})")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, len(values) + 1, 1], y_range=[0, 6, 2],
                           z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)

        # dummy node in front of the real list
        cubes, labels = make_cube_row(axes, [0] + values, height_scale=0.4)
        cubes[0].set_color(ACCENT)

        # ACT 1 -- cold open
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.12))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.12))
        dummy_tag = Text("dummy", color=ACCENT).scale(0.35)
        self.add_fixed_in_frame_mobjects(dummy_tag)
        dummy_tag.to_corner(DR)
        self.play(FadeIn(dummy_tag))
        self.wait(0.3)

        # ACT 2 -- walkthrough: two pointers, gap of n+1, walk in lockstep
        label, code = code_panel(self, CODE, "removeNthFromEnd()", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 1, GOOD)
        self.play(Create(hl))

        first_i, second_i = 0, 0
        first = make_cone_pointer(cubes[0].get_top() + UP * 0.45, color=ACCENT)
        second = make_cone_pointer(cubes[0].get_top() + UP * 0.9, color=GOOD)
        self.play(hl.animate.move_to(code.code_lines[2]), FadeIn(first), FadeIn(second))

        # advance `first` by n+1
        self.play(hl.animate.move_to(code.code_lines[3]), run_time=0.3)
        for _ in range(N + 1):
            first_i += 1
            if first_i < len(cubes):
                self.play(first.animate.move_to(cubes[first_i].get_top() + UP * 0.45), run_time=0.4)

        # walk both until first falls off the end
        self.play(hl.animate.move_to(code.code_lines[4]), run_time=0.3)
        while first_i < len(cubes):
            first_i += 1
            second_i += 1
            anims = [second.animate.move_to(cubes[second_i].get_top() + UP * 0.9)]
            if first_i < len(cubes):
                anims.append(first.animate.move_to(cubes[first_i].get_top() + UP * 0.45))
            else:
                anims.append(first.animate.shift(RIGHT * 1.0).set_opacity(0.2))
            self.play(*anims, run_time=0.45)

        # unlink second.next
        target = second_i + 1
        self.play(hl.animate.move_to(code.code_lines[5]),
                   cubes[target].animate.set_color(ACCENT), run_time=0.5)
        self.play(FadeOut(cubes[target]), FadeOut(labels[target]), run_time=0.6)

        # close the gap
        anims = []
        for k in range(target + 1, len(cubes)):
            anims.append(cubes[k].animate.shift(LEFT * 1.0))
            anims.append(labels[k].animate.shift(LEFT * 1.0))
        if anims:
            self.play(*anims, run_time=0.6)
        self.play(hl.animate.move_to(code.code_lines[6]).set_color(ACCENT), run_time=0.3)

        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl),
                   FadeOut(first), FadeOut(second), FadeOut(dummy_tag))

        # ACT 3 -- key property
        insight = Text("Key property: a fixed n+1 gap turns 'from the end' into 'when first runs out'",
                        color=WHITE).scale(0.36)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # ACT 4 -- payoff
        result = Text("1 -> 3  --  one pass, O(n)", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q22_removeNthFromEnd",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='list, n=2', fallback_output='ok',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n)", time_to=r"O(n)", space_from=r"O(1)", space_to=r"O(1)", why_time_from="two pointers", why_time_to="single pass", why_space_from="pointer", why_space_to="in place", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels),
                   FadeOut(title), FadeOut(result))
