"""
Q33: Connected Components (undirected graph) -- single-path walkthrough.
Source: dsa-java-gradleqa/Algorithms.java connectedComponents() (real, verbatim; uses UnionFind).
Sample test: n=5, edges 0-1,1-2,3-4 -> 2 components  (AlgorithmsTest.Q33_connectedComponents)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, ACCENT, GOOD, SCENE_SHIFT, fixed_title, code_panel, make_highlight
from graph_tree_style import make_graph

positions = {0: (0, 3, 0), 1: (2, 3, 0), 2: (4, 3, 0), 3: (1, 0, 0), 4: (3, 0, 0)}
edges = [(0, 1), (1, 2), (3, 4)]

CODE = """public static int connectedComponents(int n, int[][] edges) {
    var uf = new UnionFind(n);
    for (var e : edges) uf.union(e[0], e[1]);
    int count = 0;
    for (int i = 0; i < n; i++) if (uf.find(i) == i) count++;
    return count;
}"""


class ConnectedComponentsWalkthrough(ThreeDScene):
    def construct(self):
        """
        Animate a walkthrough of the union-find algorithm for counting connected components in an undirected graph.
        
        The scene displays the graph, visualizes root merging and component coloring, counts surviving roots, presents the result and complexity, and replays a corresponding JUnit test.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Connected Components")
        self.play(Write(title))
        self.set_camera_orientation(phi=60 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[-1, 5, 1], y_range=[-1, 4, 1], z_range=[-3, 3, 1],
                           x_length=6, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        nodes, _ = make_graph(axes, positions, [])

        self.play(Create(axes), run_time=0.6)
        self.play(*[FadeIn(n) for n in nodes.values()])
        self.wait(0.3)

        label, code = code_panel(self, CODE, "connectedComponents()", GOOD, scale=0.42)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 2, GOOD)
        self.play(Create(hl))

        parent = list(range(5))
        drawn_lines = []
        palette = [GOOD, ACCENT]

        def find(x):
            """Finds the root of an element in the union-find parent structure.
            
            Parameters:
            	x (int): The element whose root to locate.
            
            Returns:
            	int: The root element of the set containing `x`.
            """
            while parent[x] != x:
                x = parent[x]
            return x

        for a, b in edges:
            self.play(hl.animate.move_to(code.code_lines[2]), run_time=0.3)
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb
                line = Line3D(nodes[a][0].get_center(), nodes[b][0].get_center(), color=WHITE, thickness=0.02)
                drawn_lines.append(line)
                self.play(Create(line), run_time=0.4)

        root_color = {}
        for i in range(5):
            r = find(i)
            if r not in root_color:
                root_color[r] = palette[len(root_color) % len(palette)]
        for i in range(5):
            self.play(nodes[i][0].animate.set_color(root_color[find(i)]), run_time=0.15)

        count = 0
        for i in range(5):
            self.play(hl.animate.move_to(code.code_lines[4]), run_time=0.2)
            if find(i) == i:
                count += 1
                self.play(Indicate(nodes[i][0], color=WHITE), run_time=0.3)

        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        insight = Text("Key property: union-find merges nodes into groups; each surviving root is one component",
                        color=WHITE).scale(0.32)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        result = Text(f"components = {count}  --  ~O(V + E) with union-find", color=ACCENT).scale(0.4)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q33_connectedComponents",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='graph', fallback_output='2',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(V+E)", time_to=r"O(V+E)", space_from=r"O(V)", space_to=r"O(V)", why_time_from="DFS/BFS", why_time_to="visit each", why_space_from="visited", why_space_to="visited set", scale=0.55*1.15)
        self.play(FadeOut(axes), *[FadeOut(n) for n in nodes.values()], *[FadeOut(l) for l in drawn_lines],
                   FadeOut(title), FadeOut(result))
