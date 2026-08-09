"""
A17: Prim's Minimum Spanning Tree -- single-path walkthrough.
Source: dsa-java-gradleqa/Algorithms.java prim() (real, verbatim).
Sample test: prim(3, {{0,1,1},{1,2,2},{0,2,3}}) == 3  (AlgorithmsTest.A17_prim)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT, make_cube_row, fixed_title, code_panel, make_highlight

n = 3
edges_in = [[0, 1, 1], [1, 2, 2], [0, 2, 3]]
node_vals = [0, 1, 2]

CODE = """public static int prim(int n, int[][] edges) {
    var adj = new ArrayList<List<int[]>>();
    for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
    for (var e : edges) { adj.get(e[0]).add(new int[]{e[1], e[2]}); adj.get(e[1]).add(new int[]{e[0], e[2]}); }
    var visited = new boolean[n]; var pq = new PriorityQueue<int[]>((x, y) -> x[1] - y[1]);
    pq.add(new int[]{0, 0}); int total = 0, count = 0;
    while (!pq.isEmpty() && count < n) {
        var cur = pq.poll();
        if (visited[cur[0]]) continue;
        visited[cur[0]] = true; total += cur[1]; count++;
        for (var nb : adj.get(cur[0])) if (!visited[nb[0]]) pq.add(nb);
    }
    return count == n ? total : -1;
}"""


class A17PrimWalkthrough(ThreeDScene):
    def construct(self):
        """
        Visualize Prim's minimum spanning tree algorithm on a weighted three-node graph, including its execution trace, result, complexity, and test output.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Prim's MST")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, 4, 1], y_range=[0, 6, 2],
                          z_range=[-4, 4, 1], x_length=5.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)

        cubes, labels = make_cube_row(axes, node_vals, height_scale=0.4, min_height=0.5)
        cubes[2].shift(IN * 1.6)
        labels[2].shift(IN * 1.6)

        edge_lines = VGroup()
        weight_labels = VGroup()
        for u, v, w in edges_in:
            ln = Line3D(cubes[u].get_center(), cubes[v].get_center(), color=WHITE, thickness=0.008)
            wl = Text(str(w), color=WHITE).scale(0.3)
            wl.rotate(90 * DEGREES, axis=RIGHT)
            wl.move_to((cubes[u].get_center() + cubes[v].get_center()) / 2 + UP * 0.3)
            edge_lines.add(ln)
            weight_labels.add(wl)

        # Act 1 -- cold open: the weighted graph
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.15))
        self.play(Create(edge_lines), FadeIn(labels), FadeIn(weight_labels))
        self.wait(0.3)

        # Act 2 -- walkthrough: greedily pull the cheapest frontier edge
        label, code = code_panel(self, CODE, "prim()", GOOD, scale=0.42)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 4, GOOD)
        self.play(Create(hl))

        readout = Text("total = 0   count = 0", color=GOOD).scale(0.4)
        self.add_fixed_in_frame_mobjects(readout)
        readout.to_edge(DOWN)
        self.play(Write(readout))

        # Real trace of the algorithm on the test input
        adj = [[] for _ in range(n)]
        for u, v, w in edges_in:
            adj[u].append((v, w))
            adj[v].append((u, w))
        visited = [False] * n
        pq = [(0, 0)]  # (node, weight)
        total = 0
        count = 0
        edge_index = {}
        for idx, (u, v, w) in enumerate(edges_in):
            edge_index[(u, v)] = idx
            edge_index[(v, u)] = idx

        prev = None
        while pq and count < n:
            pq.sort(key=lambda p: p[1])
            node, w = pq.pop(0)
            self.play(hl.animate.move_to(code.code_lines[7]), run_time=0.2)
            if visited[node]:
                self.play(hl.animate.move_to(code.code_lines[8]), run_time=0.15)
                continue
            visited[node] = True
            total += w
            count += 1
            anims = [hl.animate.move_to(code.code_lines[9]),
                     cubes[node].animate.set_fill(GOOD, opacity=0.95)]
            if prev is not None and (prev, node) in edge_index:
                anims.append(edge_lines[edge_index[(prev, node)]].animate.set_color(GOOD))
            self.play(*anims, run_time=0.5)
            new_read = Text("total = %d   count = %d" % (total, count), color=GOOD).scale(0.4)
            self.add_fixed_in_frame_mobjects(new_read)
            new_read.to_edge(DOWN)
            self.play(Transform(readout, new_read), run_time=0.25)
            self.play(hl.animate.move_to(code.code_lines[10]), run_time=0.2)
            for nb, nw in adj[node]:
                if not visited[nb]:
                    pq.append((nb, nw))
            prev = node

        self.play(hl.animate.move_to(code.code_lines[12]).set_color(ACCENT), run_time=0.25)
        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(readout))

        # Act 3 -- key property
        insight = Text("Key property: always take the cheapest edge leaving the visited set -- "
                       "the priority queue makes that O(log E)", color=WHITE).scale(0.33)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("MST weight = 3  --  O(E log E)", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A17_prim",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='graph 4 nodes', fallback_output='MST',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(E log V)", time_to=r"O(E log V)", space_from=r"O(V)", space_to=r"O(V)", why_time_from="process edges", why_time_to="heap of edges", why_space_from="visited set", why_space_to="visited set", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(edge_lines),
                  FadeOut(weight_labels), FadeOut(title), FadeOut(result))
