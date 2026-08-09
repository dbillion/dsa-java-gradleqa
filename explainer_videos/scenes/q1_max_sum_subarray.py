"""
Q1: Max Sum Subarray -- brute force O(n^2) scan vs Kadane O(n).
Optimized source: dsa-java-gradleqa/Algorithms.java maxSumSubarray() (real, verbatim).
Brute-force baseline: standard idiomatic nested-loop version (not in the repo).
Sample test: [-2,1,-3,4,-1,2,1,-5,4] -> sum 6, subarray [4,-1,2,1]
"""
from manim import *
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight,
                        complexity_payoff, test_panel,
                        complexity_v2, test_replay, run_test_and_capture)

nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
best_sum = 6
best_slice = [4, -1, 2, 1]

BRUTE_CODE = """static int bruteForceMaxSum(int[] nums) {
    int best = nums[0];
    for (int i = 0; i < nums.length; i++) {
        int sum = 0;
        for (int j = i; j < nums.length; j++) {
            sum += nums[j];
            if (sum > best) best = sum;
        }
    }
    return best;
}"""

OPT_CODE = """public static SubarrayResult maxSumSubarray(int[] nums) {
    int bestSum = nums[0], currentSum = nums[0];
    int bestStart = 0, bestEnd = 0, currentStart = 0;
    for (int i = 1; i < nums.length; i++) {
        if (currentSum < 0) { currentSum = nums[i]; currentStart = i; }
        else currentSum += nums[i];
        if (currentSum > bestSum) { bestSum = currentSum; bestStart = currentStart; bestEnd = i; }
    }
    return new SubarrayResult(bestSum, Arrays.copyOfRange(nums, bestStart, bestEnd + 1));
}"""


def bf(x):
    """Calculate quadratic growth for a given value.
    
    Parameters:
    	x (int | float): The input value.
    
    Returns:
    	int | float: The square of the input value.
    """
    return x ** 2


def opt(x):
    """Represent linear growth for the complexity comparison.
    
    Parameters:
        x: The input value used to calculate the growth.
    
    Returns:
        The input value multiplied by 8.
    """
    return x * 8


class Q1MaxsumsubarrayBruteVsOptimized(ThreeDScene):
    def construct(self):
        """
        Constructs an animation comparing brute-force and Kadane maximum-sum subarray algorithms, including their results, test verification, and time complexity.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Maximum Sum Subarray")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        # ACT 1 -- cold open: the array in space
        axes = ThreeDAxes(x_range=[0, len(nums), 1], y_range=[-6, 6, 2],
                           z_range=[-4, 4, 1], x_length=7, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, nums, height_scale=0.3)

        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.08))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.08))
        self.wait(0.3)

        # ACT 2 -- brute force: every (i, j) window re-summed
        bf_label, bf_code = code_panel(self, BRUTE_CODE, "Brute force  O(n\u00b2)", ACCENT, scale=0.45)
        self.play(FadeIn(bf_label), FadeIn(bf_code))
        bf_hl = make_highlight(self, bf_code, 2, ACCENT)
        self.play(Create(bf_hl))

        particle = Dot3D(radius=0.07, color=ACCENT)
        particle.move_to(cubes[0].get_top())
        trail = TracedPath(particle.get_center, stroke_color=ACCENT,
                            stroke_width=1.5, stroke_opacity=0.5)
        self.add(trail, particle)

        for i in range(0, len(nums), 2):
            self.play(bf_hl.animate.move_to(bf_code.code_lines[2]), run_time=0.1)
            for j in range(i, len(nums)):
                self.play(particle.animate.move_to(cubes[j].get_top()),
                           bf_hl.animate.move_to(bf_code.code_lines[5]), run_time=0.07)

        self.wait(0.3)
        self.play(FadeOut(bf_label), FadeOut(bf_code), FadeOut(bf_hl),
                   FadeOut(trail), FadeOut(particle))

        # ACT 3 -- insight
        insight = Text("Insight: a negative running sum can never help the next window",
                        color=WHITE).scale(0.4)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # ACT 4 -- optimized: Kadane, one pass
        opt_label, opt_code = code_panel(self, OPT_CODE, "Kadane  O(n)", GOOD, scale=0.42)
        self.play(FadeIn(opt_label), FadeIn(opt_code))
        opt_hl = make_highlight(self, opt_code, 3, GOOD)
        self.play(Create(opt_hl))

        particle2 = Dot3D(radius=0.07, color=GOOD)
        particle2.move_to(cubes[0].get_top())
        trail2 = TracedPath(particle2.get_center, stroke_color=GOOD,
                             stroke_width=3, stroke_opacity=0.9)
        self.add(trail2, particle2)

        current_sum = nums[0]
        current_start = 0
        b_sum, b_start, b_end = nums[0], 0, 0
        for i in range(1, len(nums)):
            self.play(particle2.animate.move_to(cubes[i].get_top()),
                       opt_hl.animate.move_to(opt_code.code_lines[4]), run_time=0.22)
            if current_sum < 0:
                current_sum = nums[i]
                current_start = i
            else:
                current_sum += nums[i]
                self.play(opt_hl.animate.move_to(opt_code.code_lines[5]), run_time=0.08)
            if current_sum > b_sum:
                b_sum, b_start, b_end = current_sum, current_start, i
                self.play(opt_hl.animate.move_to(opt_code.code_lines[6]), run_time=0.08)

        self.play(*[cubes[k].animate.set_color(GOOD) for k in range(b_start, b_end + 1)],
                   run_time=0.5)
        self.wait(0.4)
        self.play(FadeOut(opt_label), FadeOut(opt_code), FadeOut(opt_hl),
                   FadeOut(trail2), FadeOut(particle2))

        answer = Text("best sum = " + str(best_sum) + "   " + str(best_slice), color=GOOD).scale(0.45)
        self.add_fixed_in_frame_mobjects(answer)
        answer.to_edge(DOWN)
        self.play(Write(answer))
        self.wait(0.8)
        self.play(FadeOut(answer))

        # ACT 5 -- payoff
        self.move_camera(phi=0, theta=-90 * DEGREES, run_time=0.5)
        
        
        
        




        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q1_maxSumSubarray",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
        )
        test_replay(self, _cap, test_code="""@Test void Q1_maxSumSubarray() {
    var r = Algorithms.maxSumSubarray(new int[]{-2,1,-3,4,-1,2,1,-5,4});
    Logger.getLogger("dsa.replay").info(
        "REPLAY: method=maxSumSubarray input=[-2,1,-3,4,-1,2,1,-5,4]"
        + " target=0 output=[4,-1,2,1]");
    assertEquals(6, r.sum());
    assertArrayEquals(new int[]{4,-1,2,1}, r.subarray());
}""")
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title))
        complexity_payoff(self, bf, opt, "brute O(n\\u00b2)", "Kadane O(n)")
