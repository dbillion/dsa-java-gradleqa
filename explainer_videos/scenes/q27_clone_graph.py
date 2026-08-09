"""
Q27: Clone Graph -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java cloneGraph() (real, verbatim).
Sample test: n0(0) <-> n1(1); clone(n0) is a deep copy  (AlgorithmsTest.Q27_cloneGraph)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, ACCENT, GOOD, SCENE_SHIFT, make_cube_row,
                       fixed_title, code_panel, make_highlight)

# Real test sample: two nodes, 0 <-> 1
node_vals = [0, 1]

CODE = """public static GraphNode cloneGraph(GraphNode node) {
    if (node == null) return null;
    var map = new HashMap<GraphNode, GraphNode>();
    var q = new ArrayDeque<GraphNode>();
    map.put(node, new GraphNode(node.val));
    q.add(node);
    while (!q.isEmpty()) {
        var cur = q.poll();
        for (var nb : cur.neighbors) {
            if (!map.containsKey(nb)) {
                map.put(nb, new GraphNode(nb.val));
                q.add(nb);
            }
            map.get(cur).neighbors.add(map.get(nb));
        }
    }
    return map.get(node);
}"""


class Q27ClonegraphWalkthrough(ThreeDScene):
    def construct(self):
        """
        Builds a 3D walkthrough of breadth-first graph cloning, including node mapping, edge preservation, test verification, and complexity analysis.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Clone Graph")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, len(node_vals), 1], y_range=[0, 10, 2],
                          z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)

        # Act 1 -- cold open: the original graph as a cube row (0 <-> 1)
        cubes, labels = make_cube_row(axes, node_vals, height_scale=0.6)
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.15))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.15))
        edge = Line3D(cubes[0].get_center(), cubes[1].get_center(), color=WHITE, thickness=0.01)
        self.play(Create(edge))
        self.wait(0.3)

        # Act 2 -- walkthrough: BFS, map original -> clone
        label, code = code_panel(self, CODE, "cloneGraph()", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 2, GOOD)
        self.play(Create(hl))

        clones = VGroup()
        clone_labels = VGroup()
        for i, v in enumerate(node_vals):
            c = cubes[i].copy().set_fill(GOOD, opacity=0.9)
            c.shift(OUT * 1.6)
            l = Text(str(v), color=GOOD).scale(0.32)
            l.rotate(90 * DEGREES, axis=RIGHT)
            l.next_to(c, DOWN, buff=0.12)
            clones.add(c)
            clone_labels.add(l)

        # seed: map.put(node, new GraphNode(node.val)) ; q.add(node)
        self.play(hl.animate.move_to(code.code_lines[4]), run_time=0.3)
        self.play(FadeIn(clones[0], shift=OUT * 0.3), FadeIn(clone_labels[0]), run_time=0.6)
        self.play(hl.animate.move_to(code.code_lines[5]), run_time=0.3)
        self.wait(0.2)

        # BFS pop node 0, discover neighbor 1
        self.play(hl.animate.move_to(code.code_lines[7]), run_time=0.3)
        self.play(hl.animate.move_to(code.code_lines[8]), run_time=0.3)
        self.play(hl.animate.move_to(code.code_lines[10]), run_time=0.3)
        self.play(FadeIn(clones[1], shift=OUT * 0.3), FadeIn(clone_labels[1]), run_time=0.6)

        # link clone edges both ways
        self.play(hl.animate.move_to(code.code_lines[13]), run_time=0.3)
        cedge = Line3D(clones[0].get_center(), clones[1].get_center(), color=GOOD, thickness=0.01)
        self.play(Create(cedge), run_time=0.6)

        # pop node 1, neighbor 0 already in map -> just wire the back edge
        self.play(hl.animate.move_to(code.code_lines[9]), run_time=0.3)
        self.play(Indicate(clones[0], color=ACCENT), run_time=0.6)
        self.play(hl.animate.move_to(code.code_lines[15]).set_color(ACCENT), run_time=0.3)
        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        # Act 3 -- key property
        insight = Text("Key property: the map is the memo -- every node is cloned exactly once",
                       color=WHITE).scale(0.38)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("deep copy, edges preserved  --  O(V + E)", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q27_cloneGraph",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='graph', fallback_output='clone',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(V+E)", time_to=r"O(V+E)", space_from=r"O(V)", space_to=r"O(V)", why_time_from="visit nodes", why_time_to="BFS+map", why_space_from="visited map", why_space_to="visited map", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(edge),
                  FadeOut(clones), FadeOut(clone_labels), FadeOut(cedge),
                  FadeOut(title), FadeOut(result))
