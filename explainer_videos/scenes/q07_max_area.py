"""
Q7: Container With Most Water -- brute force O(n^2) all pairs vs optimized O(n) two-pointer.
Optimized source: dsa-java-gradleqa/Algorithms.java maxArea() (real, verbatim).
Brute-force baseline: standard idiomatic nested-loop version.
Sample test: heights=[1,8,6,2,5,4,8,3,7] -> 49  (AlgorithmsTest.Q7_maxArea)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight,
                        complexity_payoff)

heights = [1, 8, 6, 2, 5, 4, 8, 3, 7]

BRUTE_CODE = """static int bruteForceMaxArea(int[] heights) {
    int best = 0;
    for (int i = 0; i < heights.length; i++) {
        for (int j = i + 1; j < heights.length; j++) {
            int area = Math.min(heights[i], heights[j]) * (j - i);
            best = Math.max(best, area);
        }
    }
    return best;
}"""

OPT_CODE = """public static int maxArea(int[] heights) {
    int left = 0, right = heights.length - 1, best = 0;
    while (left < right) {
        int area = Math.min(heights[left], heights[right]) * (right - left);
        best = Math.max(best, area);
        if (heights[left] < heights[right]) left++;
        else right--;
    }
    return best;
}"""


class MaxAreaBruteVsOptimized(ThreeDScene):
    def construct(self):
        """
        Animate a comparison of brute-force and two-pointer solutions for the Container With Most Water problem.
        
        The scene visualizes all pair evaluations, explains the shorter-wall insight, replays a corresponding algorithm test, and concludes with the difference between quadratic and linear complexity.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Container With Most Water")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, len(heights), 1], y_range=[0, 10, 2],
                           z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, heights, height_scale=0.4)

        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.08))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.08))
        self.wait(0.3)

        # ACT 2 -- brute force: every pair
        bf_label, bf_code = code_panel(self, BRUTE_CODE, "Brute force  O(n\u00b2)", ACCENT)
        self.play(FadeIn(bf_label), FadeIn(bf_code))
        bf_hl = make_highlight(self, bf_code, 3, ACCENT)
        self.play(Create(bf_hl))

        particle = Dot3D(radius=0.07, color=ACCENT)
        trail = TracedPath(particle.get_center, stroke_color=ACCENT,
                            stroke_width=1.2, stroke_opacity=0.4)
        self.add(trail, particle)

        best_area = 0
        n = len(heights)
        for i in range(n):
            for j in range(i + 1, n):
                mid = (cubes[i].get_top() + cubes[j].get_top()) / 2
                self.play(particle.animate.move_to(mid),
                           bf_hl.animate.move_to(bf_code.code_lines[3]),
                           run_time=0.03, rate_func=linear)
                area = min(heights[i], heights[j]) * (j - i)
                if area > best_area:
                    best_area = area

        self.wait(0.2)
        self.play(FadeOut(bf_label), FadeOut(bf_code), FadeOut(bf_hl),
                   FadeOut(trail), FadeOut(particle))

        # ACT 3 -- insight
        insight = Text("Insight: only moving the shorter wall can ever grow the area",
                        color=WHITE).scale(0.4)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # ACT 4 -- optimized: two pointer closing in
        opt_label, opt_code = code_panel(self, OPT_CODE, "Optimized: two-pointer  O(n)", GOOD, scale=0.5)
        self.play(FadeIn(opt_label), FadeIn(opt_code))
        opt_hl = make_highlight(self, opt_code, 3, GOOD)
        self.play(Create(opt_hl))

        particle2 = Dot3D(radius=0.07, color=GOOD)
        trail2 = TracedPath(particle2.get_center, stroke_color=GOOD,
                             stroke_width=3, stroke_opacity=0.9)
        self.add(trail2, particle2)

        left, right = 0, n - 1
        best2 = 0
        while left < right:
            mid = (cubes[left].get_top() + cubes[right].get_top()) / 2
            self.play(particle2.animate.move_to(mid),
                       opt_hl.animate.move_to(opt_code.code_lines[3]), run_time=0.3)
            area = min(heights[left], heights[right]) * (right - left)
            if area > best2:
                best2 = area
                self.play(opt_hl.animate.move_to(opt_code.code_lines[4]).set_color(ACCENT),
                           cubes[left].animate.set_color(GOOD), cubes[right].animate.set_color(GOOD),
                           run_time=0.2)
                opt_hl.set_color(GOOD)
                cubes[left].set_color(CUBE_COLOR)
                cubes[right].set_color(CUBE_COLOR)
            if heights[left] < heights[right]:
                self.play(opt_hl.animate.move_to(opt_code.code_lines[5]), run_time=0.15)
                left += 1
            else:
                self.play(opt_hl.animate.move_to(opt_code.code_lines[6]), run_time=0.15)
                right -= 1

        self.wait(0.3)
        self.play(FadeOut(opt_label), FadeOut(opt_code), FadeOut(opt_hl),
                   FadeOut(trail2), FadeOut(particle2))

        # ACT 5 -- payoff
        self.move_camera(phi=0, theta=-90 * DEGREES, run_time=0.5)
        
        
        
        




        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q7_maxArea",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='[1,8,6,2,5,4,8,3,7]', fallback_output='49',
        )
        test_replay(self, _cap)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title))
        complexity_payoff(self, lambda x: x ** 2, lambda x: x * 8,
                           "brute force O(n\u00b2)", "two-pointer O(n)")
