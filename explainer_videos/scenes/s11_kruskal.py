"""
A13: Kruskal's Minimum Spanning Tree -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java kruskal() (real, verbatim; uses UnionFind).
Sample test: n=3, edges 0-1(1), 1-2(2), 0-2(3) -> MST weight 3  (AlgorithmsTest.A13_kruskal)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, ACCENT, GOOD, SCENE_SHIFT, fixed_title, code_panel, make_highlight
from graph_tree_style import make_graph

positions = {0: (0, 2, 0), 1: (2, 3, 0), 2: (2, 0, 0)}
raw_edges = [(0, 1, 1), (1, 2, 2), (0, 2, 3)]
edges = [(a, b) for a, b, w in raw_edges]

CODE = """public static int kruskal(int n, int[][] edges) {
    Arrays.sort(edges, (a, b) -> Integer.compare(a[2], b[2]));
    var uf = new UnionFind(n);
    int total = 0, count = 0;
    for (var e : edges)
        if (uf.union(e[0], e[1])) { total += e[2]; count++; }
    return count == n - 1 ? total : -1;
}"""


class KruskalWalkthrough(ThreeDScene):
    def construct(self):
        """Build and animate a three-dimensional walkthrough of Kruskal's minimum spanning tree algorithm.
        
        The scene visualizes edge selection, cycle rejection, union-find processing, the computed MST weight, and algorithmic complexity.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Kruskal's Minimum Spanning Tree")
        self.play(Write(title))
        self.set_camera_orientation(phi=60 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[-1, 3, 1], y_range=[-1, 4, 1], z_range=[-3, 3, 1],
                           x_length=5, y_length=5, z_length=3)
        axes.shift(SCENE_SHIFT)
        nodes, lines = make_graph(axes, positions, edges)
        weight_labels = VGroup()
        for (a, b, w), line in zip(raw_edges, lines):
            lbl = Text(str(w), color=WHITE).scale(0.3).rotate(90 * DEGREES, axis=RIGHT)
            lbl.move_to(line.get_center() + OUT * 0.3)
            weight_labels.add(lbl)

        self.play(Create(axes), run_time=0.6)
        self.play(Create(lines), Write(weight_labels), run_time=0.8)
        self.play(*[FadeIn(n) for n in nodes.values()])
        self.wait(0.3)

        label, code = code_panel(self, CODE, "kruskal()", GOOD, scale=0.44)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 4, GOOD)
        self.play(Create(hl))

        parent = list(range(3))

        def find(x):
            """Find the representative element for a node in the parent array.
            
            Parameters:
            	x (int): The node whose component representative to find.
            
            Returns:
            	int: The representative element of the node's component.
            """
            while parent[x] != x:
                x = parent[x]
            return x

        sorted_edges = sorted(zip(raw_edges, lines), key=lambda p: p[0][2])
        total, count = 0, 0
        for (a, b, w), line in sorted_edges:
            self.play(hl.animate.move_to(code.code_lines[4]), Indicate(line, color=ACCENT), run_time=0.4)
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb
                total += w
                count += 1
                self.play(line.animate.set_color(ACCENT).set_stroke(width=6),
                           hl.animate.move_to(code.code_lines[5]).set_color(ACCENT), run_time=0.4)
                hl.set_color(GOOD)
            else:
                self.play(line.animate.set_opacity(0.15), run_time=0.3)

        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        insight = Text("Key property: always take the cheapest edge that doesn't close a cycle",
                        color=WHITE).scale(0.36)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        result = Text(f"MST weight = {total}  --  O(E log E)", color=ACCENT).scale(0.45)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A13_kruskal",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='graph', fallback_output='MST',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(E log E)", time_to=r"O(E log V)", space_from=r"O(V)", space_to=r"O(V)", why_time_from="sort edges", why_time_to="union-find", why_space_from="parent set", why_space_to="parent set", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(lines), FadeOut(weight_labels),
                   *[FadeOut(n) for n in nodes.values()], FadeOut(title), FadeOut(result))
