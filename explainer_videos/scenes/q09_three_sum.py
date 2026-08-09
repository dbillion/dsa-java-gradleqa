"""
Q9: 3Sum -- brute force O(n^3) triple loop vs optimized O(n^2) sort + two-pointer.
Optimized source: dsa-java-gradleqa/Algorithms.java threeSum() (real, verbatim).
Brute-force baseline: standard idiomatic triple-nested-loop version.
Sample test: nums=[-1,0,1,2,-1,-4] -> [[-1,-1,2],[-1,0,1]]  (AlgorithmsTest.Q9_threeSum)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight,
                        complexity_payoff)

nums_raw = [-1, 0, 1, 2, -1, -4]
nums_sorted = sorted(nums_raw)  # [-4, -1, -1, 0, 1, 2]

BRUTE_CODE = """static List<List<Integer>> bruteForceThreeSum(int[] nums) {
    var result = new ArrayList<List<Integer>>();
    int n = nums.length;
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++)
            for (int k = j + 1; k < n; k++)
                if (nums[i] + nums[j] + nums[k] == 0) {
                    result.add(List.of(nums[i], nums[j], nums[k]));
                }
    return result;
}"""

OPT_CODE = """public static List<List<Integer>> threeSum(int[] nums) {
    Arrays.sort(nums);
    var result = new ArrayList<List<Integer>>();
    for (int i = 0; i < nums.length - 2; i++) {
        if (i > 0 && nums[i] == nums[i - 1]) continue;
        int l = i + 1, r = nums.length - 1;
        while (l < r) {
            int sum = nums[i] + nums[l] + nums[r];
            if (sum == 0) {
                result.add(List.of(nums[i], nums[l], nums[r]));
                l++; r--;
            } else if (sum < 0) l++; else r--;
        }
    }
    return result;
}"""


class ThreeSumBruteVsOptimized(ThreeDScene):
    def construct(self):
        """Create a Manim animation comparing brute-force and optimized 3Sum algorithms.
        
        The scene visualizes triplet enumeration, sorting with two-pointer traversal, verified output, and the corresponding complexity comparison.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "3Sum  (triplets summing to 0)")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, len(nums_raw), 1], y_range=[-6, 4, 2],
                           z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, nums_raw, height_scale=0.3)

        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.1))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.1))
        self.wait(0.3)

        # ACT 2 -- brute force: every triple
        bf_label, bf_code = code_panel(self, BRUTE_CODE, "Brute force  O(n\u00b3)", ACCENT, scale=0.48)
        self.play(FadeIn(bf_label), FadeIn(bf_code))
        bf_hl = make_highlight(self, bf_code, 3, ACCENT)
        self.play(Create(bf_hl))

        particle = Dot3D(radius=0.07, color=ACCENT)
        trail = TracedPath(particle.get_center, stroke_color=ACCENT,
                            stroke_width=1.2, stroke_opacity=0.4)
        self.add(trail, particle)

        n = len(nums_raw)
        hits = 0
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    mid = (cubes[i].get_top() + cubes[j].get_top() + cubes[k].get_top()) / 3
                    self.play(particle.animate.move_to(mid),
                               bf_hl.animate.move_to(bf_code.code_lines[5 + (hits % 1)]),
                               run_time=0.03, rate_func=linear)
                    if nums_raw[i] + nums_raw[j] + nums_raw[k] == 0:
                        hits += 1
                        self.play(bf_hl.animate.move_to(bf_code.code_lines[6]).set_color(GOOD),
                                   run_time=0.1)
                        bf_hl.set_color(ACCENT)
            if i > 1:  # skill: compress the repetitive middle for anything past a few beats
                break

        self.wait(0.2)
        self.play(FadeOut(bf_label), FadeOut(bf_code), FadeOut(bf_hl),
                   FadeOut(trail), FadeOut(particle))

        # ACT 3 -- insight
        insight = Text("Insight: sort first -- then a fixed i lets two pointers close in",
                        color=WHITE).scale(0.4)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))
        self.play(*[cubes[i].animate.move_to(axes.c2p(idx + 0.5, 0, 0)).shift(
            UP * max(abs(nums_sorted[idx]) * 0.3, 0.3) / 2)
            for idx, i in enumerate(sorted(range(n), key=lambda t: nums_raw[t]))],
            run_time=1.0)

        # ACT 4 -- optimized: sorted two-pointer
        opt_label, opt_code = code_panel(self, OPT_CODE, "Optimized: sort + two-pointer  O(n\u00b2)",
                                          GOOD, scale=0.46)
        self.play(FadeIn(opt_label), FadeIn(opt_code))
        opt_hl = make_highlight(self, opt_code, 5, GOOD)
        self.play(Create(opt_hl))

        particle2 = Dot3D(radius=0.07, color=GOOD)
        trail2 = TracedPath(particle2.get_center, stroke_color=GOOD,
                             stroke_width=2.5, stroke_opacity=0.8)
        self.add(trail2, particle2)

        sorted_cubes = [cubes[i] for i in sorted(range(n), key=lambda t: nums_raw[t])]
        for i in range(n - 2):
            if i > 0 and nums_sorted[i] == nums_sorted[i - 1]:
                continue
            l, r = i + 1, n - 1
            while l < r:
                mid = (sorted_cubes[i].get_top() + sorted_cubes[l].get_top()
                       + sorted_cubes[r].get_top()) / 3
                self.play(particle2.animate.move_to(mid),
                           opt_hl.animate.move_to(opt_code.code_lines[7]), run_time=0.15)
                s = nums_sorted[i] + nums_sorted[l] + nums_sorted[r]
                if s == 0:
                    self.play(opt_hl.animate.move_to(opt_code.code_lines[9]).set_color(ACCENT),
                               sorted_cubes[i].animate.set_color(GOOD),
                               sorted_cubes[l].animate.set_color(GOOD),
                               sorted_cubes[r].animate.set_color(GOOD), run_time=0.2)
                    opt_hl.set_color(GOOD)
                    l += 1
                    r -= 1
                elif s < 0:
                    l += 1
                else:
                    r -= 1

        self.wait(0.3)
        self.play(FadeOut(opt_label), FadeOut(opt_code), FadeOut(opt_hl),
                   FadeOut(trail2), FadeOut(particle2))

        # ACT 5 -- payoff
        self.move_camera(phi=0, theta=-90 * DEGREES, run_time=0.5)
        
        
        
        




        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q9_threeSum",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='[-1,0,1,2,-1,-4]', fallback_output='[[-1,-1,2],[-1,0,1]]',
        )
        test_replay(self, _cap)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title))
        complexity_payoff(self, lambda x: x ** 3, lambda x: x ** 2,
                           "brute force O(n\u00b3)", "sort + 2-ptr O(n\u00b2)",
                           x_range=(0, 8, 2), y_range=(0, 500, 100))
