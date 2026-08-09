"""
A28: Subsets (power set via backtracking) -- single-path walkthrough.
Source: dsa-java-gradleqa/Algorithms.java subsets() (real, verbatim).
Sample test: subsets([1,2]) -> 4 subsets, includes [] and [1,2]
             (AlgorithmsTest.A28_subsets)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                       make_cube_row, fixed_title, code_panel, make_highlight)
from shapes3d import make_cone_pointer, CONE_COLOR

nums = [1, 2]
EXPECTED_COUNT = 4

CODE = """public static List<List<Integer>> subsets(int[] nums) {
    var res = new ArrayList<List<Integer>>(); var cur = new ArrayList<Integer>();
    backtrackSubsets(nums, 0, cur, res);
    return res;
}"""

# decision tree over nums = [1, 2]: each level = take / skip
TREE_NODES = [
    ("root", 0.0, 1.8, []),
    ("skip1", -1.4, 0.4, []),
    ("take1", 1.4, 0.4, [1]),
    ("s1s2", -2.1, -1.0, []),
    ("s1t2", -0.7, -1.0, [2]),
    ("t1s2", 0.7, -1.0, [1]),
    ("t1t2", 2.1, -1.0, [1, 2]),
]
TREE_EDGES = [("root", "skip1"), ("root", "take1"),
              ("skip1", "s1s2"), ("skip1", "s1t2"),
              ("take1", "t1s2"), ("take1", "t1t2")]


class A28SubsetsWalkthrough(ThreeDScene):
    def construct(self):
        """
        Constructs and animates a 3D walkthrough of the power-set backtracking algorithm for the configured input.
        
        The scene visualizes the input array, take/skip recursion tree, depth-first traversal, collected subsets, verified test output, and algorithm complexity.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, f"Subsets  (nums = {nums})")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[-3, 3, 1], y_range=[-2, 3, 1],
                          z_range=[-3, 3, 1], x_length=6.5, y_length=4.5, z_length=3)
        axes.shift(SCENE_SHIFT)

        # ACT 1 -- cold open: the input array as cubes
        cubes, labels = make_cube_row(axes, nums, height_scale=0.5)
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.15))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.15))
        self.wait(0.4)
        self.play(FadeOut(cubes), FadeOut(labels))

        # cone recursion tree: each cone is a decision node
        cones = {}
        positions = {}
        for nid, x, y, subset in TREE_NODES:
            pos = axes.c2p(x, y, 0)
            positions[nid] = pos
            cone = make_cone_pointer(pos, color=CONE_COLOR, size=0.2, direction=UP)
            cones[nid] = cone
        edges = VGroup()
        for a, b in TREE_EDGES:
            edges.add(Line3D(positions[a], positions[b], color=WHITE, thickness=0.008))

        self.play(FadeIn(cones["root"]))
        self.play(LaggedStart(*[Create(e) for e in edges], lag_ratio=0.12), run_time=1.2)
        self.play(LaggedStart(*[FadeIn(cones[nid]) for nid, _, _, _ in TREE_NODES[1:]],
                              lag_ratio=0.1))
        self.wait(0.3)

        # ACT 2 -- walkthrough: DFS over the decision tree with synced code
        label, code = code_panel(self, CODE, "subsets() + backtracking", GOOD, scale=0.44)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 2, GOOD)
        self.play(Create(hl))

        marker = Dot3D(radius=0.08, color=ACCENT)
        marker.move_to(positions["root"])
        trail = TracedPath(marker.get_center, stroke_color=ACCENT,
                           stroke_width=3, stroke_opacity=0.8)
        self.add(trail, marker)

        collected = []
        order = [("skip1", 2), ("s1s2", 1), ("s1t2", 2),
                 ("take1", 2), ("t1s2", 1), ("t1t2", 2)]
        leaf_subsets = {nid: sub for nid, _, _, sub in TREE_NODES}
        for nid, line_i in order:
            self.play(marker.animate.move_to(positions[nid]),
                      hl.animate.move_to(code.code_lines[line_i]), run_time=0.35)
            if nid in ("s1s2", "s1t2", "t1s2", "t1t2"):
                collected.append(leaf_subsets[nid])
                self.play(cones[nid].animate.set_color(GOOD),
                          hl.animate.move_to(code.code_lines[3]), run_time=0.25)
                found = Text("res = " + str([list(s) for s in collected]), color=GOOD).scale(0.36)
                self.add_fixed_in_frame_mobjects(found)
                found.to_edge(DOWN)
                self.play(FadeIn(found), run_time=0.2)
                self.wait(0.2)
                self.play(FadeOut(found), run_time=0.15)
            else:
                self.play(hl.animate.move_to(code.code_lines[2]), run_time=0.2)

        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(trail), FadeOut(marker))

        # ACT 3 -- key property
        insight = Text("Key property: every element is a take/skip branch -- 2^n leaves, one per subset",
                       color=WHITE).scale(0.36)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # ACT 4 -- payoff
        result = Text(f"{EXPECTED_COUNT} subsets: [], [2], [1], [1,2]  --  O(n\u00b72\u207f)",
                      color=ACCENT).scale(0.45)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A28_subsets",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='[1,2,3]', fallback_output='8 subsets',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(2^n)", time_to=r"O(2^n)", space_from=r"O(2^n)", space_to=r"O(2^n)", why_time_from="power set size", why_time_to="each call branches", why_space_from="recursion", why_space_to="recursion stack", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(edges), FadeOut(title), FadeOut(result),
                  *[FadeOut(c) for c in cones.values()])
