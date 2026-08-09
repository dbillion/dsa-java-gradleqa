"""
Q4: Kadane via Prefix Sums -- brute force O(n^2) scan vs prefix-min O(n).
Optimized source: dsa-java-gradleqa/Algorithms.java kadaneViaPrefixSums() (real, verbatim).
Brute-force baseline: standard idiomatic nested-loop version (not in the repo).
Sample test: [-2,1,-3,4,-1,2,1,-5,4] -> 6
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight,
                        complexity_payoff)

nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
expected = 6

BRUTE_CODE = """static int bruteForcePrefixScan(int[] nums) {
    int best = nums[0];
    for (int i = 0; i < nums.length; i++) {
        for (int j = i; j < nums.length; j++) {
            int sum = 0;
            for (int k = i; k <= j; k++) sum += nums[k];
            if (sum > best) best = sum;
        }
    }
    return best;
}"""

OPT_CODE = """public static int kadaneViaPrefixSums(int[] nums) {
    int[] minPrefix = {0};   // running minimum of prefix sums
    int[] best = {nums[0]};
    int[] running = {0};     // running prefix sum
    for (int n : nums) {
        running[0] += n;
        best[0] = Math.max(best[0], running[0] - minPrefix[0]);
        minPrefix[0] = Math.min(minPrefix[0], running[0]);
    }
    return best[0];
}"""


def bf(x):
    """
    Compute the quadratic complexity value for an input size.
    
    Parameters:
    	x (int | float): The input size.
    
    Returns:
    	int | float: The square of the input size.
    """
    return x ** 2


def opt(x):
    """Calculate the linear complexity value used in the visualization.
    
    Parameters:
    	x (int or float): Input size.
    
    Returns:
    	The scaled value representing linear growth.
    """
    return x * 8


class Q4KadaneviaprefixsumsBruteVsOptimized(ThreeDScene):
    def construct(self):
        """
        Animate a comparison of brute-force and prefix-minimum approaches to Kadane's algorithm.
        
        Visualizes the sample array, contrasts quadratic window scanning with a linear prefix-minimum pass, displays the running algorithm state, replays the verified test result, and concludes with a complexity comparison.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Kadane via Prefix Sums")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        # ACT 1 -- cold open
        axes = ThreeDAxes(x_range=[0, len(nums), 1], y_range=[-6, 6, 2],
                           z_range=[-4, 4, 1], x_length=7, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, nums, height_scale=0.3)

        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.08))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.08))
        self.wait(0.3)

        # ACT 2 -- brute force sweep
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
        insight = Text("Insight: best window = running prefix minus the smallest prefix so far",
                        color=WHITE).scale(0.38)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # ACT 4 -- optimized single pass
        opt_label, opt_code = code_panel(self, OPT_CODE, "Prefix-min  O(n)", GOOD, scale=0.45)
        self.play(FadeIn(opt_label), FadeIn(opt_code))
        opt_hl = make_highlight(self, opt_code, 4, GOOD)
        self.play(Create(opt_hl))

        particle2 = Dot3D(radius=0.07, color=GOOD)
        particle2.move_to(cubes[0].get_top())
        trail2 = TracedPath(particle2.get_center, stroke_color=GOOD,
                             stroke_width=3, stroke_opacity=0.9)
        self.add(trail2, particle2)

        hud = Text("running = 0   minPrefix = 0   best = " + str(nums[0]),
                    color=GOOD).scale(0.36)
        self.add_fixed_in_frame_mobjects(hud)
        hud.to_edge(DOWN)
        self.play(FadeIn(hud))

        running = 0
        min_prefix = 0
        best = nums[0]
        for i, n in enumerate(nums):
            running += n
            best = max(best, running - min_prefix)
            min_prefix = min(min_prefix, running)
            new_hud = Text("running = " + str(running) + "   minPrefix = " + str(min_prefix) +
                            "   best = " + str(best), color=GOOD).scale(0.36)
            self.add_fixed_in_frame_mobjects(new_hud)
            new_hud.to_edge(DOWN)
            self.play(particle2.animate.move_to(cubes[i].get_top()),
                       opt_hl.animate.move_to(opt_code.code_lines[6]),
                       Transform(hud, new_hud), run_time=0.28)
            self.remove(new_hud)

        self.wait(0.4)
        self.play(FadeOut(opt_label), FadeOut(opt_code), FadeOut(opt_hl),
                   FadeOut(trail2), FadeOut(particle2), FadeOut(hud))

        # ACT 5 -- payoff
        self.move_camera(phi=0, theta=-90 * DEGREES, run_time=0.5)
        
        
        
        




        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q4_kadaneViaPrefixSums",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='[-2,1,-3,4,-1,2,1,-5,4]', fallback_output='6',
        )
        test_replay(self, _cap)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title))
        complexity_payoff(self, bf, opt, "brute O(n\u00b2)", "prefix-min O(n)")
