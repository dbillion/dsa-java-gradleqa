"""
Q16: Search in Rotated Sorted Array -- brute force O(n) linear scan vs
optimized O(log n) modified binary search.
Optimized source: dsa-java-gradleqa/Algorithms.java searchRotated() (real, verbatim).
Sample test: nums=[4,5,6,7,0,1,2], target=0 -> 4  (AlgorithmsTest.Q16_searchRotated)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight,
                        complexity_payoff)
from shapes3d import make_split_wedge

nums = [4, 5, 6, 7, 0, 1, 2]
target = 0

BRUTE_CODE = """static int bruteForceSearchRotated(int[] nums, int target) {
    for (int i = 0; i < nums.length; i++) {
        if (nums[i] == target) return i;
    }
    return -1;
}"""

OPT_CODE = """public static int searchRotated(int[] nums, int target) {
    int l = 0, r = nums.length - 1;
    while (l <= r) {
        int m = l + (r - l) / 2;
        if (nums[m] == target) return m;
        if (nums[l] <= nums[m]) {
            if (target >= nums[l] && target < nums[m]) r = m - 1; else l = m + 1;
        } else {
            if (target > nums[m] && target <= nums[r]) l = m + 1; else r = m - 1;
        }
    }
    return -1;
}"""


def bf(x):
    """Scale a value linearly for complexity visualization.
    
    Parameters:
    	x (int | float): The input value.
    
    Returns:
    	The input value multiplied by 10.
    """
    return x * 10


def opt(x):
    """
    Calculate the logarithmic complexity curve used for visualization.
    
    Parameters:
    	x (int or float): Input size.
    
    Returns:
    	float: The value of 25 times the base-2 logarithm of x plus 1.
    """
    return 25 * np.log2(x + 1)


class Q16SearchrotatedBruteVsOptimized(ThreeDScene):
    def construct(self):
        self.camera.background_color = DARK_BG
        title = fixed_title(self, f"Search Rotated Sorted Array  (target = {target})")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, len(nums), 1], y_range=[0, 10, 2],
                           z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, nums, height_scale=0.3)

        # ACT 1 -- cold open
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.1))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.1))
        self.wait(0.3)

        # ACT 2 -- brute force linear scan
        bf_label, bf_code = code_panel(self, BRUTE_CODE, "Brute force  O(n)", ACCENT)
        self.play(FadeIn(bf_label), FadeIn(bf_code))
        bf_hl = make_highlight(self, bf_code, 1, ACCENT)
        self.play(Create(bf_hl))

        particle = Dot3D(radius=0.07, color=ACCENT)
        particle.move_to(cubes[0].get_top())
        trail = TracedPath(particle.get_center, stroke_color=ACCENT,
                            stroke_width=1.5, stroke_opacity=0.5)
        self.add(trail, particle)

        found = -1
        for i, v in enumerate(nums):
            self.play(particle.animate.move_to(cubes[i].get_top()),
                       bf_hl.animate.move_to(bf_code.code_lines[2]), run_time=0.22)
            if v == target:
                found = i
                self.play(cubes[i].animate.set_color(GOOD),
                           bf_hl.animate.set_color(GOOD), run_time=0.3)
                break

        self.wait(0.3)
        self.play(FadeOut(bf_label), FadeOut(bf_code), FadeOut(bf_hl),
                   FadeOut(trail), FadeOut(particle))
        self.play(cubes[found].animate.set_color(CUBE_COLOR))

        # ACT 3 -- insight
        insight = Text("Insight: one half is always sorted -- a wedge can cut the other half away",
                        color=WHITE).scale(0.38)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # ACT 4 -- optimized binary search, wedge marks each elimination
        opt_label, opt_code = code_panel(self, OPT_CODE, "Optimized: binary search  O(log n)",
                                          GOOD, scale=0.45)
        self.play(FadeIn(opt_label), FadeIn(opt_code))
        opt_hl = make_highlight(self, opt_code, 2, GOOD)
        self.play(Create(opt_hl))

        particle2 = Dot3D(radius=0.07, color=GOOD)
        particle2.move_to(cubes[0].get_top())
        trail2 = TracedPath(particle2.get_center, stroke_color=GOOD,
                             stroke_width=3, stroke_opacity=0.9)
        self.add(trail2, particle2)

        l, r = 0, len(nums) - 1
        answer = -1
        while l <= r:
            m = l + (r - l) // 2
            wedge = make_split_wedge(axes, m + 0.5, y_height=1.4, color=GOOD)
            self.play(particle2.animate.move_to(cubes[m].get_top()),
                       opt_hl.animate.move_to(opt_code.code_lines[3]),
                       FadeIn(wedge), run_time=0.4)
            if nums[m] == target:
                answer = m
                self.play(opt_hl.animate.move_to(opt_code.code_lines[4]).set_color(ACCENT),
                           cubes[m].animate.set_color(GOOD), FadeOut(wedge), run_time=0.4)
                opt_hl.set_color(GOOD)
                break
            if nums[l] <= nums[m]:
                self.play(opt_hl.animate.move_to(opt_code.code_lines[6]), run_time=0.2)
                if nums[l] <= target < nums[m]:
                    dead = list(range(m, r + 1))
                    r = m - 1
                else:
                    dead = list(range(l, m + 1))
                    l = m + 1
            else:
                self.play(opt_hl.animate.move_to(opt_code.code_lines[8]), run_time=0.2)
                if nums[m] < target <= nums[r]:
                    dead = list(range(l, m + 1))
                    l = m + 1
                else:
                    dead = list(range(m, r + 1))
                    r = m - 1
            self.play(*[cubes[i].animate.set_opacity(0.2) for i in dead],
                       FadeOut(wedge), run_time=0.35)

        self.wait(0.4)
        result = Text(f"index {answer}", color=GOOD).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(0.6)
        self.play(FadeOut(opt_label), FadeOut(opt_code), FadeOut(opt_hl),
                   FadeOut(trail2), FadeOut(particle2), FadeOut(result))

        # ACT 5 -- payoff
        self.move_camera(phi=0, theta=-90 * DEGREES, run_time=0.5)
        
        
        
        




        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q16_searchRotated",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='[4,5,6,7,0,1,2], 0', fallback_output='4',
        )
        test_replay(self, _cap)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title))
        complexity_payoff(self, bf, opt, "linear scan O(n)", "binary search O(log n)")
