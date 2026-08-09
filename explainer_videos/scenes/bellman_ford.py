"""
Bellman-Ford -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java bellmanFord() (real, verbatim).
Sample test: edges {{0,1,4},{0,2,1},{2,1,2},{1,3,1},{2,3,5}}, n=4, src=0
             -> dist {0,3,1,4}   (AlgorithmsTest.bellmanFord)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, ACCENT, GOOD, SCENE_SHIFT, make_cube_row,
                       fixed_title, code_panel, make_highlight)
from graph_tree_style import make_graph

N = 4
SRC = 0
EDGES = [[0, 1, 4], [0, 2, 1], [2, 1, 2], [1, 3, 1], [2, 3, 5]]
EXPECTED = [0, 3, 1, 4]
INF = 10 ** 9

CODE = """public static int[] bellmanFord(int n, int[][] edges, int src) {
    int[] dist = new int[n];
    Arrays.fill(dist, Integer.MAX_VALUE / 2); dist[src] = 0;
    for (int i = 0; i < n - 1; i++)
        for (var e : edges) if (dist[e[0]] + e[2] < dist[e[1]]) dist[e[1]] = dist[e[0]] + e[2];
    for (var e : edges) if (dist[e[0]] + e[2] < dist[e[1]]) return null;
    return dist;
}"""


class BellmanfordWalkthrough(ThreeDScene):
    def construct(self):
        """
        Visualize the Bellman-Ford algorithm on a weighted graph, including relaxation rounds, negative-cycle detection, shortest-path results, and complexity verification.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Bellman-Ford")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[-3, 3, 1], y_range=[-3, 3, 1],
                          z_range=[-3, 3, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)

        positions = {0: (-2.0, 1.2, 0), 1: (0.4, 1.6, 0), 2: (-0.4, -1.2, 0), 3: (2.2, 0.2, 0)}
        nodes, lines = make_graph(axes, positions, [(e[0], e[1]) for e in EDGES])

        # Act 1 -- cold open: the weighted graph
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(nodes[k], shift=UP * 0.3) for k in nodes], lag_ratio=0.12))
        self.play(Create(lines), run_time=0.8)
        self.wait(0.3)

        # dist row of cubes, under the graph
        dist_axes = ThreeDAxes(x_range=[0, N, 1], y_range=[0, 6, 2], z_range=[-2, 2, 1],
                               x_length=3.2, y_length=2, z_length=1.5)
        dist_axes.shift(SCENE_SHIFT + DOWN * 2.4)
        dist = [INF] * N
        dist[SRC] = 0
        shown = [0 if d == INF else d for d in dist]
        cubes, labels = make_cube_row(dist_axes, shown, height_scale=0.25,
                                      label_fn=lambda v: str(v))
        self.play(FadeIn(cubes), FadeIn(labels), run_time=0.6)

        # Act 2 -- the walkthrough
        label, code = code_panel(self, CODE, "bellmanFord()", GOOD, scale=0.42)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 2, GOOD)
        self.play(Create(hl))
        self.wait(0.3)

        def redraw(idx, value):
            """
            Create an animation that updates a distance label to display a new value.
            
            Parameters:
                idx (int): Index of the label to update.
                value: Value to display in the label.
            
            Returns:
                Transform: Animation that replaces the selected label with the updated label.
            """
            new_lbl = Text(str(value), color=WHITE).scale(0.32)
            new_lbl.rotate(90 * DEGREES, axis=RIGHT)
            new_lbl.move_to(labels[idx].get_center())
            return Transform(labels[idx], new_lbl)

        for i in range(N - 1):
            self.play(hl.animate.move_to(code.code_lines[3]), run_time=0.25)
            changed = False
            for e in EDGES:
                u, v, w = e
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    changed = True
                    self.play(hl.animate.move_to(code.code_lines[4]),
                              Indicate(nodes[v], color=ACCENT, scale_factor=1.15),
                              redraw(v, dist[v]),
                              cubes[v].animate.set_fill(GOOD, opacity=0.95),
                              run_time=0.45)
            if not changed:
                break

        # negative-cycle check pass
        self.play(hl.animate.move_to(code.code_lines[5]), run_time=0.4)
        self.wait(0.4)
        self.play(hl.animate.move_to(code.code_lines[6]).set_color(ACCENT), run_time=0.3)
        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        # Act 3 -- key property
        insight = Text("Key property: n-1 relaxation rounds settle every shortest path; a further "
                       "improvement means a negative cycle", color=WHITE).scale(0.32)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("dist = [0, 3, 1, 4]  --  O(V*E)", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A_bellmanFord",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='graph', fallback_output='shortest',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(V*E)", time_to=r"O(V*E)", space_from=r"O(V)", space_to=r"O(V)", why_time_from="relax V times", why_time_to="V passes", why_space_from="dist array", why_space_to="dist array", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(lines), FadeOut(cubes), FadeOut(labels),
                  FadeOut(title), FadeOut(result), *[FadeOut(nodes[k]) for k in nodes])
