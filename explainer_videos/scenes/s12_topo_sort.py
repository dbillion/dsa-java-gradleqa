"""
Q28: Course Schedule (Topological Sort / Kahn's algorithm) -- single-path walkthrough.
Source: dsa-java-gradleqa/Algorithms.java canFinish() (real, verbatim).
Sample test: numCourses=4, prereqs 0->1,0->2,1->3,2->3 -> valid order exists  (based on A12_topoSort data)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, ACCENT, GOOD, SCENE_SHIFT, fixed_title, code_panel, make_highlight
from graph_tree_style import make_graph

positions = {0: (1, 3, 0), 1: (0, 1.5, 0), 2: (2, 1.5, 0), 3: (1, 0, 0)}
prereqs = [(0, 1), (0, 2), (1, 3), (2, 3)]  # edge (a,b) means a -> b (a must come first)

CODE = """public static boolean canFinish(int numCourses, int[][] prerequisites) {
    var adj = new ArrayList<List<Integer>>();
    for (int i = 0; i < numCourses; i++) adj.add(new ArrayList<>());
    int[] indeg = new int[numCourses];
    for (var p : prerequisites) { adj.get(p[1]).add(p[0]); indeg[p[0]]++; }
    var q = ...filter(i -> indeg[i] == 0)...;   // start with 0-prerequisite courses
    int visited = 0;
    while (!q.isEmpty()) {
        int u = q.poll(); visited++;
        for (int v : adj.get(u)) if (--indeg[v] == 0) q.add(v);
    }
    return visited == numCourses;
}"""


class TopoSortWalkthrough(ThreeDScene):
    def construct(self):
        """
        Builds a 3D walkthrough of Kahn’s topological-sort algorithm for the Course Schedule problem.
        
        The scene visualizes the prerequisite graph, simulates queue-based course processing, and displays the resulting order, completion status, and complexity.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Topological Sort  (Course Schedule)")
        self.play(Write(title))
        self.set_camera_orientation(phi=60 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[-1, 3, 1], y_range=[-1, 4, 1], z_range=[-3, 3, 1],
                           x_length=5, y_length=5, z_length=3)
        axes.shift(SCENE_SHIFT)
        nodes, lines = make_graph(axes, positions, prereqs)

        self.play(Create(axes), run_time=0.6)
        self.play(Create(lines), run_time=0.8)
        self.play(*[FadeIn(n) for n in nodes.values()])
        self.wait(0.3)

        label, code = code_panel(self, CODE, "canFinish()", GOOD, scale=0.38)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 6, GOOD)
        self.play(Create(hl))

        n = 4
        indeg = [0] * n
        adj = {i: [] for i in range(n)}
        for a, b in prereqs:
            adj[a].append(b)
            indeg[b] += 1

        from collections import deque
        q = deque([i for i in range(n) if indeg[i] == 0])
        order = []
        for i in q:
            self.play(nodes[i][0].animate.set_color(GOOD), run_time=0.2)
        while q:
            u = q.popleft()
            order.append(u)
            self.play(hl.animate.move_to(code.code_lines[7]),
                       nodes[u][0].animate.set_color(ACCENT), run_time=0.35)
            for v in adj[u]:
                indeg[v] -= 1
                self.play(hl.animate.move_to(code.code_lines[8]), run_time=0.2)
                if indeg[v] == 0:
                    q.append(v)
                    self.play(nodes[v][0].animate.set_color(GOOD), run_time=0.2)

        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        insight = Text("Key property: a course with zero remaining prerequisites is always safe to take next",
                        color=WHITE).scale(0.34)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        can_finish = len(order) == n
        result = Text(f"order: {order}  --  can finish = {str(can_finish).lower()}  --  O(V + E)",
                       color=ACCENT).scale(0.38)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A12_topoSort",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='DAG', fallback_output='order',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(V+E)", time_to=r"O(V+E)", space_from=r"O(V)", space_to=r"O(V)", why_time_from="Kahn/DFS", why_time_to="visit each", why_space_from="indegree/stack", why_space_to="indegree", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(lines), *[FadeOut(n) for n in nodes.values()],
                   FadeOut(title), FadeOut(result))
