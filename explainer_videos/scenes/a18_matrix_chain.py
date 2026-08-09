"""
A18: Matrix Chain Multiplication -- single-path walkthrough.
Source: dsa-java-gradleqa/Algorithms.java matrixChain() (real, verbatim).
Sample test: matrixChain({10,20,30}) == 6000  (AlgorithmsTest.A18_matrixChain)
Additive shape: make_prism_grid -- the interval DP table.
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, ACCENT, GOOD, SCENE_SHIFT, fixed_title, code_panel, make_highlight
from shapes3d import make_prism_grid

dims = [10, 20, 30]
N = len(dims) - 1  # 2 matrices: 10x20 and 20x30

CODE = """public static int matrixChain(int[] dims) {
    int n = dims.length - 1;
    int[][] dp = new int[n][n];
    for (int len = 2; len <= n; len++)
        for (int i = 0; i < n - len + 1; i++) {
            int j = i + len - 1; dp[i][j] = Integer.MAX_VALUE;
            for (int k = i; k < j; k++)
                dp[i][j] = Math.min(dp[i][j], dp[i][k] + dp[k+1][j] + dims[i]*dims[k+1]*dims[j+1]);
        }
    return dp[0][n-1];
}"""


def solve(d):
    """
    Compute minimum matrix-chain multiplication costs and record completed intervals.
    
    Parameters:
    	d (list): Matrix dimensions, where consecutive values define each matrix's shape.
    
    Returns:
    	tuple: The dynamic-programming cost table and a list of `(start, end, cost)` records for each completed subchain.
    """
    n = len(d) - 1
    dp = [[0] * n for _ in range(n)]
    steps = []
    for length in range(2, n + 1):
        for i in range(0, n - length + 1):
            j = i + length - 1
            best = None
            for k in range(i, j):
                cand = dp[i][k] + dp[k + 1][j] + d[i] * d[k + 1] * d[j + 1]
                if best is None or cand < best:
                    best = cand
            dp[i][j] = best
            steps.append((i, j, best))
    return dp, steps


class A18MatrixchainWalkthrough(ThreeDScene):
    def construct(self):
        """
        Builds a 3D walkthrough of the matrix-chain multiplication dynamic programming algorithm.
        
        The scene visualizes interval-cost computation, highlights the optimal result, and presents
        the algorithm's time and space complexity.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Matrix Chain Multiplication")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, 3, 1], y_range=[-3, 1, 1],
                          z_range=[-2, 2, 1], x_length=4, y_length=4, z_length=2.5)
        axes.shift(SCENE_SHIFT)

        dp, steps = solve(dims)
        empty = [[0] * N for _ in range(N)]
        prisms, cell_labels = make_prism_grid(axes, N, N, cell_values=empty, cell_size=0.5)

        # Act 1 -- cold open: the chain and its empty cost table
        chain = Text("dims = {10, 20, 30}   ->   A(10x20) . B(20x30)", color=WHITE).scale(0.42)
        self.add_fixed_in_frame_mobjects(chain)
        chain.to_edge(DOWN)
        self.play(Create(axes), Write(chain), run_time=1)
        self.play(LaggedStart(*[FadeIn(p, shift=OUT * 0.2) for p in prisms], lag_ratio=0.1))
        self.play(FadeIn(cell_labels))
        self.wait(0.6)
        self.play(FadeOut(chain))

        # Act 2 -- walkthrough: fill intervals by increasing length
        label, code = code_panel(self, CODE, "matrixChain()", GOOD, scale=0.43)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 3, GOOD)
        self.play(Create(hl))

        readout = Text("dp filled by increasing chain length", color=GOOD).scale(0.4)
        self.add_fixed_in_frame_mobjects(readout)
        readout.to_edge(DOWN)
        self.play(Write(readout))

        for (i, j, v) in steps:
            idx = i * N + j
            self.play(hl.animate.move_to(code.code_lines[5]), run_time=0.3)
            self.play(hl.animate.move_to(code.code_lines[7]), run_time=0.4)
            new_lbl = Text(str(v), color=WHITE).scale(0.22)
            new_lbl.rotate(90 * DEGREES, axis=RIGHT)
            new_lbl.move_to(cell_labels[idx].get_center())
            self.play(prisms[idx].animate.stretch_to_fit_height(0.55).set_fill(GOOD, opacity=0.92),
                      Transform(cell_labels[idx], new_lbl), run_time=0.5)
            new_read = Text("dp[%d][%d] = %d" % (i, j, v), color=GOOD).scale(0.4)
            self.add_fixed_in_frame_mobjects(new_read)
            new_read.to_edge(DOWN)
            self.play(Transform(readout, new_read), run_time=0.3)

        self.play(hl.animate.move_to(code.code_lines[9]).set_color(ACCENT), run_time=0.3)
        self.play(Indicate(prisms[0 * N + (N - 1)], color=GOOD, scale_factor=1.3))
        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(readout))

        # Act 3 -- key property
        insight = Text("Key property: the optimal parenthesisation of an interval is built from "
                       "optimal sub-intervals -- try every split point k",
                       color=WHITE).scale(0.33)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.3)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("min cost = 6000  --  O(n^3)", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A18_matrixChain",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='[1,2,3,4]', fallback_output='18',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(2^n)", time_to=r"O(n^3)", space_from=r"O(n^2)", space_to=r"O(n^2)", why_time_from="brute partitions", why_time_to="DP over subchains", why_space_from="DP table", why_space_to="DP table", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(prisms), FadeOut(cell_labels), FadeOut(title), FadeOut(result))
