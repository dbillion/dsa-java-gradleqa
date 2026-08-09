"""
Q24: Binary Tree Inorder Traversal -- single-path walkthrough
(manim-dsa-single-path skill, 4 acts). Cube nodes (default shape vocabulary).
Source: dsa-java-gradleqa/Algorithms.java inorder() (real, verbatim).
Sample test: root = 2 with left 1, right 3  =>  [1, 2, 3]
(AlgorithmsTest.Q24_inorder)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight)
from shapes3d import make_cone_pointer

# node order in the cube row: [root, left, right] = [2, 1, 3]
node_values = [2, 1, 3]
ROOT, LEFT, RIGHT = 0, 1, 2
INORDER = [LEFT, ROOT, RIGHT]

CODE = """public static List<Integer> inorder(TreeNode root) {
    return root == null ? List.of()
            : Stream.concat(Stream.concat(inorder(root.left).stream(), Stream.of(root.val)),
                             inorder(root.right).stream()).toList();
}"""


class Q24InorderWalkthrough(ThreeDScene):
    def construct(self):
        """
        Build and animate a 3D walkthrough of binary-tree inorder traversal.
        
        The scene demonstrates recursive traversal of a three-node binary search tree,
        displays the sorted output, replays the corresponding JUnit test, and presents
        the traversal's time and space complexity.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Binary Tree Inorder Traversal")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, 4, 1], y_range=[0, 6, 2],
                           z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)

        cubes, labels = make_cube_row(axes, node_values, height_scale=0.35)
        tree_pos = {
            ROOT: axes.c2p(1.5, 0, 1.4),
            LEFT: axes.c2p(0.6, 0, -0.3),
            RIGHT: axes.c2p(2.4, 0, -0.3),
        }
        for k, pos in tree_pos.items():
            cubes[k].move_to(pos)
            labels[k].next_to(cubes[k], DOWN, buff=0.12)
        edges = VGroup(
            Line3D(tree_pos[ROOT], tree_pos[LEFT], color=WHITE, thickness=0.01),
            Line3D(tree_pos[ROOT], tree_pos[RIGHT], color=WHITE, thickness=0.01),
        )

        # ACT 1 -- cold open
        self.play(Create(axes), run_time=1)
        self.play(FadeIn(cubes[ROOT], shift=UP * 0.3))
        self.play(Create(edges),
                   FadeIn(cubes[LEFT], shift=UP * 0.3), FadeIn(cubes[RIGHT], shift=UP * 0.3))
        self.play(*[FadeIn(l) for l in labels])
        self.wait(0.3)

        # ACT 2 -- walkthrough: left subtree, node, right subtree
        label, code = code_panel(self, CODE, "inorder()", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 1, GOOD)
        self.play(Create(hl))

        cursor = make_cone_pointer(cubes[ROOT].get_top() + UP * 0.5, color=ACCENT)
        self.play(FadeIn(cursor))

        out_group = VGroup()
        line_for = {LEFT: 2, ROOT: 2, RIGHT: 3}
        for slot, k in enumerate(INORDER):
            self.play(hl.animate.move_to(code.code_lines[line_for[k]]),
                       cursor.animate.move_to(cubes[k].get_top() + UP * 0.5),
                       run_time=0.5)
            self.play(cubes[k].animate.set_color(GOOD), run_time=0.25)
            emitted = Text(str(node_values[k]), color=GOOD).scale(0.4)
            self.add_fixed_in_frame_mobjects(emitted)
            emitted.to_edge(DOWN).shift(RIGHT * (slot - 1) * 0.6 + UP * 0.6)
            out_group.add(emitted)
            self.play(FadeIn(emitted, shift=UP * 0.2), run_time=0.3)

        self.wait(0.4)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(cursor))

        # ACT 3 -- key property
        insight = Text("Key property: left, then node, then right -- inorder on a BST emits sorted values",
                        color=WHITE).scale(0.35)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # ACT 4 -- payoff
        result = Text("[1, 2, 3]  --  O(n) nodes visited once", color=ACCENT).scale(0.45)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q24_inorder",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='tree', fallback_output='inorder',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n)", time_to=r"O(n)", space_from=r"O(h)", space_to=r"O(h)", why_time_from="recurse", why_time_to="visit each", why_space_from="stack", why_space_to="stack", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(edges),
                   FadeOut(out_group), FadeOut(title), FadeOut(result))
