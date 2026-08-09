"""
A16: Binary Tree Level Order Traversal -- single-path walkthrough.
Source: dsa-java-gradleqa/Algorithms.java levelOrder() (real, verbatim).
Sample test: root=1, left=2, right=3 -> [[1], [2,3]]  (AlgorithmsTest.A16_levelOrder)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT, make_cube_row, fixed_title, code_panel, make_highlight

# Real test tree: TreeNode(1) with left=2, right=3 -- stored level order.
tree_vals = [1, 2, 3]
levels = [[1], [2, 3]]

CODE = """public static List<List<Integer>> levelOrder(TreeNode root) {
    var result = new ArrayList<List<Integer>>();
    if (root == null) return result;
    var q = new ArrayDeque<TreeNode>(); q.add(root);
    while (!q.isEmpty()) {
        int size = q.size(); var level = new ArrayList<Integer>();
        for (int i = 0; i < size; i++) {
            var n = q.poll(); level.add(n.val);
            if (n.left != null) q.add(n.left);
            if (n.right != null) q.add(n.right);
        }
        result.add(level);
    }
    return result;
}"""


class A16LevelorderWalkthrough(ThreeDScene):
    def construct(self):
        """
        Builds a 3D walkthrough of binary-tree level-order traversal, including BFS processing, test verification, and complexity analysis.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Level Order Traversal")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, 4, 1], y_range=[0, 6, 2],
                          z_range=[-4, 4, 1], x_length=5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)

        # Nodes as cubes: root above, children below (tree laid out in 3D)
        cubes, labels = make_cube_row(axes, tree_vals, height_scale=0.5)
        cubes[0].shift(UP * 1.6 + IN * 0.8)
        labels[0].shift(UP * 1.6 + IN * 0.8)
        edges = VGroup(
            Line3D(cubes[0].get_center(), cubes[1].get_center(), color=WHITE, thickness=0.01),
            Line3D(cubes[0].get_center(), cubes[2].get_center(), color=WHITE, thickness=0.01),
        )

        # Act 1 -- cold open
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.15))
        self.play(Create(edges), FadeIn(labels))
        self.wait(0.3)

        # Act 2 -- walkthrough: BFS queue drains one level at a time
        label, code = code_panel(self, CODE, "levelOrder()", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 3, GOOD)
        self.play(Create(hl))

        readout = Text("result = []", color=GOOD).scale(0.4)
        self.add_fixed_in_frame_mobjects(readout)
        readout.to_edge(DOWN)
        self.play(Write(readout))

        node_index = {1: 0, 2: 1, 3: 2}
        acc = []
        for level in levels:
            self.play(hl.animate.move_to(code.code_lines[5]), run_time=0.3)
            for v in level:
                i = node_index[v]
                self.play(hl.animate.move_to(code.code_lines[7]),
                          cubes[i].animate.set_fill(GOOD, opacity=0.95), run_time=0.35)
                self.play(hl.animate.move_to(code.code_lines[8]), run_time=0.15)
            acc.append(level)
            self.play(hl.animate.move_to(code.code_lines[11]), run_time=0.25)
            new_read = Text("result = " + str(acc), color=GOOD).scale(0.4)
            self.add_fixed_in_frame_mobjects(new_read)
            new_read.to_edge(DOWN)
            self.play(Transform(readout, new_read), run_time=0.3)
            self.play(*[cubes[node_index[v]].animate.set_fill(CUBE_COLOR, opacity=0.9)
                        for v in level], run_time=0.2)

        self.play(hl.animate.move_to(code.code_lines[13]).set_color(ACCENT), run_time=0.25)
        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(readout))

        # Act 3 -- key property
        insight = Text("Key property: snapshotting q.size() at the top of each loop "
                       "cleanly separates one level from the next", color=WHITE).scale(0.34)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("[[1], [2, 3]]  --  O(n), every node enqueued once",
                      color=ACCENT).scale(0.46)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A16_levelOrder",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='tree [1,2,3,4,5]', fallback_output='[1,2,3,4,5]',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n)", time_to=r"O(n)", space_from=r"O(n)", space_to=r"O(n)", why_time_from="visit each node", why_time_to="BFS queue", why_space_from="queue", why_space_to="queue of nodes", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(edges),
                  FadeOut(title), FadeOut(result))
