"""
Q18: Median of Two Sorted Arrays -- single-path walkthrough
(manim-dsa-single-path skill, 4 acts).
Source: dsa-java-gradleqa/Algorithms.java medianOfSorted() (real, verbatim).
Sample test: a=[1,3], b=[2] -> 2.0  (AlgorithmsTest.Q18_medianOfSorted)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight)

a = [1, 3]
b = [2]
merged = sorted(a + b)

CODE = """public static OptionalDouble medianOfSorted(int[] a, int[] b) {
    if (a.length == 0 && b.length == 0) return OptionalDouble.empty();
    var merged = IntStream.concat(IntStream.of(a), IntStream.of(b)).sorted().toArray();
    int n = merged.length;
    return OptionalDouble.of(n % 2 == 1 ? merged[n / 2]
            : (merged[n / 2 - 1] + merged[n / 2]) / 2.0);
}"""


class Q18MedianofsortedWalkthrough(ThreeDScene):
    def construct(self):
        """
        Constructs the 3D walkthrough of finding the median of two sorted arrays, including the merge, median selection, complexity explanation, and verified test replay.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Median of Two Sorted Arrays")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, 4, 1], y_range=[0, 6, 2],
                           z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)

        # ACT 1 -- cold open: two sorted arrays, offset in depth
        a_cubes, a_labels = make_cube_row(axes, a, height_scale=0.5)
        b_cubes, b_labels = make_cube_row(axes, b, height_scale=0.5)
        for m in list(a_cubes) + list(a_labels):
            m.shift(OUT * 0.9)
        for m in list(b_cubes) + list(b_labels):
            m.shift(IN * 0.9)

        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in a_cubes], lag_ratio=0.15),
                   LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in b_cubes], lag_ratio=0.15))
        self.play(*[FadeIn(l) for l in a_labels], *[FadeIn(l) for l in b_labels])
        self.wait(0.3)

        # ACT 2 -- walkthrough: concat + sort into one merged row
        label, code = code_panel(self, CODE, "medianOfSorted()", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 1, GOOD)
        self.play(Create(hl))
        self.wait(0.3)

        self.play(hl.animate.move_to(code.code_lines[2]), run_time=0.3)

        source = list(a_cubes) + list(b_cubes)
        source_labels = list(a_labels) + list(b_labels)
        values = a + b
        order = sorted(range(len(values)), key=lambda i: values[i])

        anims = []
        for pos, idx in enumerate(order):
            h = max(abs(values[idx]) * 0.5, 0.25)
            dest = axes.c2p(pos + 0.5, 0, 0) + UP * h / 2
            anims.append(source[idx].animate.move_to(dest))
            anims.append(source_labels[idx].animate.move_to(dest + DOWN * 0.6))
        self.play(*anims, run_time=1.2)

        self.play(hl.animate.move_to(code.code_lines[3]), run_time=0.3)
        n = len(merged)
        mid = n // 2
        self.play(hl.animate.move_to(code.code_lines[4]),
                   source[order[mid]].animate.set_color(GOOD), run_time=0.6)
        self.wait(0.4)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        # ACT 3 -- key property
        insight = Text("Key property: merging keeps sorted order, so the median is just the middle slot",
                        color=WHITE).scale(0.36)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # ACT 4 -- payoff
        median = merged[mid] if n % 2 == 1 else (merged[mid - 1] + merged[mid]) / 2.0
        result = Text(f"median = {float(median)}  --  O((n+m) log(n+m))", color=ACCENT).scale(0.45)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q18_medianOfSorted",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='two heaps', fallback_output='median',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(log n)", time_to=r"O(log n)", space_from=r"O(n)", space_to=r"O(n)", why_time_from="rebalance", why_time_to="rebalance", why_space_from="two heaps", why_space_to="two heaps", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(a_cubes), FadeOut(b_cubes),
                   FadeOut(a_labels), FadeOut(b_labels), FadeOut(title), FadeOut(result))
