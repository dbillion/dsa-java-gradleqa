"""
Q40: Count Inversions -- brute force O(n^2) all pairs vs optimized O(n log n) merge-sort count.
Optimized source: dsa-java-gradleqa/Algorithms.java countInversions()/mergeSortCount() (real).
Brute-force baseline: standard idiomatic nested-loop pair-count version.
Sample test: [2,4,1,3,5] -> 3 inversions  (AlgorithmsTest.Q40_countInversions)
"""
import math
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight,
                        complexity_payoff)

arr = [2, 4, 1, 3, 5]

BRUTE_CODE = """static int bruteForceCountInversions(int[] a) {
    int count = 0;
    for (int i = 0; i < a.length; i++) {
        for (int j = i + 1; j < a.length; j++) {
            if (a[i] > a[j]) {
                count++;
            }
        }
    }
    return count;
}"""

OPT_CODE = """public static int countInversions(int[] a) {
    return mergeSortCount(a, 0, a.length - 1, new int[a.length]);
}
private static int mergeSortCount(int[] a, int l, int r, int[] tmp) {
    if (l >= r) return 0;
    int mid = (l + r) / 2;
    int cnt = mergeSortCount(a, l, mid, tmp) + mergeSortCount(a, mid + 1, r, tmp);
    int i = l, j = mid + 1, k = l;
    while (i <= mid && j <= r) {
        if (a[i] <= a[j]) tmp[k++] = a[i++];
        else { tmp[k++] = a[j++]; cnt += mid - i + 1; }
    }
    // ... copy remainder, then a[l..r] = tmp[l..r]
    return cnt;
}"""


class CountInversionsBruteVsOptimized(ThreeDScene):
    def construct(self):
        """Animate a visual comparison of brute-force and merge-sort inversion counting.
        
        The scene demonstrates inversion counting for the array ``[2, 4, 1, 3, 5]``,
        replays the corresponding verification test, and compares the time complexity
        of both approaches.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Count Inversions")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, len(arr), 1], y_range=[0, 6, 1],
                           z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, arr, height_scale=0.5)

        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.1))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.1))
        self.wait(0.3)

        # ACT 2 -- brute force: every pair
        bf_label, bf_code = code_panel(self, BRUTE_CODE, "Brute force  O(n\u00b2)", ACCENT)
        self.play(FadeIn(bf_label), FadeIn(bf_code))
        bf_hl = make_highlight(self, bf_code, 3, ACCENT)
        self.play(Create(bf_hl))

        particle = Dot3D(radius=0.07, color=ACCENT)
        trail = TracedPath(particle.get_center, stroke_color=ACCENT,
                            stroke_width=1.5, stroke_opacity=0.5)
        self.add(trail, particle)

        n = len(arr)
        count = 0
        for i in range(n):
            for j in range(i + 1, n):
                mid = (cubes[i].get_top() + cubes[j].get_top()) / 2
                self.play(particle.animate.move_to(mid),
                           bf_hl.animate.move_to(bf_code.code_lines[3]), run_time=0.1)
                if arr[i] > arr[j]:
                    count += 1
                    self.play(bf_hl.animate.move_to(bf_code.code_lines[4]).set_color(GOOD),
                               run_time=0.1)
                    bf_hl.set_color(ACCENT)

        self.wait(0.2)
        self.play(FadeOut(bf_label), FadeOut(bf_code), FadeOut(bf_hl),
                   FadeOut(trail), FadeOut(particle))

        # ACT 3 -- insight
        insight = Text("Insight: a merge already compares across halves -- count crossings for free",
                        color=WHITE).scale(0.38)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # ACT 4 -- optimized: merge-sort with crossing count
        opt_label, opt_code = code_panel(self, OPT_CODE, "Optimized: merge-sort count  O(n log n)",
                                          GOOD, scale=0.42)
        self.play(FadeIn(opt_label), FadeIn(opt_code))
        opt_hl = make_highlight(self, opt_code, 9, GOOD)
        self.play(Create(opt_hl))

        particle2 = Dot3D(radius=0.07, color=GOOD)
        trail2 = TracedPath(particle2.get_center, stroke_color=GOOD,
                             stroke_width=3, stroke_opacity=0.9)
        self.add(trail2, particle2)

        def merge_count(l, r):
            """
            Count inversions across the specified array range during merge-sort processing.
            
            Parameters:
            	l (int): Inclusive start index of the range.
            	r (int): Inclusive end index of the range.
            
            Returns:
            	int: The number of inversions found in the range.
            """
            nonlocal_cnt = 0
            if l >= r:
                return 0
            mid = (l + r) // 2
            nonlocal_cnt += merge_count(l, mid)
            nonlocal_cnt += merge_count(mid + 1, r)
            i, j = l, mid + 1
            while i <= mid and j <= r:
                pt = (cubes[i].get_top() + cubes[j].get_top()) / 2
                self.play(particle2.animate.move_to(pt),
                           opt_hl.animate.move_to(opt_code.code_lines[9]), run_time=0.25)
                if arr[i] <= arr[j]:
                    i += 1
                else:
                    nonlocal_cnt += mid - i + 1
                    self.play(opt_hl.animate.move_to(opt_code.code_lines[10]).set_color(ACCENT),
                               run_time=0.15)
                    opt_hl.set_color(GOOD)
                    j += 1
            return nonlocal_cnt

        total = merge_count(0, n - 1)

        self.wait(0.3)
        self.play(FadeOut(opt_label), FadeOut(opt_code), FadeOut(opt_hl),
                   FadeOut(trail2), FadeOut(particle2))

        # ACT 5 -- payoff
        self.move_camera(phi=0, theta=-90 * DEGREES, run_time=0.5)
        
        
        
        




        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q40_countInversions",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='[2,4,1,3,5]', fallback_output='3',
        )
        test_replay(self, _cap)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title))
        complexity_payoff(self, lambda x: x ** 2,
                           lambda x: x * math.log2(x) if x > 1 else 0,
                           "brute force O(n\u00b2)", "merge-sort O(n log n)")
