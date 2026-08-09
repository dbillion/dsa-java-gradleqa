"""
Q34: Bridges in a Graph (Tarjan) -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java findBridges()/tarjan() (real, verbatim).
Sample test: path 0-1-2, edges 0-1,1-2 -> both edges are bridges  (AlgorithmsTest.Q34_bridges)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, ACCENT, GOOD, SCENE_SHIFT, fixed_title, code_panel, make_highlight
from graph_tree_style import make_graph

positions = {0: (0, 1.5, 0), 1: (2, 1.5, 0), 2: (4, 1.5, 0)}
edges = [(0, 1), (1, 2)]
BRIDGE = "#e08b3a"

CODE = """public static List<List<Integer>> findBridges(int n, int[][] edges) {
    var adj = ...; int[] disc = new int[n], low = new int[n]; int[] time = {0};
    boolean[] visited = new boolean[n]; var bridges = new ArrayList<List<Integer>>();
    for (int i = 0; i < n; i++)
        if (!visited[i]) tarjan(adj, i, -1, disc, low, time, visited, bridges);
    return bridges;
}
private static void tarjan(..., int u, int p, int[] disc, int[] low, int[] time,
                            boolean[] visited, List<List<Integer>> bridges) {
    visited[u] = true; disc[u] = low[u] = ++time[0];
    for (int v : adj.get(u)) {
        if (v == p) continue;
        if (!visited[v]) {
            tarjan(..., v, u, disc, low, time, visited, bridges);
            low[u] = Math.min(low[u], low[v]);
            if (low[v] > disc[u]) bridges.add(List.of(u, v));
        } else low[u] = Math.min(low[u], disc[v]);
    }
}"""


class BridgesWalkthrough(ThreeDScene):
    def construct(self):
        """
        Animate a Tarjan bridge-finding walkthrough for a three-node path graph.
        
        The scene visualizes discovery and low-link values, highlights detected bridges,
        displays the algorithm's complexity, and replays the corresponding Java test.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Bridges in a Graph  (Tarjan)")
        self.play(Write(title))
        self.set_camera_orientation(phi=60 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[-1, 5, 1], y_range=[-1, 3, 1], z_range=[-3, 3, 1],
                           x_length=6, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        nodes, lines = make_graph(axes, positions, edges)

        self.play(Create(axes), run_time=0.6)
        self.play(Create(lines), run_time=0.8)
        self.play(*[FadeIn(n) for n in nodes.values()])
        self.wait(0.3)

        label, code = code_panel(self, CODE, "findBridges()", GOOD, scale=0.36)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 8, GOOD)
        self.play(Create(hl))

        adjacency = {0: [1], 1: [0, 2], 2: [1]}
        disc, low = {}, {}
        time = [0]
        visited = set()
        bridges = []
        disc_labels = {}

        def tarjan(u, p):
            """
            Explore a node's depth-first-search subtree and identify bridge edges.
            
            Parameters:
                u (int): The node currently being explored.
                p (int): The parent node in the depth-first-search traversal.
            """
            visited.add(u)
            time[0] += 1
            disc[u] = low[u] = time[0]
            t = Text(f"{disc[u]}/{low[u]}", color=ACCENT).scale(0.28).rotate(90 * DEGREES, axis=RIGHT)
            x, y, z = positions[u]
            t.move_to(axes.c2p(x, y, z) + OUT * 0.5)
            disc_labels[u] = t
            self.play(nodes[u][0].animate.set_color(ACCENT), FadeIn(t),
                       hl.animate.move_to(code.code_lines[9]), run_time=0.35)
            for v in adjacency[u]:
                if v == p:
                    continue
                if v not in visited:
                    tarjan(v, u)
                    low[u] = min(low[u], low[v])
                    new_t = Text(f"{disc[u]}/{low[u]}", color=ACCENT).scale(0.28).rotate(90 * DEGREES, axis=RIGHT)
                    new_t.move_to(disc_labels[u].get_center())
                    self.play(Transform(disc_labels[u], new_t), run_time=0.2)
                    if low[v] > disc[u]:
                        edge = next(l for l, (a, b) in zip(lines, edges) if {a, b} == {u, v})
                        bridges.append((u, v))
                        self.play(edge.animate.set_color(BRIDGE).set_stroke(width=6),
                                   hl.animate.move_to(code.code_lines[15]).set_color(BRIDGE), run_time=0.4)
                        hl.set_color(GOOD)
                else:
                    low[u] = min(low[u], disc[v])

        tarjan(0, -1)

        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        insight = Text("Key property: if a child can't reach back above you, the edge to it is the only path -- a bridge",
                        color=WHITE).scale(0.3)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        result = Text(f"bridges = {len(bridges)}  --  O(V + E)", color=ACCENT).scale(0.45)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q34_bridges",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='graph', fallback_output='bridges',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(V+E)", time_to=r"O(V+E)", space_from=r"O(V)", space_to=r"O(V)", why_time_from="DFS lowlink", why_time_to="visit each", why_space_from="disc/low arrays", why_space_to="disc/low", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(lines), *[FadeOut(n) for n in nodes.values()],
                   *[FadeOut(t) for t in disc_labels.values()], FadeOut(title), FadeOut(result))
