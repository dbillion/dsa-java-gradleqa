"""
Q24: Serialize Tree (level-order / BFS) -- single-path walkthrough.
Source: dsa-java-gradleqa/Algorithms.java serializeTree() (real, verbatim).
Sample test: tree 1(2,3) -> List.of(1,2,3)  (AlgorithmsTest.Q24_serializeTree)
Shape: default (cube row for the output list, sphere tree for structure).
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, ACCENT, GOOD, SCENE_SHIFT, make_cube_row,
                       fixed_title, code_panel, make_highlight)
from graph_tree_style import make_tree

# REAL test sample values (AlgorithmsTest.java)
positions = {1: (0, 1.6, 0), 2: (-1.4, 0.0, 0), 3: (1.4, 0.0, 0)}
edges = [(1, 2), (1, 3)]
bfs_order = [1, 2, 3]

CODE = """public static List<Integer> serializeTree(TreeNode root) {
    var out = new ArrayList<Integer>();
    if (root == null) return out;
    var q = new ArrayDeque<TreeNode>(); q.add(root);
    while (!q.isEmpty()) {
        var cur = q.poll();
        out.add(cur.val);
        if (cur.left != null) q.add(cur.left);
        if (cur.right != null) q.add(cur.right);
    }
    return out;
}"""


class Q24SerializetreeWalkthrough(ThreeDScene):
    def construct(self):
        """
        Animate a breadth-first traversal that serializes a binary tree and illustrates its output, queue states, source code, test verification, and complexity.
        
        Returns:
        	None
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Serialize Tree (BFS)")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[-3, 3, 1], y_range=[-2, 3, 1],
                          z_range=[-3, 3, 1], x_length=6.0, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        self.play(Create(axes), run_time=1)

        # Act 1 -- cold open: the tree
        nodes, lines = make_tree(axes, positions, edges)
        self.play(LaggedStart(*[FadeIn(nodes[n]) for n in nodes], lag_ratio=0.15))
        self.play(Create(lines), run_time=0.8)
        self.wait(0.3)

        # output row (starts hidden, fills as BFS emits)
        out_axes = ThreeDAxes(x_range=[0, 3, 1], y_range=[0, 5, 1],
                              z_range=[-2, 2, 1], x_length=3.5, y_length=2.5, z_length=2)
        out_axes.shift(SCENE_SHIFT + DOWN * 2.2)
        cubes, cube_labels = make_cube_row(out_axes, bfs_order, height_scale=0.5)
        cubes.set_opacity(0.0)
        cube_labels.set_opacity(0.0)
        self.add(cubes, cube_labels)

        # Act 2 -- walkthrough with real source
        label, code = code_panel(self, CODE, "serializeTree()", GOOD, scale=0.42)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 3, GOOD)
        self.play(Create(hl))

        queue_tag = Text("queue: [1]", color=GOOD).scale(0.38)
        self.add_fixed_in_frame_mobjects(queue_tag)
        queue_tag.to_edge(DOWN)
        self.play(Write(queue_tag))
        self.wait(0.3)

        queue_states = ["[2, 3]", "[3]", "[]"]
        for i, v in enumerate(bfs_order):
            self.play(hl.animate.move_to(code.code_lines[5]), run_time=0.25)
            self.play(nodes[v][0].animate.set_fill(GOOD, opacity=1.0), run_time=0.35)
            self.play(hl.animate.move_to(code.code_lines[6]), run_time=0.25)
            self.play(cubes[i].animate.set_opacity(0.9),
                      cube_labels[i].animate.set_opacity(1.0), run_time=0.4)
            self.play(hl.animate.move_to(code.code_lines[7]), run_time=0.2)
            new_tag = Text("queue: " + queue_states[i], color=GOOD).scale(0.38)
            self.add_fixed_in_frame_mobjects(new_tag)
            new_tag.to_edge(DOWN)
            self.play(Transform(queue_tag, new_tag), run_time=0.35)

        self.play(hl.animate.move_to(code.code_lines[10]).set_color(ACCENT), run_time=0.3)
        self.wait(0.5)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(queue_tag))

        # Act 3 -- key property
        insight = Text("The queue enforces level order: a node is emitted before its children",
                       color=WHITE).scale(0.38)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("[1, 2, 3]  --  O(n) time, O(w) queue", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q24_serializeTree",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='tree', fallback_output='string',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n)", time_to=r"O(n)", space_from=r"O(n)", space_to=r"O(n)", why_time_from="traverse", why_time_to="visit each", why_space_from="string", why_space_to="string buffer", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(out_axes), FadeOut(lines), FadeOut(cubes),
                  FadeOut(cube_labels), FadeOut(title), FadeOut(result),
                  *[FadeOut(nodes[n]) for n in nodes])
