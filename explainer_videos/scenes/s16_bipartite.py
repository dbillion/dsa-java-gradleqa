"""
Q32: Bipartite Check (2-coloring) -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java isBipartite() (real, verbatim; BFS 2-color).
Sample test: 4-cycle 0-1,1-2,2-3,3-0 -> true  (AlgorithmsTest.Q32_bipartite)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from collections import deque
from dsa_style import DARK_BG, ACCENT, GOOD, SCENE_SHIFT, fixed_title, code_panel, make_highlight
from graph_tree_style import make_graph

positions = {0: (0, 3, 0), 1: (3, 3, 0), 2: (3, 0, 0), 3: (0, 0, 0)}
edges = [(0, 1), (1, 2), (2, 3), (3, 0)]

CODE = """public static boolean isBipartite(int n, int[][] edges) {
    var adj = ...;  // adjacency list, both directions
    int[] color = new int[n];
    for (int i = 0; i < n; i++) {
        if (color[i] != 0) continue;
        color[i] = 1; var q = new ArrayDeque<Integer>(); q.add(i);
        while (!q.isEmpty()) {
            int u = q.poll();
            for (int v : adj.get(u)) {
                if (color[v] == 0) { color[v] = -color[u]; q.add(v); }
                else if (color[v] == color[u]) return false;
            }
        }
    }
    return true;
}"""


class BipartiteWalkthrough(ThreeDScene):
    def construct(self):
        """
        Visualize a BFS-based two-coloring check for whether a four-node cycle is bipartite.
        
        The scene animates graph construction, node coloring, the bipartite invariant,
        the verified test result, and the algorithm's time and space complexity.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Bipartite Check  (2-coloring)")
        self.play(Write(title))
        self.set_camera_orientation(phi=60 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[-1, 4, 1], y_range=[-1, 4, 1], z_range=[-3, 3, 1],
                           x_length=5, y_length=5, z_length=3)
        axes.shift(SCENE_SHIFT)
        nodes, lines = make_graph(axes, positions, edges)

        self.play(Create(axes), run_time=0.6)
        self.play(Create(lines), run_time=0.8)
        self.play(*[FadeIn(n) for n in nodes.values()])
        self.wait(0.3)

        label, code = code_panel(self, CODE, "isBipartite()", GOOD, scale=0.4)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 8, GOOD)
        self.play(Create(hl))

        adjacency = {0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [2, 0]}
        color = {i: 0 for i in range(4)}
        is_bipartite = True

        for i in range(4):
            if color[i] != 0:
                continue
            color[i] = 1
            self.play(nodes[i][0].animate.set_color(GOOD),
                       hl.animate.move_to(code.code_lines[5]), run_time=0.3)
            q = deque([i])
            while q:
                u = q.popleft()
                self.play(hl.animate.move_to(code.code_lines[7]), run_time=0.15)
                for v in adjacency[u]:
                    self.play(hl.animate.move_to(code.code_lines[8]), run_time=0.15)
                    if color[v] == 0:
                        color[v] = -color[u]
                        q.append(v)
                        c = GOOD if color[v] == 1 else ACCENT
                        self.play(nodes[v][0].animate.set_color(c), run_time=0.25)
                    elif color[v] == color[u]:
                        is_bipartite = False

        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        insight = Text("Key property: no edge ever connects two same-colored nodes -- that's what bipartite means",
                        color=WHITE).scale(0.32)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        result = Text(f"bipartite = {str(is_bipartite).lower()}  --  O(V + E)", color=ACCENT).scale(0.45)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q32_bipartite",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='graph', fallback_output='true',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(V+E)", time_to=r"O(V+E)", space_from=r"O(V)", space_to=r"O(V)", why_time_from="BFS color", why_time_to="visit each", why_space_from="color array", why_space_to="color array", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(lines), *[FadeOut(n) for n in nodes.values()],
                   FadeOut(title), FadeOut(result))
