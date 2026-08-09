"""
Q3: Two Sum -- brute force O(n^2) pair check vs optimized O(n) hashmap.
Optimized source: dsa-java-gradleqa/Algorithms.java twoSum() (real, verbatim).
Brute-force baseline: standard idiomatic nested-loop version (not in the repo).
Sample test: nums=[2,7,11,15], target=9 -> indices [0,1]  (AlgorithmsTest.Q3_twoSum)
"""
from manim import *
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight,
                        complexity_payoff, test_panel,
                        complexity_v2, test_replay, run_test_and_capture)

nums = [2, 7, 11, 15]
target = 9

BRUTE_CODE = """static int[] bruteForceTwoSum(int[] nums, int target) {
    for (int i = 0; i < nums.length; i++) {
        for (int j = i + 1; j < nums.length; j++) {
            if (nums[i] + nums[j] == target) {
                return new int[]{i, j};
            }
        }
    }
    throw new NoSuchElementException("no solution");
}"""

OPT_CODE = """public static int[] twoSum(int[] nums, int target) {
    var seen = new HashMap<Integer, Integer>();
    for (int i = 0; i < nums.length; i++) {
        int complement = target - nums[i];
        if (seen.containsKey(complement)) {
            return new int[]{seen.get(complement), i};
        }
        seen.put(nums[i], i);
    }
    throw new NoSuchElementException("no two sum solution");
}"""


class TwoSumBruteVsOptimized(ThreeDScene):
    def construct(self):
        """Animate a comparison of brute-force and hashmap-based solutions to the Two Sum problem.
        
        The scene visualizes pair checking, the optimized single-pass lookup, test verification,
        and the resulting time-space complexity trade-off.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, f"Two Sum  (target = {target})")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, len(nums), 1], y_range=[-2, 18, 4],
                           z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, nums, height_scale=0.22)

        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.1))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.1))
        self.wait(0.3)

        # ACT 2 -- brute force
        bf_label, bf_code = code_panel(self, BRUTE_CODE, "Brute force  O(n\u00b2)", ACCENT)
        self.play(FadeIn(bf_label), FadeIn(bf_code))
        bf_hl = make_highlight(self, bf_code, 1, ACCENT)
        self.play(Create(bf_hl))

        particle = Dot3D(radius=0.07, color=ACCENT)
        particle.move_to(cubes[0].get_top())
        trail = TracedPath(particle.get_center, stroke_color=ACCENT,
                            stroke_width=1.5, stroke_opacity=0.5)
        self.add(trail, particle)

        found = None
        for i in range(len(nums)):
            self.play(bf_hl.animate.move_to(bf_code.code_lines[1]), run_time=0.12)
            for j in range(i + 1, len(nums)):
                self.play(particle.animate.move_to(cubes[i].get_top()),
                           bf_hl.animate.move_to(bf_code.code_lines[2]), run_time=0.1)
                self.play(particle.animate.move_to(cubes[j].get_top()),
                           bf_hl.animate.move_to(bf_code.code_lines[3]), run_time=0.1)
                if nums[i] + nums[j] == target:
                    found = (i, j)
                    self.play(bf_hl.animate.move_to(bf_code.code_lines[4]).set_color(GOOD),
                               cubes[i].animate.set_color(GOOD), cubes[j].animate.set_color(GOOD),
                               run_time=0.3)
                    break
            if found:
                break

        self.wait(0.3)
        self.play(FadeOut(bf_label), FadeOut(bf_code), FadeOut(bf_hl),
                   FadeOut(trail), FadeOut(particle))
        self.play(cubes[found[0]].animate.set_color(CUBE_COLOR),
                   cubes[found[1]].animate.set_color(CUBE_COLOR))

        # ACT 3 -- insight
        insight = Text("Insight: remember what you've seen -- trade time for a lookup",
                        color=WHITE).scale(0.4)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # ACT 4 -- optimized (hashmap, one pass)
        opt_label, opt_code = code_panel(self, OPT_CODE, "Optimized: HashMap  O(n)", GOOD, scale=0.5)
        self.play(FadeIn(opt_label), FadeIn(opt_code))
        opt_hl = make_highlight(self, opt_code, 2, GOOD)
        self.play(Create(opt_hl))

        particle2 = Dot3D(radius=0.07, color=GOOD)
        particle2.move_to(cubes[0].get_top())
        trail2 = TracedPath(particle2.get_center, stroke_color=GOOD,
                             stroke_width=3, stroke_opacity=0.9)
        self.add(trail2, particle2)

        seen = {}
        for i, n in enumerate(nums):
            self.play(particle2.animate.move_to(cubes[i].get_top()),
                       opt_hl.animate.move_to(opt_code.code_lines[3]), run_time=0.3)
            complement = target - n
            if complement in seen:
                self.play(opt_hl.animate.move_to(opt_code.code_lines[4]).set_color(ACCENT),
                           cubes[seen[complement]].animate.set_color(GOOD),
                           cubes[i].animate.set_color(GOOD), run_time=0.4)
                opt_hl.set_color(GOOD)
                break
            seen[n] = i
            self.play(opt_hl.animate.move_to(opt_code.code_lines[7]), run_time=0.15)

        self.wait(0.3)
        self.play(FadeOut(opt_label), FadeOut(opt_code), FadeOut(opt_hl),
                   FadeOut(trail2), FadeOut(particle2))

        # ACT 5 -- payoff
        self.move_camera(phi=0, theta=-90 * DEGREES, run_time=0.5)
        
        
        
        




        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q3_twoSum",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
        )
        test_replay(self, _cap, test_code="""@Test void Q3_twoSum() {
    int[] nums = {2, 7, 11, 15};
    int target = 9;
    int[] result = Algorithms.twoSum(nums, target);
    Logger.getLogger("dsa.replay").info(
        "REPLAY: method=twoSum input=" + java.util.Arrays.toString(nums)
        + " target=" + target + " output=" + java.util.Arrays.toString(result));
    assertArrayEquals(new int[]{0,1}, result);
}""")
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title))
        complexity_v2(
            self,
            time_from=r"O(n^2)", time_to=r"O(n)",
            space_from=r"O(1)", space_to=r"O(n)",
            why_time_from="every pair checked",
            why_time_to="one hash lookup per element",
            why_space_from="no extra storage",
            why_space_to="hash map stores seen values",
            scale=0.55 * 1.15,
        )
