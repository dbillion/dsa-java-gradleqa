"""
Q34: Longest Increasing Subsequence -- brute force O(n^2) DP vs optimized O(n log n) patience/binary-search.
Optimized source: dsa-java-gradleqa/Algorithms.java lengthOfLIS() (real, verbatim).
Brute-force baseline: standard idiomatic O(n^2) DP (dp[i] = longest LIS ending at i).
Sample test: [10,9,2,5,3,7,101,18] -> 4  (AlgorithmsTest.Q34_lengthOfLIS)
"""
import math
import bisect
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight,
                        complexity_payoff)

nums = [10, 9, 2, 5, 3, 7, 101, 18]

BRUTE_CODE = """static int bruteForceLIS(int[] nums) {
    int n = nums.length;
    int[] dp = new int[n];
    Arrays.fill(dp, 1);
    int best = 1;
    for (int i = 1; i < n; i++) {
        for (int j = 0; j < i; j++) {
            if (nums[j] < nums[i]) {
                dp[i] = Math.max(dp[i], dp[j] + 1);
            }
        }
        best = Math.max(best, dp[i]);
    }
    return best;
}"""

OPT_CODE = """public static int lengthOfLIS(int[] nums) {
    int[] dp = new int[nums.length];
    int len = 0;
    for (int x : nums) {
        int i = Arrays.binarySearch(dp, 0, len, x);
        if (i < 0) i = -(i + 1);
        dp[i] = x;
        if (i == len) len++;
    }
    return len;
}"""


class LISBruteVsOptimized(ThreeDScene):
    def construct(self):
        """
        Constructs a 3D comparison of brute-force and optimized solutions for the Longest Increasing Subsequence problem.
        
        The scene visualizes the input sequence, animates both algorithms, replays a verified test case, and presents their time-complexity comparison.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Longest Increasing Subsequence")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, len(nums), 1], y_range=[0, 110, 20],
                           z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, nums, height_scale=0.03, min_height=0.3)

        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.08))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.08))
        self.wait(0.3)

        # ACT 2 -- brute force: O(n^2) DP, every earlier index checked
        bf_label, bf_code = code_panel(self, BRUTE_CODE, "Brute force  O(n\u00b2) DP", ACCENT, scale=0.44)
        self.play(FadeIn(bf_label), FadeIn(bf_code))
        bf_hl = make_highlight(self, bf_code, 6, ACCENT)
        self.play(Create(bf_hl))

        particle = Dot3D(radius=0.07, color=ACCENT)
        trail = TracedPath(particle.get_center, stroke_color=ACCENT,
                            stroke_width=1.2, stroke_opacity=0.4)
        self.add(trail, particle)

        n = len(nums)
        dp = [1] * n
        for i in range(1, n):
            for j in range(i):
                mid = (cubes[i].get_top() + cubes[j].get_top()) / 2
                self.play(particle.animate.move_to(mid),
                           bf_hl.animate.move_to(bf_code.code_lines[6]), run_time=0.04, rate_func=linear)
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)

        self.wait(0.2)
        self.play(FadeOut(bf_label), FadeOut(bf_code), FadeOut(bf_hl),
                   FadeOut(trail), FadeOut(particle))

        # ACT 3 -- insight
        insight = Text("Insight: only the smallest tail of each length matters -- binary search finds it",
                        color=WHITE).scale(0.36)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # ACT 4 -- optimized: patience-sort tails, one binary search per element
        opt_label, opt_code = code_panel(self, OPT_CODE, "Optimized: binary search tails  O(n log n)",
                                          GOOD, scale=0.46)
        self.play(FadeIn(opt_label), FadeIn(opt_code))
        opt_hl = make_highlight(self, opt_code, 4, GOOD)
        self.play(Create(opt_hl))

        particle2 = Dot3D(radius=0.07, color=GOOD)
        trail2 = TracedPath(particle2.get_center, stroke_color=GOOD,
                             stroke_width=3, stroke_opacity=0.9)
        self.add(trail2, particle2)

        tails = []
        for idx, x in enumerate(nums):
            self.play(particle2.animate.move_to(cubes[idx].get_top()),
                       opt_hl.animate.move_to(opt_code.code_lines[4]), run_time=0.3)
            pos = bisect.bisect_left(tails, x)
            self.play(opt_hl.animate.move_to(opt_code.code_lines[6]).set_color(ACCENT), run_time=0.15)
            opt_hl.set_color(GOOD)
            if pos == len(tails):
                tails.append(x)
                self.play(cubes[idx].animate.set_color(GOOD), run_time=0.2)
            else:
                tails[pos] = x

        self.wait(0.3)
        self.play(FadeOut(opt_label), FadeOut(opt_code), FadeOut(opt_hl),
                   FadeOut(trail2), FadeOut(particle2))

        # ACT 5 -- payoff
        self.move_camera(phi=0, theta=-90 * DEGREES, run_time=0.5)
        
        
        
        




        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q34_lengthOfLIS",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='[10,9,2,5,3,7,101,18]', fallback_output='4',
        )
        test_replay(self, _cap)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title))
        complexity_payoff(self, lambda x: x ** 2,
                           lambda x: x * math.log2(x) if x > 1 else 0,
                           "brute force O(n\u00b2)", "binary search O(n log n)")
