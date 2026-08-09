"""
A30: N-Queens (backtracking with column/diagonal masks) -- single-path walkthrough.
Source: dsa-java-gradleqa/Algorithms.java nQueens() (real, verbatim).
Sample test: nQueens(4) == 2   (AlgorithmsTest.A30_nQueens)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                       fixed_title, code_panel, make_highlight)
from shapes3d import make_prism_grid, make_split_wedge

N = 4
EXPECTED_SOLUTIONS = 2

CODE = """public static int nQueens(int n) {
    int[] cols = new int[n]; int[] count = {0};
    placeQueens(n, 0, cols, new boolean[n], new boolean[2 * n], new boolean[2 * n], count);
    return count[0];
}"""

SOLUTIONS = [[1, 3, 0, 2], [2, 0, 3, 1]]


class A30NqueensWalkthrough(ThreeDScene):
    def construct(self):
        """
        Constructs a 3D walkthrough of the 4×4 N-Queens backtracking algorithm, including a pruned diagonal placement, both valid solutions, complexity information, and the corresponding test result.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, f"N-Queens  (n = {N})")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[-1, 4, 1], y_range=[-4, 1, 1],
                          z_range=[-3, 3, 1], x_length=5.0, y_length=5.0, z_length=3)
        axes.shift(SCENE_SHIFT)

        # ACT 1 -- cold open: the empty n x n board as a prism grid
        prisms, _ = make_prism_grid(axes, N, N, cell_values=None, cell_size=0.45, gap=0.08)
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(p, shift=OUT * 0.2) for p in prisms], lag_ratio=0.03),
                  run_time=1.6)
        self.wait(0.3)

        def cell(r, c):
            """
            Retrieve the board prism at the specified row and column.
            
            Parameters:
                r (int): Zero-based row index.
                c (int): Zero-based column index.
            
            Returns:
                Prism: The board prism at the specified position.
            """
            return prisms[r * N + c]

        # ACT 2 -- walkthrough: place queens row by row, wedge marks a pruning cut
        label, code = code_panel(self, CODE, "nQueens() backtracking", GOOD, scale=0.4)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 2, GOOD)
        self.play(Create(hl))

        queens = VGroup()
        placed = []
        sol = SOLUTIONS[0]

        # show one rejected attempt in row 1 to motivate the pruning wedge
        self.play(hl.animate.move_to(code.code_lines[2]), run_time=0.3)
        self.play(cell(0, sol[0]).animate.set_color(GOOD), run_time=0.3)
        q0 = Dot3D(radius=0.11, color=GOOD).move_to(cell(0, sol[0]).get_center() + OUT * 0.3)
        queens.add(q0)
        self.add(q0)
        placed.append(sol[0])

        bad = Text("row 1, col 1 attacked on the diagonal -- prune", color=ACCENT).scale(0.36)
        self.add_fixed_in_frame_mobjects(bad)
        bad.to_edge(DOWN)
        self.play(Write(bad), hl.animate.move_to(code.code_lines[2]).set_color(ACCENT),
                  cell(1, 2).animate.set_color(ACCENT), run_time=0.5)
        wedge = make_split_wedge(axes, x_pos=1.0, y_height=1.0, depth=0.5, color=ACCENT)
        self.play(FadeIn(wedge), run_time=0.4)
        self.wait(0.5)
        self.play(FadeOut(wedge), FadeOut(bad),
                  cell(1, 2).animate.set_color(CUBE_COLOR),
                  hl.animate.set_color(GOOD))

        # now walk the valid solution
        for r in range(1, N):
            c = sol[r]
            self.play(hl.animate.move_to(code.code_lines[2]), run_time=0.2)
            self.play(cell(r, c).animate.set_color(GOOD), run_time=0.3)
            q = Dot3D(radius=0.11, color=GOOD).move_to(cell(r, c).get_center() + OUT * 0.3)
            queens.add(q)
            self.add(q)
            placed.append(c)
            self.play(hl.animate.move_to(code.code_lines[1]), run_time=0.2)

        self.play(hl.animate.move_to(code.code_lines[3]).set_color(ACCENT), run_time=0.3)
        first = Text(f"solution 1: cols = {sol}", color=GOOD).scale(0.4)
        self.add_fixed_in_frame_mobjects(first)
        first.to_edge(DOWN)
        self.play(Write(first))
        self.wait(0.6)
        self.play(FadeOut(first), FadeOut(label), FadeOut(code), FadeOut(hl))

        # ACT 3 -- key property
        insight = Text("Key property: column + both diagonal masks reject a branch in O(1)",
                       color=WHITE).scale(0.38)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # ACT 4 -- payoff: the mirrored second solution, then the count
        self.play(FadeOut(queens), *[cell(r, sol[r]).animate.set_color(CUBE_COLOR)
                                     for r in range(N)])
        sol2 = SOLUTIONS[1]
        queens2 = VGroup()
        for r in range(N):
            q = Dot3D(radius=0.11, color=ACCENT).move_to(cell(r, sol2[r]).get_center() + OUT * 0.3)
            queens2.add(q)
        self.play(LaggedStart(*[FadeIn(q) for q in queens2], lag_ratio=0.15),
                  *[cell(r, sol2[r]).animate.set_color(ACCENT) for r in range(N)])
        result = Text(f"nQueens(4) = {EXPECTED_SOLUTIONS}  --  O(n!) worst case, pruned hard",
                      color=ACCENT).scale(0.42)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A30_nQueens",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='4', fallback_output='2 solutions',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n!)", time_to=r"O(n!)", space_from=r"O(n)", space_to=r"O(n)", why_time_from="placements explored", why_time_to="backtrack prune", why_space_from="board", why_space_to="board in place", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(prisms), FadeOut(queens2),
                  FadeOut(title), FadeOut(result))
