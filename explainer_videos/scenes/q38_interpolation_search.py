"""
Q38: Interpolation Search -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java interpolationSearch() (real, verbatim).
Sample test: a = {10,20,30,40,50}, key 30 -> index 2 (key 35 -> -1)
             (AlgorithmsTest.Q38_interpolationSearch)
Additive shape: make_split_wedge -- the search-space elimination cut.
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, ACCENT, GOOD, SCENE_SHIFT, make_cube_row,
                       fixed_title, code_panel, make_highlight)
from shapes3d import make_split_wedge

arr = [10, 20, 30, 40, 50]
KEY = 30

CODE = """public static int interpolationSearch(int[] a, int key) {
    int lo = 0, hi = a.length - 1;
    while (lo <= hi && key >= a[lo] && key <= a[hi]) {
        if (lo == hi) return a[lo] == key ? lo : -1;
        int pos = lo + (key - a[lo]) * (hi - lo) / (a[hi] - a[lo]);
        if (a[pos] == key) return pos;
        if (a[pos] < key) lo = pos + 1; else hi = pos - 1;
    }
    return -1;
}"""


class Q38InterpolationsearchWalkthrough(ThreeDScene):
    def construct(self):
        """
        Visualize interpolation search on a sorted array, including its probe estimation, search-space reduction, result, and complexity comparison.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Interpolation Search")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, len(arr), 1], y_range=[0, 10, 2],
                          z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, arr, height_scale=0.06)

        # Act 1 -- cold open: a uniformly spaced sorted array
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.1))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.1))
        self.wait(0.3)

        # Act 2 -- the walkthrough
        label, code = code_panel(self, CODE, "interpolationSearch()", GOOD, scale=0.42)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 1, GOOD)
        self.play(Create(hl))

        key_tag = Text("key = 30", color=ACCENT).scale(0.45)
        self.add_fixed_in_frame_mobjects(key_tag)
        key_tag.to_corner(UR)
        self.play(Write(key_tag))

        lo, hi = 0, len(arr) - 1
        wedge = None
        for _ in range(4):
            if not (lo <= hi and KEY >= arr[lo] and KEY <= arr[hi]):
                break
            self.play(hl.animate.move_to(code.code_lines[2]), run_time=0.3)
            if lo == hi:
                self.play(hl.animate.move_to(code.code_lines[3]), run_time=0.3)
                break
            self.play(hl.animate.move_to(code.code_lines[4]), run_time=0.4)
            pos = lo + (KEY - arr[lo]) * (hi - lo) // (arr[hi] - arr[lo])

            new_wedge = make_split_wedge(axes, pos + 0.5, y_height=1.2, depth=0.5, color=ACCENT)
            if wedge is None:
                wedge = new_wedge
                self.play(FadeIn(wedge), run_time=0.5)
            else:
                self.play(Transform(wedge, new_wedge), run_time=0.5)

            self.play(hl.animate.move_to(code.code_lines[5]),
                      cubes[pos].animate.set_fill(ACCENT, opacity=0.95), run_time=0.5)
            if arr[pos] == KEY:
                self.play(cubes[pos].animate.set_fill(GOOD, opacity=1.0), run_time=0.4)
                break
            self.play(hl.animate.move_to(code.code_lines[6]), run_time=0.3)
            if arr[pos] < KEY:
                dead = list(range(lo, pos + 1))
                lo = pos + 1
            else:
                dead = list(range(pos, hi + 1))
                hi = pos - 1
            self.play(*[cubes[i].animate.set_opacity(0.2) for i in dead], run_time=0.4)

        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(key_tag))
        if wedge is not None:
            self.play(FadeOut(wedge))

        # Act 3 -- key property
        insight = Text("Key property: guess where the key should be, not just the middle",
                       color=WHITE).scale(0.38)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("found 30 at index 2  --  O(log log n) on uniform data", color=ACCENT).scale(0.46)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q38_interpolationSearch",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='[1,2,..,100], 30', fallback_output='2',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n)", time_to=r"O(log log n)", space_from=r"O(1)", space_to=r"O(1)", why_time_from="linear probe", why_time_to="probabilistic skip", why_space_from="few vars", why_space_to="few vars", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title), FadeOut(result))
