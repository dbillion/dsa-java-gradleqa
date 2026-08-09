"""
Q36: 0/1 Knapsack -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java knapsack() (real, verbatim).
Sample test: knapsack(new int[]{1,3,4,5}, new int[]{1,4,5,7}, 7).value() == 9
             (AlgorithmsTest.Q36_knapsack)
Additive shape: prism grid (make_prism_grid) for the DP table.
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, ACCENT, GOOD, SCENE_SHIFT,
                       fixed_title, code_panel, make_highlight)
from shapes3d import make_prism_grid

WEIGHTS = [1, 3, 4, 5]
VALUES = [1, 4, 5, 7]
CAPACITY = 7

# Real DP table produced by the Java code above (same recurrence, same values).
DP = [[0] * (CAPACITY + 1) for _ in range(len(VALUES) + 1)]
for _i in range(1, len(VALUES) + 1):
    for _w in range(0, CAPACITY + 1):
        if _w >= WEIGHTS[_i - 1]:
            DP[_i][_w] = max(DP[_i - 1][_w],
                             DP[_i - 1][_w - WEIGHTS[_i - 1]] + VALUES[_i - 1])
        else:
            DP[_i][_w] = DP[_i - 1][_w]

CODE = """public static KnapsackResult knapsack(int[] weights, int[] values, int capacity) {
    int n = values.length;
    int[][] dp = new int[n + 1][capacity + 1];
    for (int i = 1; i <= n; i++)
        for (int w = 0; w <= capacity; w++)
            dp[i][w] = w >= weights[i-1]
                    ? Math.max(dp[i-1][w], dp[i-1][w-weights[i-1]] + values[i-1]) : dp[i-1][w];
    int w = capacity; var items = new ArrayList<Integer>();
    for (int i = n; i > 0 && dp[i][w] > 0; i--)
        if (dp[i][w] != dp[i-1][w]) { items.add(i-1); w -= weights[i-1]; }
    Collections.reverse(items);
    return new KnapsackResult(dp[n][capacity], items);
}"""

ROWS = len(VALUES) + 1
COLS = CAPACITY + 1


class Q36KnapsackWalkthrough(ThreeDScene):
    def construct(self):
        """
        Present a visual walkthrough of the 0/1 knapsack dynamic-programming algorithm, including table construction, backtracking, test verification, and complexity comparison.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "0/1 Knapsack")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, COLS, 1], y_range=[-ROWS, 1, 1],
                          z_range=[-4, 4, 1], x_length=5.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)

        # Act 1 -- cold open: the empty DP table as a prism grid
        prisms, _ = make_prism_grid(axes, ROWS, COLS, cell_values=None, cell_size=0.34, gap=0.05)
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(p, shift=OUT * 0.2) for p in prisms], lag_ratio=0.02))

        cap = Text("weights {1,3,4,5}   values {1,4,5,7}   capacity 7", color=WHITE).scale(0.35)
        self.add_fixed_in_frame_mobjects(cap)
        cap.to_edge(DOWN)
        self.play(Write(cap))
        self.wait(0.5)
        self.play(FadeOut(cap))

        # Act 2 -- walkthrough: fill the table row by row with the real dp values
        label, code = code_panel(self, CODE, "knapsack()", GOOD, scale=0.4)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 3, GOOD)
        self.play(Create(hl))

        filled, _ = make_prism_grid(axes, ROWS, COLS, cell_values=DP, cell_size=0.34, gap=0.05)

        for r in range(1, ROWS):
            self.play(hl.animate.move_to(code.code_lines[5]), run_time=0.15)
            anims = []
            for c in range(COLS):
                idx = r * COLS + c
                anims.append(Transform(prisms[idx], filled[idx]))
            self.play(LaggedStart(*anims, lag_ratio=0.05), run_time=0.9)

        # Act 2b -- backtrack for the chosen items
        self.play(hl.animate.move_to(code.code_lines[8]), run_time=0.3)
        best_idx = (ROWS - 1) * COLS + (COLS - 1)
        self.play(prisms[best_idx].animate.set_fill(GOOD, opacity=1.0), run_time=0.5)
        self.play(hl.animate.move_to(code.code_lines[9]), run_time=0.3)
        self.play(Indicate(prisms[3 * COLS + 7], color=ACCENT),
                  Indicate(prisms[2 * COLS + 3], color=ACCENT), run_time=0.8)
        self.play(hl.animate.move_to(code.code_lines[11]).set_color(ACCENT), run_time=0.3)
        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        # Act 3 -- key property
        insight = Text("Key property: each cell reuses the row above -- take it, or leave it",
                       color=WHITE).scale(0.36)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("best value = 9 (items 1 and 2)  --  O(n x capacity)", color=ACCENT).scale(0.46)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q36_knapsack",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='weights [1,3,4,5], values [1,4,5,7], W=7', fallback_output='9',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(2^n)", time_to=r"O(n*W)", space_from=r"O(n*W)", space_to=r"O(n*W)", why_time_from="brute subsets", why_time_to="DP table", why_space_from="DP table", why_space_to="DP table", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(prisms), FadeOut(title), FadeOut(result))
