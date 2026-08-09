"""
Q31: Cycle Detection (undirected graph) -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java hasCycleUndirected()/dfsCycle() (real, verbatim).
Sample test: triangle 0-1,1-2,2-0 -> true  (AlgorithmsTest.Q31_cycleUndirected)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, ACCENT, GOOD, SCENE_SHIFT, fixed_title, code_panel, make_highlight
from graph_tree_style import make_graph

positions = {0: (1.5, 3, 0), 1: (0, 0, 0), 2: (3, 0, 0)}
edges = [(0, 1), (1, 2), (2, 0)]
BAD = "#e05252"

CODE = """public static boolean hasCycleUndirected(int n, int[][] edges) {
    var adj = ...;  // adjacency list, both directions
    var seen = new boolean[n];
    for (int i = 0; i < n; i++)
        if (!seen[i] && dfsCycle(adj, i, -1, seen)) return true;
    return false;
}
private static boolean dfsCycle(List<List<Integer>> adj, int u, int p, boolean[] seen) {
    seen[u] = true;
    for (int v : adj.get(u)) {
        if (!seen[v]) { if (dfsCycle(adj, v, u, seen)) return true; }
        else if (v != p) return true;
    }
    return false;
}"""


class CycleUndirectedWalkthrough(ThreeDScene):
    def construct(self):
        """
        Render a visual walkthrough of cycle detection in an undirected triangle graph.
        
        The scene demonstrates depth-first search with parent tracking, highlights the
        edge that closes a cycle, displays the resulting complexity, and replays the
        corresponding verification test.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Cycle Detection  (undirected graph)")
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

        label, code = code_panel(self, CODE, "hasCycleUndirected()", GOOD, scale=0.38)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 8, GOOD)
        self.play(Create(hl))

        adjacency = {0: [1, 2], 1: [0, 2], 2: [1, 0]}
        seen = set()
        found = [False]

        def dfs_cycle(u, p):
            """
            Detects whether the undirected graph contains a cycle reachable from a vertex.
            
            Parameters:
                u (int): The vertex to explore.
                p (int): The parent vertex of `u` in the DFS traversal.
            
            Returns:
                bool: `True` if a cycle is found, `False` otherwise.
            """
            seen.add(u)
            self.play(nodes[u][0].animate.set_color(GOOD),
                       hl.animate.move_to(code.code_lines[8]), run_time=0.3)
            for v in adjacency[u]:
                self.play(hl.animate.move_to(code.code_lines[9]), run_time=0.15)
                if v not in seen:
                    if dfs_cycle(v, u):
                        return True
                elif v != p:
                    edge = next(l for l, (a, b) in zip(lines, edges)
                                if {a, b} == {u, v})
                    self.play(edge.animate.set_color(BAD).set_stroke(width=6),
                               hl.animate.move_to(code.code_lines[10]).set_color(BAD), run_time=0.4)
                    found[0] = True
                    return True
            return False

        dfs_cycle(0, -1)

        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        insight = Text("Key property: an edge to an already-seen node that isn't your parent closes a cycle",
                        color=WHITE).scale(0.32)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        result = Text(f"has cycle = {str(found[0]).lower()}  --  O(V + E)", color=ACCENT).scale(0.45)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q31_cycleUndirected",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='graph', fallback_output='true/false',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(V+E)", time_to=r"O(V+E)", space_from=r"O(V)", space_to=r"O(V)", why_time_from="DFS/union", why_time_to="visit each", why_space_from="color/uf", why_space_to="color set", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(lines), *[FadeOut(n) for n in nodes.values()],
                   FadeOut(title), FadeOut(result))
