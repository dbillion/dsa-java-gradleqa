"""
A29: Permutations (backtracking with a used[] mask) -- single-path walkthrough.
Source: dsa-java-gradleqa/Algorithms.java permutations() (real, verbatim).
Sample test: permutations([1,2,3]).size() == 6   (AlgorithmsTest.A29_permutations)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, ACCENT, GOOD, SCENE_SHIFT,
                       make_cube_row, fixed_title, code_panel, make_highlight)
from shapes3d import make_cone_pointer, CONE_COLOR

nums = [1, 2, 3]
EXPECTED_COUNT = 6

CODE = """public static List<List<Integer>> permutations(int[] nums) {
    var res = new ArrayList<List<Integer>>();
    var used = new boolean[nums.length];
    backtrackPerm(nums, new ArrayList<>(), used, res);
    return res;
}"""


def _perm_tree(values):
    """
    Build coordinates for the permutation recursion tree.
    
    Parameters:
        values (iterable): Values used to form the tree paths.
    
    Returns:
        dict: A mapping from permutation prefixes to their two-dimensional coordinates.
    """
    layout = {(): (0.0, 2.0)}
    level_1 = [(v,) for v in values]
    for k, p in enumerate(level_1):
        layout[p] = ((k - 1) * 2.2, 0.6)
    slot = 0
    for p in level_1:
        rest = [v for v in values if v != p[0]]
        for v in rest:
            layout[p + (v,)] = (-2.75 + slot * 0.92, -0.8)
            slot += 1
    slot = 0
    for p in level_1:
        rest = [v for v in values if v != p[0]]
        for v in rest:
            last = [w for w in values if w not in (p[0], v)][0]
            layout[p + (v, last)] = (-2.75 + slot * 0.92, -2.0)
            slot += 1
    return layout


LAYOUT = _perm_tree(nums)


class A29PermutationsWalkthrough(ThreeDScene):
    def construct(self):
        """
        Animate a 3D walkthrough of permutation generation by backtracking.
        
        The scene visualizes the input values, recursion tree traversal, generated
        permutations, storage reuse through backtracking, complexity, and test
        verification.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, f"Permutations  (nums = {nums})")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[-3.5, 3.5, 1], y_range=[-3, 3, 1],
                          z_range=[-3, 3, 1], x_length=7.0, y_length=5.0, z_length=3)
        axes.shift(SCENE_SHIFT)

        # ACT 1 -- cold open: the input row
        cubes, labels = make_cube_row(axes, nums, height_scale=0.35)
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.12))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.12))
        self.wait(0.4)
        self.play(FadeOut(cubes), FadeOut(labels))

        # cone recursion tree
        cones, positions = {}, {}
        for key, (x, y) in LAYOUT.items():
            pos = axes.c2p(x, y, 0)
            positions[key] = pos
            cones[key] = make_cone_pointer(pos, color=CONE_COLOR, size=0.17, direction=UP)
        edges = VGroup()
        for key in LAYOUT:
            if key:
                edges.add(Line3D(positions[key[:-1]], positions[key],
                                 color=WHITE, thickness=0.007))

        self.play(FadeIn(cones[()]))
        self.play(LaggedStart(*[Create(e) for e in edges], lag_ratio=0.05), run_time=1.4)
        self.play(LaggedStart(*[FadeIn(cones[k]) for k in LAYOUT if k], lag_ratio=0.05))
        self.wait(0.3)

        # ACT 2 -- walkthrough: DFS choosing an unused element at each level
        label, code = code_panel(self, CODE, "permutations() backtracking", GOOD, scale=0.42)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 3, GOOD)
        self.play(Create(hl))

        marker = Dot3D(radius=0.08, color=ACCENT)
        marker.move_to(positions[()])
        trail = TracedPath(marker.get_center, stroke_color=ACCENT,
                           stroke_width=3, stroke_opacity=0.85)
        self.add(trail, marker)

        results = []

        def dfs(prefix):
            """
            Generate permutations by recursively extending the current prefix with each unused input value.
            
            Parameters:
            	prefix (tuple): The current partial permutation.
            """
            if len(prefix) == len(nums):
                results.append(prefix)
                self.play(cones[prefix].animate.set_color(GOOD),
                          hl.animate.move_to(code.code_lines[4]), run_time=0.22)
                return
            for v in nums:
                if v in prefix:
                    continue
                child = prefix + (v,)
                self.play(marker.animate.move_to(positions[child]),
                          hl.animate.move_to(code.code_lines[3]), run_time=0.28)
                dfs(child)
                self.play(marker.animate.move_to(positions[prefix]),
                          hl.animate.move_to(code.code_lines[2]), run_time=0.2)

        dfs(())

        count_txt = Text(f"{len(results)} permutations", color=GOOD).scale(0.42)
        self.add_fixed_in_frame_mobjects(count_txt)
        count_txt.to_edge(DOWN)
        self.play(Write(count_txt))
        self.wait(0.5)
        self.play(FadeOut(count_txt), FadeOut(label), FadeOut(code), FadeOut(hl),
                  FadeOut(trail), FadeOut(marker))

        # ACT 3 -- key property
        insight = Text("Key property: used[] + undo on the way back reuses one array for all n! paths",
                       color=WHITE).scale(0.35)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # ACT 4 -- payoff
        result = Text(f"{EXPECTED_COUNT} permutations of {nums}  --  O(n\u00b7n!)",
                      color=ACCENT).scale(0.45)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A29_permutations",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='[1,2,3]', fallback_output='6 perms',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n!)", time_to=r"O(n!)", space_from=r"O(n)", space_to=r"O(n)", why_time_from="n! leaves", why_time_to="backtrack tree", why_space_from="swap array", why_space_to="in place", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(edges), FadeOut(title), FadeOut(result),
                  *[FadeOut(c) for c in cones.values()])
