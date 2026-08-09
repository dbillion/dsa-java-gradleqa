"""
Q15: Binary Search -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java binarySearch() (real, verbatim).
Sample test: nums=[-1,0,3,5,9,12], target=9 -> index 4  (AlgorithmsTest.Q15_binarySearch)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT, make_cube_row, fixed_title, code_panel, make_highlight

nums = [-1, 0, 3, 5, 9, 12]
target = 9

CODE = """public static int binarySearch(int[] nums, int target) {
    int l = 0, r = nums.length - 1;
    while (l <= r) {
        int m = l + (r - l) / 2;
        if (nums[m] == target) return m;
        if (nums[m] < target) l = m + 1; else r = m - 1;
    }
    return -1;
}"""


class BinarySearchWalkthrough(ThreeDScene):
    def construct(self):
        """
        Constructs a 3D animation that demonstrates binary search for target 9 in a sorted array.
        
        The scene visualizes midpoint checks, eliminates invalid halves, highlights the matching
        value at index 4, and presents the algorithm's time and space complexity.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, f"Binary Search  (target = {target})")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, len(nums), 1], y_range=[-2, 14, 4],
                           z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, nums, height_scale=0.2)

        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.1))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.1))
        self.wait(0.3)

        # Act 2 -- the walkthrough
        label, code = code_panel(self, CODE, "binarySearch()", GOOD)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 3, GOOD)
        self.play(Create(hl))

        particle = Dot3D(radius=0.08, color=GOOD)
        self.add(particle)

        l, r = 0, len(nums) - 1
        while l <= r:
            m = l + (r - l) // 2
            self.play(particle.animate.move_to(cubes[m].get_top()),
                       hl.animate.move_to(code.code_lines[3]), run_time=0.5)
            if nums[m] == target:
                self.play(hl.animate.move_to(code.code_lines[4]).set_color(ACCENT),
                           cubes[m].animate.set_color(ACCENT), run_time=0.4)
                break
            elif nums[m] < target:
                self.play(hl.animate.move_to(code.code_lines[5]),
                           *[FadeOut(cubes[i]) for i in range(l, m + 1) if i <= r], run_time=0.4)
                l = m + 1
            else:
                self.play(hl.animate.move_to(code.code_lines[5]),
                           *[FadeOut(cubes[i]) for i in range(m, r + 1)], run_time=0.4)
                r = m - 1

        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(particle))

        # Act 3 -- key property
        insight = Text("Key property: the array is sorted -- half the space is provably wrong every step",
                        color=WHITE).scale(0.36)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text(f"found at index {m}  --  O(log n)", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q15_binarySearch",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='[-1,0,3,5,9,12], 9', fallback_output='4',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n)", time_to=r"O(log n)", space_from=r"O(1)", space_to=r"O(1)", why_time_from="linear scan", why_time_to="halve each step", why_space_from="two pointers", why_space_to="in place", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title), FadeOut(result))
