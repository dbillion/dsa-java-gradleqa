"""
Q29: Dijkstra's Shortest Path -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java dijkstra() (real, verbatim; PriorityQueue-based).
Sample test: edges 0-1(4),0-2(1),2-1(2),1-3(1),2-3(5), src=0, dst=3 -> shortest = 4  (AlgorithmsTest.Q29_dijkstra)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
import heapq
from dsa_style import DARK_BG, ACCENT, GOOD, SCENE_SHIFT, fixed_title, code_panel, make_highlight
from graph_tree_style import make_graph

positions = {0: (0, 3, 0), 1: (3, 3, 0), 2: (0, 0, 0), 3: (3, 0, 0)}
raw_edges = [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1), (2, 3, 5)]
edges = [(a, b) for a, b, w in raw_edges]
SRC, DST = 0, 3
STALE = "#6b6f76"

CODE = """public static int dijkstra(int n, int[][] edges, int src, int dst) {
    var adj = ...;  // adjacency list built from edges (both directions)
    var dist = new int[n]; Arrays.fill(dist, MAX_VALUE); dist[src] = 0;
    var pq = new PriorityQueue<int[]>((a, b) -> a[1] - b[1]); pq.add(new int[]{src, 0});
    while (!pq.isEmpty()) {
        var cur = pq.poll();
        if (cur[0] == dst) return cur[1];
        if (cur[1] > dist[cur[0]]) continue;
        for (var nb : adj.get(cur[0])) if (cur[1] + nb[1] < dist[nb[0]]) {
            dist[nb[0]] = cur[1] + nb[1]; pq.add(new int[]{nb[0], dist[nb[0]]});
        }
    }
    return -1;
}"""


class DijkstraWalkthrough(ThreeDScene):
    def construct(self):
        """
        Animate a 3D walkthrough of Dijkstra's shortest-path algorithm on a weighted graph.
        
        The scene displays the graph and pseudocode, visualizes distance initialization and priority-queue processing, highlights stale entries and edge relaxation, and presents the computed shortest-path result and complexity comparison.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Dijkstra's Shortest Path")
        self.play(Write(title))
        self.set_camera_orientation(phi=60 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[-1, 4, 1], y_range=[-1, 4, 1], z_range=[-3, 3, 1],
                           x_length=5, y_length=5, z_length=3)
        axes.shift(SCENE_SHIFT)
        nodes, _ = make_graph(axes, positions, edges)
        lines = VGroup()
        weight_labels = VGroup()
        for (a, b, w) in raw_edges:
            line = Line3D(nodes[a][0].get_center(), nodes[b][0].get_center(), color=WHITE, thickness=0.01)
            lbl = Text(str(w), color=WHITE).scale(0.3).rotate(90 * DEGREES, axis=RIGHT)
            lbl.move_to(line.get_center() + OUT * 0.3)
            lines.add(line)
            weight_labels.add(lbl)

        self.play(Create(axes), run_time=0.6)
        self.play(Create(lines), Write(weight_labels), run_time=0.8)
        self.play(*[FadeIn(n) for n in nodes.values()])
        self.wait(0.3)

        label, code = code_panel(self, CODE, "dijkstra()", GOOD, scale=0.4)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 5, GOOD)
        self.play(Create(hl))

        adjacency = {i: [] for i in range(4)}
        for a, b, w in raw_edges:
            adjacency[a].append((b, w))
            adjacency[b].append((a, w))
        dist = {i: float("inf") for i in range(4)}
        dist[SRC] = 0
        dist_labels = {}
        for nid, (x, y, z) in positions.items():
            t = Text("0" if nid == SRC else "inf", color=ACCENT).scale(0.3)
            t.rotate(90 * DEGREES, axis=RIGHT)
            t.move_to(axes.c2p(x, y, z) + OUT * 0.5)
            dist_labels[nid] = t
            self.play(FadeIn(t), run_time=0.15)

        answer = None
        pq = [(0, SRC)]
        while pq:
            d, u = heapq.heappop(pq)
            self.play(hl.animate.move_to(code.code_lines[5]),
                       nodes[u][0].animate.set_color(ACCENT), run_time=0.3)
            if u == DST:
                answer = d
                self.play(hl.animate.move_to(code.code_lines[6]).set_color(ACCENT), run_time=0.3)
                hl.set_color(GOOD)
                break
            if d > dist[u]:
                self.play(nodes[u][0].animate.set_color(STALE),
                           hl.animate.move_to(code.code_lines[7]), run_time=0.2)
                continue
            self.play(nodes[u][0].animate.set_color(GOOD), run_time=0.2)
            for v, w in adjacency[u]:
                self.play(hl.animate.move_to(code.code_lines[8]), run_time=0.15)
                if d + w < dist[v]:
                    dist[v] = d + w
                    heapq.heappush(pq, (dist[v], v))
                    new_label = Text(str(dist[v]), color=ACCENT).scale(0.3).rotate(90 * DEGREES, axis=RIGHT)
                    new_label.move_to(dist_labels[v].get_center())
                    self.play(Transform(dist_labels[v], new_label), run_time=0.25)

        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        insight = Text("Key property: always expand the closest unvisited node first -- distances only shrink",
                        color=WHITE).scale(0.32)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        result = Text(f"shortest 0->3 = {answer}  --  O((V+E) log V)", color=ACCENT).scale(0.42)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q29_dijkstra",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='graph', fallback_output='4',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(V^2)", time_to=r"O(E log V)", space_from=r"O(V)", space_to=r"O(V)", why_time_from="scan all", why_time_to="heap", why_space_from="dist array", why_space_to="dist array", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(lines), FadeOut(weight_labels), *[FadeOut(n) for n in nodes.values()],
                   *[FadeOut(t) for t in dist_labels.values()], FadeOut(title), FadeOut(result))
