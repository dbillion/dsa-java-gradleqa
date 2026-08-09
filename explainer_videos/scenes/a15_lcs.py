"""
A15: Longest Common Subsequence -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java lcs() (real, verbatim).
Sample test: lcs("abcde", "ace") == 3  (AlgorithmsTest.A15_lcs)
Additive shape: make_prism_grid -- the DP table is literally a grid you fill in.
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, ACCENT, GOOD, SCENE_SHIFT, fixed_title, code_panel, make_highlight
from shapes3d import make_prism_grid

A = "abcde"
B = "ace"

CODE = """public static int lcs(String a, String b) {
    int[][] dp = new int[a.length() + 1][b.length() + 1];
    for (int i = 1; i <= a.length(); i++)
        for (int j = 1; j <= b.length(); j++)
            dp[i][j] = a.charAt(i-1) == b.charAt(j-1) ? dp[i-1][j-1] + 1 : Math.max(dp[i-1][j], dp[i][j-1]);
    return dp[a.length()][b.length()];
}"""


def build_dp(a, b):
    """
    Build the dynamic-programming table for the longest common subsequence of two sequences.
    
    Parameters:
    	a: The first sequence.
    	b: The second sequence.
    
    Returns:
    	A table containing the longest common subsequence length for each pair of prefixes.
    """
    rows, cols = len(a) + 1, len(b) + 1
    dp = [[0] * cols for _ in range(rows)]
    for i in range(1, rows):
        for j in range(1, cols):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp


class A15LcsWalkthrough(ThreeDScene):
    def construct(self):
        """
        Animate a 3D walkthrough of the longest common subsequence dynamic-programming algorithm, including its DP table, result, complexity, and test verification.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Longest Common Subsequence")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        rows, cols = len(A) + 1, len(B) + 1
        axes = ThreeDAxes(x_range=[0, 4, 1], y_range=[-4, 1, 1],
                          z_range=[-2, 2, 1], x_length=4.5, y_length=4.5, z_length=2.5)
        axes.shift(SCENE_SHIFT)

        dp = build_dp(A, B)
        empty = [[0] * cols for _ in range(rows)]
        prisms, cell_labels = make_prism_grid(axes, rows, cols, cell_values=empty, cell_size=0.4)

        # Act 1 -- cold open: two strings and the empty DP table
        strings = Text('a = "abcde"     b = "ace"', color=WHITE).scale(0.45)
        self.add_fixed_in_frame_mobjects(strings)
        strings.to_edge(DOWN)
        self.play(Create(axes), Write(strings), run_time=1)
        self.play(LaggedStart(*[FadeIn(p, shift=OUT * 0.2) for p in prisms], lag_ratio=0.02))
        self.play(FadeIn(cell_labels))
        self.wait(0.3)
        self.play(FadeOut(strings))

        # Act 2 -- walkthrough: fill the table row by row
        label, code = code_panel(self, CODE, "lcs()", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 2, GOOD)
        self.play(Create(hl))

        for i in range(1, rows):
            self.play(hl.animate.move_to(code.code_lines[2]), run_time=0.1)
            for j in range(1, cols):
                idx = i * cols + j
                v = dp[i][j]
                match = A[i - 1] == B[j - 1]
                new_lbl = Text(str(v), color=WHITE).scale(0.22)
                new_lbl.rotate(90 * DEGREES, axis=RIGHT)
                new_lbl.move_to(cell_labels[idx].get_center())
                h = max(0.05, min(0.6, abs(v) * 0.16 + 0.06))
                self.play(hl.animate.move_to(code.code_lines[4]),
                          prisms[idx].animate.stretch_to_fit_height(h).set_fill(
                              GOOD if match else ACCENT, opacity=0.9),
                          Transform(cell_labels[idx], new_lbl),
                          run_time=0.14)

        self.play(hl.animate.move_to(code.code_lines[5]).set_color(ACCENT), run_time=0.25)
        final_idx = (rows - 1) * cols + (cols - 1)
        self.play(Indicate(prisms[final_idx], color=GOOD, scale_factor=1.4))
        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        # Act 3 -- key property
        insight = Text("Key property: every cell depends only on its top, left and "
                       "diagonal neighbours -- one pass fills the whole table",
                       color=WHITE).scale(0.34)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text('lcs("abcde", "ace") = 3  --  O(m*n)', color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A15_lcs",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='"ABCBDAB", "BDCABA"', fallback_output='[4]',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n*m)", time_to=r"O(n*m)", space_from=r"O(n*m)", space_to=r"O(n*m)", why_time_from="2D table filled", why_time_to="DP table is answer", why_space_from="2D table", why_space_to="2D table stored", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(prisms), FadeOut(cell_labels), FadeOut(title), FadeOut(result))
