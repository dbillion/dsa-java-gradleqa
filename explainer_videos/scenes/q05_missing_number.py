"""
Q5: Missing Number -- brute force O(n^2) scan-for-each-candidate vs optimized O(n) XOR trick.
Optimized source: dsa-java-gradleqa/Algorithms.java missingNumber() (real, verbatim).
Brute-force baseline: standard idiomatic "check every candidate" version.
Sample test: [3,0,1] -> 2 is missing  (AlgorithmsTest.Q5_missingNumber)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight,
                        complexity_payoff)

nums = [3, 0, 1]  # numbers 0..n present except one

BRUTE_CODE = """static int bruteForceMissingNumber(int[] nums) {
    int n = nums.length;
    for (int candidate = 0; candidate <= n; candidate++) {
        boolean found = false;
        for (int x : nums) {
            if (x == candidate) { found = true; break; }
        }
        if (!found) return candidate;
    }
    return -1;
}"""

OPT_CODE = """public static int missingNumber(int[] nums) {
    int x = nums.length;
    for (int i = 0; i < nums.length; i++) {
        x ^= i ^ nums[i];
    }
    return x;
}"""


class MissingNumberBruteVsOptimized(ThreeDScene):
    def construct(self):
        """
        Demonstrate brute-force and XOR-based approaches for finding the missing number in a range.
        
        The scene visualizes both algorithms using the sample input `[3, 0, 1]`, replays the verified test result, and compares their time complexities.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Missing Number  (range 0..n)")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, len(nums), 1], y_range=[0, 4, 1],
                           z_range=[-4, 4, 1], x_length=6.5, y_length=3, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, nums, height_scale=0.6, min_height=0.4)

        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.1))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.1))
        self.wait(0.3)

        # ACT 2 -- brute force: try every candidate 0..n
        bf_label, bf_code = code_panel(self, BRUTE_CODE, "Brute force  O(n\u00b2)", ACCENT, scale=0.5)
        self.play(FadeIn(bf_label), FadeIn(bf_code))
        bf_hl = make_highlight(self, bf_code, 2, ACCENT)
        self.play(Create(bf_hl))

        particle = Dot3D(radius=0.07, color=ACCENT)
        particle.move_to(cubes[0].get_top() + UP)
        trail = TracedPath(particle.get_center, stroke_color=ACCENT,
                            stroke_width=1.5, stroke_opacity=0.5)
        self.add(trail, particle)

        n = len(nums)
        missing = None
        for candidate in range(n + 1):
            found = False
            for idx, x in enumerate(nums):
                self.play(particle.animate.move_to(cubes[idx].get_top()),
                           bf_hl.animate.move_to(bf_code.code_lines[4]), run_time=0.1)
                if x == candidate:
                    found = True
                    self.play(bf_hl.animate.move_to(bf_code.code_lines[5]).set_color(GOOD), run_time=0.1)
                    bf_hl.set_color(ACCENT)
                    break
            if not found:
                missing = candidate
                break

        self.wait(0.2)
        self.play(FadeOut(bf_label), FadeOut(bf_code), FadeOut(bf_hl),
                   FadeOut(trail), FadeOut(particle))

        # ACT 3 -- insight
        insight = Text("Insight: XOR every index against every value -- survivors cancel, the gap remains",
                        color=WHITE).scale(0.36)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # ACT 4 -- optimized: single XOR pass
        opt_label, opt_code = code_panel(self, OPT_CODE, "Optimized: XOR  O(n)", GOOD, scale=0.55)
        self.play(FadeIn(opt_label), FadeIn(opt_code))
        opt_hl = make_highlight(self, opt_code, 3, GOOD)
        self.play(Create(opt_hl))

        particle2 = Dot3D(radius=0.07, color=GOOD)
        particle2.move_to(cubes[0].get_top())
        trail2 = TracedPath(particle2.get_center, stroke_color=GOOD,
                             stroke_width=3, stroke_opacity=0.9)
        self.add(trail2, particle2)

        x = n
        for i in range(n):
            self.play(particle2.animate.move_to(cubes[i].get_top()),
                       opt_hl.animate.move_to(opt_code.code_lines[3]), run_time=0.3)
            x ^= i ^ nums[i]

        self.wait(0.2)
        result = Text(f"result = {x}", color=GOOD).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.next_to(opt_code, DOWN, buff=0.3)
        self.play(Write(result))
        self.wait(0.5)

        self.play(FadeOut(opt_label), FadeOut(opt_code), FadeOut(opt_hl), FadeOut(result),
                   FadeOut(trail2), FadeOut(particle2))

        # ACT 5 -- payoff
        self.move_camera(phi=0, theta=-90 * DEGREES, run_time=0.5)
        
        
        
        




        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q5_missingNumber",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='[3,0,1]', fallback_output='2',
        )
        test_replay(self, _cap)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title))
        complexity_payoff(self, lambda x: x ** 2, lambda x: x * 4,
                           "brute force O(n\u00b2)", "XOR pass O(n)")
