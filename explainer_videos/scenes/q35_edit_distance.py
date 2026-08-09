"""
Q35: Edit Distance -- brute force exponential recursion vs optimized O(n*m) DP table.
Optimized source: dsa-java-gradleqa/Algorithms.java editDistance() (real, verbatim).
Brute-force baseline: standard idiomatic naive recursion (insert/delete/replace/skip, no memo).
Sample test: "horse" -> "ros" needs 3 edits  (AlgorithmsTest.Q35_editDistance)
Solid: mesh grid over the (i, j) domain -- height encodes the DP value directly, per skill vocab.
"""
import numpy as np
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, ACCENT, GOOD, SCENE_SHIFT, fixed_title, code_panel, make_highlight, complexity_payoff

a, b = "horse", "ros"

BRUTE_CODE = """static int bruteForceEditDistance(String a, String b, int i, int j) {
    if (i == a.length()) return b.length() - j;
    if (j == b.length()) return a.length() - i;
    if (a.charAt(i) == b.charAt(j)) {
        return bruteForceEditDistance(a, b, i + 1, j + 1);
    }
    int insert = bruteForceEditDistance(a, b, i, j + 1);
    int delete = bruteForceEditDistance(a, b, i + 1, j);
    int replace = bruteForceEditDistance(a, b, i + 1, j + 1);
    return 1 + Math.min(insert, Math.min(delete, replace));
}  // no memo -- (i, j) states get re-solved from every path that reaches them"""

OPT_CODE = """public static int editDistance(String a, String b) {
    int[][] dp = new int[a.length() + 1][b.length() + 1];
    for (int i = 0; i <= a.length(); i++) dp[i][0] = i;
    for (int j = 0; j <= b.length(); j++) dp[0][j] = j;
    for (int i = 1; i <= a.length(); i++)
        for (int j = 1; j <= b.length(); j++)
            dp[i][j] = Math.min(Math.min(dp[i-1][j] + 1, dp[i][j-1] + 1),
                    dp[i-1][j-1] + (a.charAt(i-1) == b.charAt(j-1) ? 0 : 1));
    return dp[a.length()][b.length()];
}"""


class EditDistanceBruteVsOptimized(ThreeDScene):
    def construct(self):
        """
        Builds a 3D animation comparing brute-force recursive edit distance with bottom-up dynamic programming.
        
        The scene visualizes recursive state exploration, fills a dynamic-programming table for the configured strings, displays the computed edit distance, replays the corresponding test result, and compares the algorithms' complexity.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, f'Edit Distance  "{a}" \u2192 "{b}"')
        self.play(Write(title))
        self.set_camera_orientation(phi=60 * DEGREES, theta=-50 * DEGREES)

        n, m = len(a), len(b)
        axes = ThreeDAxes(x_range=[0, m + 1, 1], y_range=[0, n + 1, 1], z_range=[0, 6, 1],
                           x_length=4.5, y_length=4, z_length=2.5)
        axes.shift(SCENE_SHIFT)

        # mesh grid: one thin cube per (i, j) cell, height will encode dp value
        grid = {}
        for i in range(n + 1):
            for j in range(m + 1):
                cell = Cube(side_length=0.4, fill_color=ACCENT if False else "#3a3f4b",
                             fill_opacity=0.85, stroke_color=WHITE, stroke_width=0.5)
                cell.stretch_to_fit_height(0.15)
                cell.move_to(axes.c2p(j + 0.5, i + 0.5, 0))
                grid[(i, j)] = cell

        cells = VGroup(*grid.values())
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c) for c in cells.submobjects], lag_ratio=0.01), run_time=1.5)
        self.wait(0.3)

        # ACT 2 -- brute force: recursive descent through (i, j) states, capped + compressed
        bf_label, bf_code = code_panel(self, BRUTE_CODE, "Brute force  exponential (no memo)", ACCENT, scale=0.36)
        self.play(FadeIn(bf_label), FadeIn(bf_code))
        bf_hl = make_highlight(self, bf_code, 6, ACCENT)
        self.play(Create(bf_hl))

        particle = Dot3D(radius=0.06, color=ACCENT)
        particle.move_to(grid[(0, 0)].get_top())
        trail = TracedPath(particle.get_center, stroke_color=ACCENT,
                            stroke_width=1.0, stroke_opacity=0.4)
        self.add(trail, particle)

        hops = 0
        MAX_HOPS = 50

        def recurse(i, j, depth):
            """
            Animate a bounded traversal of edit-distance recursion states.
            
            Parameters:
                i (int): Current position in the first string.
                j (int): Current position in the second string.
                depth (int): Current recursion depth.
            """
            nonlocal hops
            if hops >= MAX_HOPS or depth > 6:
                return
            if i == n or j == m:
                return
            if a[i] == b[j]:
                self.play(particle.animate.move_to(grid[(min(i + 1, n), min(j + 1, m))].get_top()),
                           bf_hl.animate.move_to(bf_code.code_lines[4]), run_time=0.05, rate_func=linear)
                hops += 1
                recurse(i + 1, j + 1, depth + 1)
                return
            for (ni, nj) in [(i, j + 1), (i + 1, j), (i + 1, j + 1)]:
                if hops >= MAX_HOPS:
                    return
                self.play(particle.animate.move_to(grid[(min(ni, n), min(nj, m))].get_top()),
                           bf_hl.animate.move_to(bf_code.code_lines[7]), run_time=0.05, rate_func=linear)
                hops += 1
                recurse(ni, nj, depth + 1)

        recurse(0, 0, 0)
        overflow = Text("... three branches per mismatch -- the same (i, j) revisited from every path",
                         color=ACCENT).scale(0.32)
        self.add_fixed_in_frame_mobjects(overflow)
        overflow.to_edge(DOWN)
        self.play(Write(overflow))
        self.wait(0.6)
        self.play(FadeOut(overflow))
        self.play(FadeOut(bf_label), FadeOut(bf_code), FadeOut(bf_hl), FadeOut(trail), FadeOut(particle))

        # ACT 3 -- insight
        insight = Text("Insight: cache every (i, j) result once -- fill the grid bottom-up instead",
                        color=WHITE).scale(0.36)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # ACT 4 -- optimized: DP table, height = dp[i][j], filled row by row
        opt_label, opt_code = code_panel(self, OPT_CODE, "Optimized: DP table  O(n \u00d7 m)", GOOD, scale=0.4)
        self.play(FadeIn(opt_label), FadeIn(opt_code))
        opt_hl = make_highlight(self, opt_code, 6, GOOD)
        self.play(Create(opt_hl))

        dp = [[0] * (m + 1) for _ in range(n + 1)]
        for i in range(n + 1):
            dp[i][0] = i
        for j in range(m + 1):
            dp[0][j] = j

        def raise_cell(i, j, val):
            """
            Adjust a grid cell's height and position to visualize its value at the specified table coordinates.
            
            Parameters:
                i (int): The row index of the cell.
                j (int): The column index of the cell.
                val (float): The value represented by the cell's height.
            """
            h = max(val * 0.3, 0.15)
            grid[(i, j)].stretch_to_fit_height(h)
            grid[(i, j)].move_to(axes.c2p(j + 0.5, i + 0.5, 0)).shift(OUT * 0)
            grid[(i, j)].shift(np.array([0, 0, h / 2]))

        for i in range(n + 1):
            raise_cell(i, 0, dp[i][0])
        for j in range(m + 1):
            raise_cell(0, j, dp[0][j])
        self.play(*[grid[(i, 0)].animate for i in range(n + 1)], run_time=0.3)

        particle2 = Dot3D(radius=0.06, color=GOOD)
        particle2.move_to(grid[(1, 1)].get_top())
        self.add(particle2)

        for i in range(1, n + 1):
            for j in range(1, m + 1):
                dp[i][j] = min(dp[i - 1][j] + 1, dp[i][j - 1] + 1,
                                dp[i - 1][j - 1] + (0 if a[i - 1] == b[j - 1] else 1))
                raise_cell(i, j, dp[i][j])
                self.play(particle2.animate.move_to(grid[(i, j)].get_top()),
                           opt_hl.animate.move_to(opt_code.code_lines[6]), run_time=0.06, rate_func=linear)

        result = Text(f"edit distance = {dp[n][m]}", color=GOOD).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.next_to(opt_code, DOWN, buff=0.3)
        self.play(Write(result))
        self.wait(0.5)
        self.play(FadeOut(opt_label), FadeOut(opt_code), FadeOut(opt_hl), FadeOut(result), FadeOut(particle2))

        # ACT 5 -- payoff
        self.move_camera(phi=0, theta=-90 * DEGREES, run_time=0.5)
        
        
        
        




        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q35_editDistance",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='"horse", "ros"', fallback_output='3',
        )
        test_replay(self, _cap)
        self.play(FadeOut(axes), FadeOut(cells), FadeOut(title))
        complexity_payoff(self, lambda x: 3 ** min(x, 6), lambda x: x ** 2,
                           "brute force O(3^n)", "DP O(n \u00d7 m)",
                           x_range=(0, 8, 2), y_range=(0, 700, 100))
