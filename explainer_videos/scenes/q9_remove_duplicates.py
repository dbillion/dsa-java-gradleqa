"""
Q9: Remove Duplicates from Sorted Array -- single-path walkthrough.
Source: dsa-java-gradleqa/Algorithms.java removeDuplicates() (real, verbatim).
Sample test: a = {1,1,2,2,3} -> returns 3, a becomes {1,2,3,2,3}
             (AlgorithmsTest.Q9_removeDuplicates)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT, make_cube_row, fixed_title, code_panel, make_highlight

nums = [1, 1, 2, 2, 3]
expected_k = 3
expected_arr = [1, 2, 3, 2, 3]

CODE = """public static int removeDuplicates(int[] nums) {
    if (nums.length == 0) return 0;
    int k = 1;
    for (int i = 1; i < nums.length; i++) if (nums[i] != nums[k - 1]) nums[k++] = nums[i];
    return k;
}"""


class Q9RemoveduplicatesWalkthrough(ThreeDScene):
    def construct(self):
        """Render a 3D walkthrough of in-place duplicate removal from a sorted array.
        
        The scene animates the read and write pointers, displays the compacted result,
        explains the single-pass property, and presents the algorithm's complexity.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Remove Duplicates (in place)")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, len(nums), 1], y_range=[0, 6, 2],
                          z_range=[-4, 4, 1], x_length=6, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, nums, height_scale=0.6)

        # Act 1 -- cold open: the sorted array with its duplicate runs
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.12))
        self.play(FadeIn(labels))
        self.wait(0.3)

        # Act 2 -- walkthrough: write pointer k trails the read pointer i
        label, code = code_panel(self, CODE, "removeDuplicates()", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 2, GOOD)
        self.play(Create(hl))

        arr = list(nums)
        k = 1
        readout = Text("k = 1", color=GOOD).scale(0.42)
        self.add_fixed_in_frame_mobjects(readout)
        readout.to_edge(DOWN)
        self.play(Write(readout))

        k_marker = SurroundingRectangle(cubes[1], color=GOOD, buff=0.1)
        i_marker = SurroundingRectangle(cubes[1], color=ACCENT, buff=0.16)
        self.play(Create(k_marker), Create(i_marker))

        for i in range(1, len(arr)):
            self.play(hl.animate.move_to(code.code_lines[3]),
                      i_marker.animate.move_to(cubes[i].get_center()), run_time=0.35)
            if arr[i] != arr[k - 1]:
                arr[k] = arr[i]
                new_lbl = Text(str(arr[k]), color=WHITE).scale(0.32)
                new_lbl.rotate(90 * DEGREES, axis=RIGHT)
                new_lbl.move_to(labels[k].get_center())
                self.play(cubes[k].animate.set_fill(GOOD, opacity=0.95),
                          Transform(labels[k], new_lbl),
                          k_marker.animate.move_to(cubes[k].get_center()), run_time=0.45)
                k += 1
                new_read = Text("k = %d   kept: %s" % (k, str(arr[:k])), color=GOOD).scale(0.42)
                self.add_fixed_in_frame_mobjects(new_read)
                new_read.to_edge(DOWN)
                self.play(Transform(readout, new_read), run_time=0.25)
            else:
                self.play(cubes[i].animate.set_fill(ACCENT, opacity=0.5), run_time=0.25)

        self.play(hl.animate.move_to(code.code_lines[4]).set_color(ACCENT), run_time=0.25)
        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(readout),
                  FadeOut(k_marker), FadeOut(i_marker))

        # Act 3 -- key property
        insight = Text("Key property: sortedness means duplicates are adjacent, so one "
                       "write pointer compacts the array in a single pass",
                       color=WHITE).scale(0.34)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("k = 3, array = [1, 2, 3, 2, 3]  --  O(n) time, O(1) space",
                      color=ACCENT).scale(0.44)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q9_removeDuplicates",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='[1,1,2,2,3]', fallback_output='3',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n)", time_to=r"O(n)", space_from=r"O(1)", space_to=r"O(1)", why_time_from="two pointers", why_time_to="single pass", why_space_from="in place", why_space_to="no extra storage", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title), FadeOut(result))
