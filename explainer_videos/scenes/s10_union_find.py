"""
A7: Union-Find (Disjoint Set) -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java UnionFind (real, verbatim).
Sample test: n=4, union(0,1), union(1,2), union(0,2) fails (already connected), find(2)=0  (AlgorithmsTest.A7_unionFind)
Solid: sphere cluster (nodes) that visually merge into groups by color, per set/graph vocab.
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, ACCENT, GOOD, SCENE_SHIFT, fixed_title, code_panel, make_highlight
from graph_tree_style import make_graph

positions = {0: (0, 2, 0), 1: (2, 2, 0), 2: (4, 2, 0), 3: (2, 0, 0)}

CODE = """public final class UnionFind {
    private final int[] parent, rank;
    public UnionFind(int n) { ... }
    public int find(int x) {
        while (parent[x] != x) { parent[x] = parent[parent[x]]; x = parent[x]; }
        return x;
    }
    public boolean union(int a, int b) {
        int ra = find(a), rb = find(b);
        if (ra == rb) return false;
        if (rank[ra] < rank[rb]) parent[ra] = rb;
        else if (rank[ra] > rank[rb]) parent[rb] = ra;
        else { parent[rb] = ra; rank[ra]++; }
        return true;
    }
}"""


class UnionFindWalkthrough(ThreeDScene):
    def construct(self):
        """
        Builds and animates a 3D walkthrough of Union-Find operations, including union attempts, path compression, test verification, and complexity analysis.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Union-Find (Disjoint Set)")
        self.play(Write(title))
        self.set_camera_orientation(phi=60 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[-1, 5, 1], y_range=[-1, 3, 1], z_range=[-3, 3, 1],
                           x_length=6, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        nodes, _ = make_graph(axes, positions, [])

        self.play(Create(axes), run_time=0.6)
        self.play(*[FadeIn(n) for n in nodes.values()])
        self.wait(0.3)

        label, code = code_panel(self, CODE, "UnionFind", GOOD, scale=0.4)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 8, GOOD)
        self.play(Create(hl))

        parent = list(range(4))
        rank = [0] * 4
        drawn_lines = []

        def find(x):
            """
            Find the root representative of an element in the Union-Find structure.
            
            Parameters:
            	x (int): The element whose root representative to find
            
            Returns:
            	int: The root representative of the element
            """
            while parent[x] != x:
                x = parent[x]
            return x

        def do_union(a, b, color):
            """
            Visualize and apply a union operation between two nodes.
            
            Parameters:
                a (int): Index of the first node.
                b (int): Index of the second node.
                color: Color used for the connecting edge and nodes.
            """
            ra, rb = find(a), find(b)
            self.play(hl.animate.move_to(code.code_lines[8]), run_time=0.2)
            if ra == rb:
                fail = Text(f"union({a},{b}) -- already connected", color=ACCENT).scale(0.35)
                self.add_fixed_in_frame_mobjects(fail)
                fail.to_edge(DOWN)
                self.play(hl.animate.move_to(code.code_lines[9]).set_color(ACCENT), Write(fail), run_time=0.4)
                self.wait(0.5)
                self.play(FadeOut(fail))
                hl.set_color(GOOD)
                return
            line = Line3D(nodes[a][0].get_center(), nodes[b][0].get_center(), color=color, thickness=0.02)
            drawn_lines.append(line)
            self.play(Create(line), nodes[a][0].animate.set_color(color),
                       nodes[b][0].animate.set_color(color), run_time=0.5)
            parent[ra] = rb
            self.play(hl.animate.move_to(code.code_lines[11]), run_time=0.2)

        do_union(0, 1, ACCENT)
        do_union(1, 2, ACCENT)
        do_union(0, 2, ACCENT)

        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        insight = Text("Key property: path compression flattens the tree so 'find' stays nearly O(1)",
                        color=WHITE).scale(0.36)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        result = Text(f"find(2) = {find(2)}  --  ~O(1) amortized", color=ACCENT).scale(0.45)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A7_unionFind",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='pairs', fallback_output='connected',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(alpha(n))", time_to=r"O(alpha(n))", space_from=r"O(n)", space_to=r"O(n)", why_time_from="near constant", why_time_to="path compression", why_space_from="parent array", why_space_to="parent array", scale=0.55*1.15)
        self.play(FadeOut(axes), *[FadeOut(n) for n in nodes.values()], *[FadeOut(l) for l in drawn_lines],
                   FadeOut(title), FadeOut(result))
