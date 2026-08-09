"""
A21: Selection Sort -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java selectionSort() (real, verbatim).
Sample test: [5,2,8,1,9] -> [1,2,5,8,9]  (AlgorithmsTest.A21_selectionSort)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, ACCENT, GOOD, SCENE_SHIFT, make_cube_row,
                       fixed_title, code_panel, make_highlight)

arr = [5, 2, 8, 1, 9]

CODE = """public static void selectionSort(int[] a) {
    for (int i = 0; i < a.length - 1; i++) {
        int min = i;
        for (int j = i + 1; j < a.length; j++) if (a[j] < a[min]) min = j;
        int t = a[i]; a[i] = a[min]; a[min] = t;
    }
}"""


class A21SelectionsortWalkthrough(ThreeDScene):
    def construct(self):
        """
        Constructs a 3D animation that visualizes selection sort, including its comparisons, swaps, sorted output, complexity, and test verification.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Selection Sort")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, len(arr), 1], y_range=[0, 10, 2],
                          z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, arr, height_scale=0.4)

        # Act 1 -- cold open
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.1))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.1))
        self.wait(0.3)

        # Act 2 -- the walkthrough
        label, code = code_panel(self, CODE, "selectionSort()", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 1, GOOD)
        self.play(Create(hl))

        a = arr[:]
        order = list(range(len(a)))  # order[pos] = which cube sits at pos

        def slot(pos, idx):
            """Calculate the position for an array element's visual slot.
            
            Parameters:
            	pos (float): Horizontal position of the slot.
            	idx (int): Index of the array element used to determine its height.
            
            Returns:
            	The three-dimensional scene position for the element."""
            h = max(abs(arr[idx]) * 0.4, 0.4)
            return axes.c2p(pos + 0.5, 0, 0) + UP * h / 2

        n = len(a)
        for i in range(n - 1):
            self.play(hl.animate.move_to(code.code_lines[2]),
                      cubes[order[i]].animate.set_fill(ACCENT, opacity=0.95), run_time=0.35)
            mn = i
            for j in range(i + 1, n):
                self.play(hl.animate.move_to(code.code_lines[3]),
                          Indicate(cubes[order[j]], color=ACCENT, scale_factor=1.1), run_time=0.22)
                if a[j] < a[mn]:
                    mn = j
            self.play(hl.animate.move_to(code.code_lines[4]), run_time=0.3)
            if mn != i:
                a[i], a[mn] = a[mn], a[i]
                ci, cm = order[i], order[mn]
                order[i], order[mn] = cm, ci
                self.play(cubes[cm].animate.move_to(slot(i, cm)),
                          labels[cm].animate.move_to(labels[ci].get_center()),
                          cubes[ci].animate.move_to(slot(mn, ci)),
                          labels[ci].animate.move_to(labels[cm].get_center()),
                          run_time=0.55)
            self.play(cubes[order[i]].animate.set_fill(GOOD, opacity=0.95), run_time=0.25)

        self.play(cubes[order[n - 1]].animate.set_fill(GOOD, opacity=0.95), run_time=0.25)
        self.play(hl.animate.move_to(code.code_lines[0]).set_color(ACCENT), run_time=0.25)
        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        # Act 3 -- key property
        insight = Text("Key property: every pass locks one more element permanently into place",
                       color=WHITE).scale(0.38)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("[1,2,5,8,9]  --  O(n^2) compares, O(n) swaps", color=ACCENT).scale(0.48)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A21_selectionSort",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='[5,2,8,1,9]', fallback_output='[1,2,5,8,9]',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n^2)", time_to=r"O(n^2)", space_from=r"O(1)", space_to=r"O(1)", why_time_from="find min + swap", why_time_to="still n passes", why_space_from="in place", why_space_to="no extra storage", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title), FadeOut(result))
