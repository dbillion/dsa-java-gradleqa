"""
Q6: Merge Two Sorted Arrays -- single-path walkthrough.
Source: dsa-java-gradleqa/Algorithms.java mergeTwoSorted() (real, verbatim).
Sample test: [1,3,5] + [2,4,6] -> [1,2,3,4,5,6]  (AlgorithmsTest.Q6_mergeTwoSorted)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT, make_cube_row, fixed_title, code_panel, make_highlight

a = [1, 3, 5]
b = [2, 4, 6]
expected = [1, 2, 3, 4, 5, 6]

CODE = """public static int[] mergeTwoSorted(int[] a, int[] b) {
    int[] out = new int[a.length + b.length]; int i = 0, j = 0, k = 0;
    while (i < a.length && j < b.length) out[k++] = a[i] <= b[j] ? a[i++] : b[j++];
    while (i < a.length) out[k++] = a[i++];
    while (j < b.length) out[k++] = b[j++];
    return out;
}"""


class Q6MergetwosortedWalkthrough(ThreeDScene):
    def construct(self):
        """
        Visualize the merging of two sorted arrays, including the algorithm walkthrough, verified result, and complexity analysis.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Merge Two Sorted Arrays")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, 6, 1], y_range=[0, 8, 2],
                          z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)

        cubes_a, labels_a = make_cube_row(axes, a, height_scale=0.4)
        cubes_b, labels_b = make_cube_row(axes, b, height_scale=0.4)
        for c, l in zip(cubes_a, labels_a):
            c.shift(OUT * 1.1)
            l.shift(OUT * 1.1)
        for c, l in zip(cubes_b, labels_b):
            c.shift(IN * 1.1)
            l.shift(IN * 1.1)
            c.set_fill(ACCENT, opacity=0.85)

        # Act 1 -- cold open: two sorted rows facing each other
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes_a], lag_ratio=0.12),
                  LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes_b], lag_ratio=0.12))
        self.play(FadeIn(labels_a), FadeIn(labels_b))
        self.wait(0.3)

        # Act 2 -- walkthrough: two pointers, one output slot at a time
        label, code = code_panel(self, CODE, "mergeTwoSorted()", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 1, GOOD)
        self.play(Create(hl))

        readout = Text("out = []", color=GOOD).scale(0.4)
        self.add_fixed_in_frame_mobjects(readout)
        readout.to_edge(DOWN)
        self.play(Write(readout))

        i = j = k = 0
        out = []
        while i < len(a) and j < len(b):
            self.play(hl.animate.move_to(code.code_lines[2]), run_time=0.15)
            if a[i] <= b[j]:
                mover, val = cubes_a[i], a[i]
                i += 1
            else:
                mover, val = cubes_b[j], b[j]
                j += 1
            out.append(val)
            self.play(mover.animate.move_to(axes.c2p(k + 0.5, 0, 0)).shift(
                UP * max(abs(val) * 0.4, 0.25) / 2).set_fill(GOOD, opacity=0.95), run_time=0.4)
            k += 1
            new_read = Text("out = " + str(out), color=GOOD).scale(0.4)
            self.add_fixed_in_frame_mobjects(new_read)
            new_read.to_edge(DOWN)
            self.play(Transform(readout, new_read), run_time=0.2)

        while i < len(a):
            self.play(hl.animate.move_to(code.code_lines[3]), run_time=0.12)
            out.append(a[i])
            self.play(cubes_a[i].animate.move_to(axes.c2p(k + 0.5, 0, 0)).shift(
                UP * max(abs(a[i]) * 0.4, 0.25) / 2).set_fill(GOOD, opacity=0.95), run_time=0.35)
            i += 1
            k += 1

        while j < len(b):
            self.play(hl.animate.move_to(code.code_lines[4]), run_time=0.12)
            out.append(b[j])
            self.play(cubes_b[j].animate.move_to(axes.c2p(k + 0.5, 0, 0)).shift(
                UP * max(abs(b[j]) * 0.4, 0.25) / 2).set_fill(GOOD, opacity=0.95), run_time=0.35)
            j += 1
            k += 1

        final_read = Text("out = " + str(out), color=GOOD).scale(0.4)
        self.add_fixed_in_frame_mobjects(final_read)
        final_read.to_edge(DOWN)
        self.play(Transform(readout, final_read), run_time=0.25)
        self.play(hl.animate.move_to(code.code_lines[5]).set_color(ACCENT), run_time=0.25)
        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(readout))

        # Act 3 -- key property
        insight = Text("Key property: because both inputs are already sorted, the smaller "
                       "head is always the next output -- no comparisons are wasted",
                       color=WHITE).scale(0.33)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("[1, 2, 3, 4, 5, 6]  --  O(m + n)", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q6_mergeTwoSorted",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='[1,3,5], [2,4,6]', fallback_output='[1,2,3,4,5,6]',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n+m)", time_to=r"O(n+m)", space_from=r"O(n+m)", space_to=r"O(n+m)", why_time_from="walk both", why_time_to="single pass", why_space_from="output list", why_space_to="output list", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cubes_a), FadeOut(cubes_b), FadeOut(labels_a),
                  FadeOut(labels_b), FadeOut(title), FadeOut(result))
