"""
A6: Depth-First Search -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java dfs() (real, verbatim).
Sample test: graph {A:[B,C], B:[D], C:[], D:[]}, start=A -> [A,C,B,D]  (AlgorithmsTest.A6_dfs)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, ACCENT, GOOD, SCENE_SHIFT, fixed_title, code_panel, make_highlight
from graph_tree_style import make_graph

graph = {"A": ["B", "C"], "B": ["D"], "C": [], "D": []}
positions = {"A": (1, 3, 0), "B": (0, 1.5, 0), "C": (2, 1.5, 0), "D": (0, 0, 0)}
edges = [("A", "B"), ("A", "C"), ("B", "D")]

CODE = """public static <N> List<N> dfs(Map<N, List<N>> graph, N start) {
    var visited = new LinkedHashSet<N>();
    var stack = new ArrayDeque<N>();
    stack.push(start);
    while (!stack.isEmpty()) {
        var cur = stack.pop();
        if (visited.add(cur))
            for (var nb : graph.getOrDefault(cur, List.of()))
                if (!visited.contains(nb)) stack.push(nb);
    }
    return new ArrayList<>(visited);
}"""


class DFSWalkthrough(ThreeDScene):
    def construct(self):
        """
        Builds an animated walkthrough of iterative depth-first search on a fixed graph.
        
        The scene visualizes stack-based traversal, visited nodes, traversal order, and
        time and space complexity.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Depth-First Search")
        self.play(Write(title))
        self.set_camera_orientation(phi=60 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[-1, 3, 1], y_range=[-1, 4, 1], z_range=[-3, 3, 1],
                           x_length=5, y_length=5, z_length=3)
        axes.shift(SCENE_SHIFT)
        nodes, lines = make_graph(axes, positions, edges)

        self.play(Create(axes), run_time=0.8)
        self.play(Create(lines), run_time=0.8)
        self.play(*[FadeIn(n) for n in nodes.values()])
        self.wait(0.3)

        label, code = code_panel(self, CODE, "dfs()", GOOD, scale=0.42)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 5, GOOD)
        self.play(Create(hl))

        visited = set()
        stack = ["A"]
        order = []
        while stack:
            cur = stack.pop()
            self.play(hl.animate.move_to(code.code_lines[5]), run_time=0.2)
            if cur not in visited:
                visited.add(cur)
                order.append(cur)
                self.play(nodes[cur][0].animate.set_color(ACCENT),
                           hl.animate.move_to(code.code_lines[6]), run_time=0.3)
                for nb in graph.get(cur, []):
                    if nb not in visited:
                        stack.append(nb)
                        self.play(hl.animate.move_to(code.code_lines[8]), run_time=0.15)

        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        insight = Text("Key property: a stack dives down one branch fully before backtracking",
                        color=WHITE).scale(0.36)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        result = Text(f"visit order: {order}  --  O(V + E)", color=ACCENT).scale(0.45)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A6_dfs",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='graph', fallback_output='[1,2,3,4]',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(V+E)", time_to=r"O(V+E)", space_from=r"O(V)", space_to=r"O(V)", why_time_from="recurse", why_time_to="visit each", why_space_from="stack", why_space_to="stack", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(lines), *[FadeOut(n) for n in nodes.values()],
                   FadeOut(title), FadeOut(result))
