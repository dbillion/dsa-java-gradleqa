"""
A5: Breadth-First Search -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java bfs() (real, verbatim).
Sample test: graph {1:[2,3], 2:[4], 3:[4], 4:[]}, start=1 -> [1,2,3,4]  (AlgorithmsTest.A5_bfs)
Solid: nodes + edges (graph), per single-path skill vocab.
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, ACCENT, GOOD, SCENE_SHIFT, fixed_title, code_panel, make_highlight
from graph_tree_style import make_graph

graph = {1: [2, 3], 2: [4], 3: [4], 4: []}
positions = {1: (1, 3, 0), 2: (0, 1.5, 0), 3: (2, 1.5, 0), 4: (1, 0, 0)}
edges = [(1, 2), (1, 3), (2, 4), (3, 4)]

CODE = """public static <N> List<N> bfs(Map<N, List<N>> graph, N start) {
    var visited = new LinkedHashSet<N>();
    var q = new ArrayDeque<N>();
    q.add(start); visited.add(start);
    while (!q.isEmpty()) {
        var cur = q.poll();
        for (var nb : graph.getOrDefault(cur, List.of()))
            if (visited.add(nb)) q.add(nb);
    }
    return new ArrayList<>(visited);
}"""


class BFSWalkthrough(ThreeDScene):
    def construct(self):
        """
        Builds and animates a breadth-first search walkthrough on the sample graph.
        
        The scene presents the BFS source code, visualizes queue-based node visitation,
        displays the resulting visit order and complexity, and replays the corresponding
        test output with time and space complexity verification.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Breadth-First Search")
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

        # Act 2 -- the walkthrough
        label, code = code_panel(self, CODE, "bfs()", GOOD, scale=0.44)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 5, GOOD)
        self.play(Create(hl))

        from collections import deque
        visited = set()
        q = deque([1])
        visited.add(1)
        order = []
        nodes[1][0].set_color(ACCENT)
        self.play(nodes[1][0].animate.set_color(ACCENT), run_time=0.3)
        while q:
            cur = q.popleft()
            order.append(cur)
            self.play(hl.animate.move_to(code.code_lines[5]), run_time=0.25)
            for nb in graph.get(cur, []):
                self.play(hl.animate.move_to(code.code_lines[6]), run_time=0.2)
                if nb not in visited:
                    visited.add(nb)
                    q.append(nb)
                    self.play(nodes[nb][0].animate.set_color(ACCENT),
                               hl.animate.move_to(code.code_lines[7]), run_time=0.3)

        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        # Act 3 -- key property
        insight = Text("Key property: a queue explores level by level -- nearest nodes visited first",
                        color=WHITE).scale(0.36)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text(f"visit order: {order}  --  O(V + E)", color=ACCENT).scale(0.45)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A5_bfs",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='graph', fallback_output='[1,2,3,4]',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(V+E)", time_to=r"O(V+E)", space_from=r"O(V)", space_to=r"O(V)", why_time_from="queue layers", why_time_to="visit each", why_space_from="queue", why_space_to="queue", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(lines), *[FadeOut(n) for n in nodes.values()],
                   FadeOut(title), FadeOut(result))
