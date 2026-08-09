"""
Q39: Kth Smallest Element -- brute force O(n log n) full sort vs optimized average O(n) quickselect.
Optimized source: dsa-java-gradleqa/Algorithms.java kthSmallest()/quickselect() (real, verbatim).
Brute-force baseline: standard idiomatic "sort everything, then index" version.
Sample test: [7,10,4,3,20,15], k=3 -> 7  (AlgorithmsTest.Q39_kthSmallEst)
"""
import math
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight,
                        complexity_payoff)

arr = [7, 10, 4, 3, 20, 15]
k = 3

BRUTE_CODE = """static int bruteForceKthSmallest(int[] a, int k) {
    int[] sorted = a.clone();
    Arrays.sort(sorted);          // O(n log n), full order not needed
    return sorted[k - 1];
}"""

OPT_CODE = """public static int kthSmallest(int[] a, int k) {
    var list = Arrays.stream(a).boxed().collect(Collectors.toList());
    return quickselect(list, k - 1);
}
private static int quickselect(List<Integer> l, int k) {
    if (l.size() == 1) return l.get(0);
    int pivot = l.get(l.size() / 2);
    var lo = new ArrayList<Integer>(); var hi = new ArrayList<Integer>();
    var eq = new ArrayList<Integer>();
    for (int x : l) { if (x < pivot) lo.add(x); else if (x > pivot) hi.add(x); else eq.add(x); }
    if (k < lo.size()) return quickselect(lo, k);
    if (k < lo.size() + eq.size()) return pivot;
    return quickselect(hi, k - lo.size() - eq.size());
}"""


class KthSmallestBruteVsOptimized(ThreeDScene):
    def construct(self):
        """Constructs a 3D animation comparing full sorting with quickselect for finding the kth smallest element."""
        self.camera.background_color = DARK_BG
        title = fixed_title(self, f"{k}rd Smallest Element")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, len(arr), 1], y_range=[0, 22, 4],
                           z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, arr, height_scale=0.2)

        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.1))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.1))
        self.wait(0.3)

        # ACT 2 -- brute force: full sort
        bf_label, bf_code = code_panel(self, BRUTE_CODE, "Brute force  O(n log n) full sort", ACCENT)
        self.play(FadeIn(bf_label), FadeIn(bf_code))
        bf_hl = make_highlight(self, bf_code, 2, ACCENT)
        self.play(Create(bf_hl))

        particle = Dot3D(radius=0.07, color=ACCENT)
        particle.move_to(cubes[0].get_top())
        trail = TracedPath(particle.get_center, stroke_color=ACCENT,
                            stroke_width=1.5, stroke_opacity=0.5)
        self.add(trail, particle)

        order = sorted(range(len(arr)), key=lambda i: arr[i])
        for idx in order:
            self.play(particle.animate.move_to(cubes[idx].get_top()), run_time=0.15)
        target_cube_idx = order[k - 1]
        self.play(bf_hl.animate.move_to(bf_code.code_lines[3]).set_color(GOOD),
                   cubes[target_cube_idx].animate.set_color(GOOD), run_time=0.3)

        self.wait(0.2)
        self.play(FadeOut(bf_label), FadeOut(bf_code), FadeOut(bf_hl),
                   FadeOut(trail), FadeOut(particle))
        self.play(cubes[target_cube_idx].animate.set_color(CUBE_COLOR))

        # ACT 3 -- insight
        insight = Text("Insight: you don't need full order -- only one pivot split matters",
                        color=WHITE).scale(0.4)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # ACT 4 -- optimized: quickselect, discard the irrelevant half each round
        opt_label, opt_code = code_panel(self, OPT_CODE, "Optimized: quickselect  avg O(n)",
                                          GOOD, scale=0.42)
        self.play(FadeIn(opt_label), FadeIn(opt_code))
        opt_hl = make_highlight(self, opt_code, 6, GOOD)
        self.play(Create(opt_hl))

        particle2 = Dot3D(radius=0.07, color=GOOD)
        trail2 = TracedPath(particle2.get_center, stroke_color=GOOD,
                             stroke_width=3, stroke_opacity=0.9)
        self.add(trail2, particle2)

        def quickselect_visual(indices, target_rank):
            """
            Visualize quickselect partitioning and identify the index of the requested-ranked element.
            
            Parameters:
                indices (list[int]): Array positions currently under consideration.
                target_rank (int): Zero-based rank to locate within the selected positions.
            
            Returns:
                int: Array index of the element at the requested rank.
            """
            pivot_idx = indices[len(indices) // 2]
            pivot_val = arr[pivot_idx]
            self.play(particle2.animate.move_to(cubes[pivot_idx].get_top()),
                       opt_hl.animate.move_to(opt_code.code_lines[6]),
                       cubes[pivot_idx].animate.set_color(ACCENT), run_time=0.4)
            lo = [i for i in indices if arr[i] < pivot_val]
            eq = [i for i in indices if arr[i] == pivot_val]
            hi = [i for i in indices if arr[i] > pivot_val]
            self.play(*[cubes[i].animate.shift(DOWN * 0.3) for i in lo],
                       *[cubes[i].animate.shift(UP * 0.3) for i in hi], run_time=0.4)
            if target_rank < len(lo):
                self.play(opt_hl.animate.move_to(opt_code.code_lines[9]), run_time=0.15)
                return quickselect_visual(lo, target_rank) if len(lo) > 1 else lo[0]
            elif target_rank < len(lo) + len(eq):
                self.play(opt_hl.animate.move_to(opt_code.code_lines[10]).set_color(ACCENT),
                           cubes[pivot_idx].animate.set_color(GOOD), run_time=0.3)
                opt_hl.set_color(GOOD)
                return pivot_idx
            else:
                self.play(opt_hl.animate.move_to(opt_code.code_lines[11]), run_time=0.15)
                new_rank = target_rank - len(lo) - len(eq)
                return quickselect_visual(hi, new_rank) if len(hi) > 1 else hi[0]

        result_idx = quickselect_visual(list(range(len(arr))), k - 1)

        self.wait(0.3)
        self.play(FadeOut(opt_label), FadeOut(opt_code), FadeOut(opt_hl),
                   FadeOut(trail2), FadeOut(particle2))

        # ACT 5 -- payoff
        self.move_camera(phi=0, theta=-90 * DEGREES, run_time=0.5)
        
        
        
        




        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q39_kthSmallest",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='[7,10,4,3,20,15], 3', fallback_output='7',
        )
        test_replay(self, _cap)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title))
        complexity_payoff(self, lambda x: x * math.log2(x) if x > 1 else 0, lambda x: x,
                           "sort O(n log n)", "quickselect avg O(n)")
