"""
Floyd-Warshall -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java floydWarshall() (real, verbatim).
Sample test: edges {{0,1,4},{0,2,1},{2,1,2},{1,3,1},{2,3,5}}, n=4 -> d[0][3] == 4
             (AlgorithmsTest.floydWarshall)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, ACCENT, GOOD, SCENE_SHIFT, make_cube_row,
                       fixed_title, code_panel, make_highlight)

N = 4
EDGES = [[0, 1, 4], [0, 2, 1], [2, 1, 2], [1, 3, 1], [2, 3, 5]]
INF = 10 ** 9

CODE = """public static int[][] floydWarshall(int n, int[][] edges) {
    int[][] d = new int[n][n];
    for (int i = 0; i < n; i++) Arrays.fill(d[i], Integer.MAX_VALUE / 2);
    for (int i = 0; i < n; i++) d[i][i] = 0;
    for (var e : edges) d[e[0]][e[1]] = e[2];
    for (int k = 0; k < n; k++)
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++)
                if (d[i][k] + d[k][j] < d[i][j]) d[i][j] = d[i][k] + d[k][j];
    return d;
}"""


class FloydwarshallWalkthrough(ThreeDScene):
    def construct(self):
        """
        Visualize the Floyd–Warshall all-pairs shortest-path algorithm and its verified result.
        
        The scene displays the distance matrix, animates updates for each intermediate vertex,
        presents the algorithm invariant and complexity, and replays the corresponding test
        verification.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Floyd-Warshall")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, N, 1], y_range=[0, 12, 2],
                          z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)

        # build the real distance matrix, exactly as the Java does
        d = [[INF] * N for _ in range(N)]
        for i in range(N):
            d[i][i] = 0
        for u, v, w in EDGES:
            d[u][v] = w

        # Act 1 -- cold open: one cube row per source row of the matrix
        rows = []
        row_labels = []
        for i in range(N):
            row_axes = ThreeDAxes(x_range=[0, N, 1], y_range=[0, 8, 2], z_range=[-2, 2, 1],
                                  x_length=3.6, y_length=2, z_length=1.5)
            row_axes.shift(SCENE_SHIFT + UP * (1.8 - i * 1.2))
            shown = [0 if d[i][j] >= INF else d[i][j] for j in range(N)]
            cubes, labels = make_cube_row(row_axes, shown, height_scale=0.22)
            rows.append(cubes)
            row_labels.append(labels)

        self.play(Create(axes), run_time=1)
        for i in range(N):
            self.play(FadeIn(rows[i], shift=UP * 0.2), FadeIn(row_labels[i]), run_time=0.3)
        self.wait(0.3)

        # Act 2 -- the walkthrough
        label, code = code_panel(self, CODE, "floydWarshall()", GOOD, scale=0.40)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 4, GOOD)
        self.play(Create(hl))

        k_tag = Text("k = 0", color=ACCENT).scale(0.45)
        self.add_fixed_in_frame_mobjects(k_tag)
        k_tag.to_corner(UR)
        self.play(Write(k_tag))

        def redraw(i, j, value):
            """
            Create an animation that replaces a distance-matrix cell label with a new value.
            
            Parameters:
                i (int): Source vertex row index.
                j (int): Destination vertex column index.
                value: Value to display in the cell.
            
            Returns:
                Transform: Animation that changes the selected cell label to the new value.
            """
            new_lbl = Text(str(value), color=WHITE).scale(0.32)
            new_lbl.rotate(90 * DEGREES, axis=RIGHT)
            new_lbl.move_to(row_labels[i][j].get_center())
            return Transform(row_labels[i][j], new_lbl)

        for k in range(N):
            new_tag = Text("k = %d" % k, color=ACCENT).scale(0.45)
            self.add_fixed_in_frame_mobjects(new_tag)
            new_tag.to_corner(UR)
            self.play(Transform(k_tag, new_tag), hl.animate.move_to(code.code_lines[5]),
                      run_time=0.3)
            for i in range(N):
                for j in range(N):
                    if d[i][k] + d[k][j] < d[i][j]:
                        d[i][j] = d[i][k] + d[k][j]
                        self.play(hl.animate.move_to(code.code_lines[8]),
                                  redraw(i, j, d[i][j]),
                                  rows[i][j].animate.set_fill(GOOD, opacity=0.95),
                                  run_time=0.3)

        self.play(hl.animate.move_to(code.code_lines[9]).set_color(ACCENT), run_time=0.3)
        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(k_tag))

        # Act 3 -- key property
        insight = Text("Key property: after allowing intermediates 0..k, every pair already holds "
                       "its best path through that set", color=WHITE).scale(0.32)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("d[0][3] = 4  --  O(n^3) all-pairs", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A_floydWarshall",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='graph', fallback_output='all-pairs',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(V^3)", time_to=r"O(V^3)", space_from=r"O(V^2)", space_to=r"O(V^2)", why_time_from="triple loop", why_time_to="k,i,j", why_space_from="dist matrix", why_space_to="dist matrix", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(title), FadeOut(result),
                  *[FadeOut(r) for r in rows], *[FadeOut(l) for l in row_labels])
