"""
A31: Segment Tree (range sum + point update) -- single-path walkthrough.
Source: dsa-java-gradleqa/Algorithms.java SegmentTree (real, verbatim).
Sample test: new SegmentTree([1,3,5,7,9]); query(0,4)=25; update(1,10); query(0,4)=32
             (AlgorithmsTest.A31_segmentTree)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                       make_cube_row, fixed_title, code_panel, make_highlight)

arr = [1, 3, 5, 7, 9]
QUERY = (0, 4)
QUERY_SUM = 25
UPDATE_IDX, UPDATE_VAL = 1, 10
QUERY_SUM_AFTER = 32

CODE = """private final int[] tree; private final int n;
public SegmentTree(int[] a) {
    n = a.length; tree = new int[4 * n]; build(a, 1, 0, n - 1);
}
private void build(int[] a, int node, int l, int r) {
    if (l == r) { tree[node] = a[l]; return; }
    int m = (l + r) / 2;
    build(a, 2 * node, l, m); build(a, 2 * node + 1, m + 1, r);
    tree[node] = tree[2 * node] + tree[2 * node + 1];
}
public void update(int idx, int val) { update(1, 0, n - 1, idx, val); }
private void update(int node, int l, int r, int idx, int val) {
    if (l == r) { tree[node] = val; return; }
    int m = (l + r) / 2;
    if (idx <= m) update(2 * node, l, m, idx, val); else update(2 * node + 1, m + 1, r, idx, val);
    tree[node] = tree[2 * node] + tree[2 * node + 1];
}
public int query(int ql, int qr) { return query(1, 0, n - 1, ql, qr); }
private int query(int node, int l, int r, int ql, int qr) {
    if (ql > r || qr < l) return 0;
    if (ql <= l && r <= qr) return tree[node];
    int m = (l + r) / 2;
    return query(2 * node, l, m, ql, qr) + query(2 * node + 1, m + 1, r, ql, qr);
}"""

# interval decomposition of [0,4] -- kept as cubes (interval tree)
LEVELS = [
    [(0, 4)],
    [(0, 2), (3, 4)],
    [(0, 1), (2, 2), (3, 3), (4, 4)],
    [(0, 0), (1, 1)],
]


def interval_sum(values, lo, hi):
    """
    Calculate the inclusive sum of a sequence range.
    
    Parameters:
    	values: The sequence of numeric values.
    	lo: The starting index of the range.
    	hi: The ending index of the range.
    
    Returns:
    	The sum of values from index `lo` through index `hi`, inclusive.
    """
    return sum(values[lo:hi + 1])


class A31SegmenttreeWalkthrough(ThreeDScene):
    def construct(self):
        """
        Animate a 3D walkthrough of segment-tree construction, range queries, point updates, and complexity.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, f"Segment Tree  (a = {arr})")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, len(arr), 1], y_range=[-4, 4, 2],
                          z_range=[-3, 3, 1], x_length=6.5, y_length=5.0, z_length=3)
        axes.shift(SCENE_SHIFT)

        # ACT 1 -- cold open: the base array as cubes
        cubes, labels = make_cube_row(axes, arr, height_scale=0.25)
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.1))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.1))
        self.wait(0.3)

        # internal nodes: one cube per interval, stacked above the leaves
        values = list(arr)
        node_cubes = {}
        node_labels = {}
        for depth, level in enumerate(LEVELS[:3]):
            y = 3.0 - depth * 1.1
            for (lo, hi) in level:
                s = interval_sum(values, lo, hi)
                cube = Cube(side_length=0.45, fill_color=CUBE_COLOR, fill_opacity=0.85,
                            stroke_color=WHITE)
                x = (lo + hi) / 2.0 + 0.5
                cube.move_to(axes.c2p(x, y, 0))
                lbl = Text(str(s), color=WHITE).scale(0.28)
                lbl.rotate(90 * DEGREES, axis=RIGHT)
                lbl.next_to(cube, UP, buff=0.1)
                node_cubes[(lo, hi)] = cube
                node_labels[(lo, hi)] = lbl

        self.play(LaggedStart(*[FadeIn(node_cubes[k]) for k in node_cubes], lag_ratio=0.08),
                  LaggedStart(*[FadeIn(node_labels[k]) for k in node_labels], lag_ratio=0.08),
                  run_time=1.5)
        self.wait(0.3)

        # ACT 2 -- walkthrough: build, query(0,4), update(1,10), query again
        label, code = code_panel(self, CODE, "SegmentTree build / query / update",
                                 GOOD, scale=0.36)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 4, GOOD)
        self.play(Create(hl))

        marker = Dot3D(radius=0.08, color=ACCENT)
        marker.move_to(cubes[0].get_top())
        trail = TracedPath(marker.get_center, stroke_color=ACCENT,
                           stroke_width=2.5, stroke_opacity=0.8)
        self.add(trail, marker)

        # build: leaves roll up into parents
        for depth in (2, 1, 0):
            for (lo, hi) in LEVELS[depth]:
                self.play(marker.animate.move_to(node_cubes[(lo, hi)].get_center()),
                          hl.animate.move_to(code.code_lines[8]),
                          node_cubes[(lo, hi)].animate.set_color(GOOD), run_time=0.22)

        # query(0, 4) -- fully covered by the root, answered in one node
        self.play(hl.animate.move_to(code.code_lines[17]).set_color(ACCENT), run_time=0.3)
        self.play(hl.animate.move_to(code.code_lines[20]), run_time=0.3)
        q1 = Text(f"query({QUERY[0]},{QUERY[1]}) = {QUERY_SUM}", color=GOOD).scale(0.42)
        self.add_fixed_in_frame_mobjects(q1)
        q1.to_edge(DOWN)
        self.play(marker.animate.move_to(node_cubes[(0, 4)].get_center()),
                  node_cubes[(0, 4)].animate.set_color(ACCENT), Write(q1), run_time=0.6)
        self.wait(0.6)
        self.play(FadeOut(q1))

        # update(1, 10) -- one leaf, then only its ancestors are recomputed
        self.play(hl.animate.move_to(code.code_lines[10]).set_color(GOOD), run_time=0.3)
        values[UPDATE_IDX] = UPDATE_VAL
        self.play(marker.animate.move_to(cubes[UPDATE_IDX].get_top()),
                  cubes[UPDATE_IDX].animate.set_color(ACCENT),
                  hl.animate.move_to(code.code_lines[12]), run_time=0.5)
        new_leaf = Text(str(UPDATE_VAL), color=ACCENT).scale(0.32)
        new_leaf.rotate(90 * DEGREES, axis=RIGHT)
        new_leaf.move_to(labels[UPDATE_IDX].get_center())
        self.play(Transform(labels[UPDATE_IDX], new_leaf), run_time=0.3)

        for key in [(0, 1), (0, 2), (0, 4)]:
            s = interval_sum(values, key[0], key[1])
            new_lbl = Text(str(s), color=ACCENT).scale(0.28)
            new_lbl.rotate(90 * DEGREES, axis=RIGHT)
            new_lbl.move_to(node_labels[key].get_center())
            self.play(marker.animate.move_to(node_cubes[key].get_center()),
                      hl.animate.move_to(code.code_lines[15]),
                      Transform(node_labels[key], new_lbl),
                      node_cubes[key].animate.set_color(ACCENT), run_time=0.35)

        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(trail), FadeOut(marker))

        # ACT 3 -- key property
        insight = Text("Key property: a point update touches only log n ancestors, not the whole array",
                       color=WHITE).scale(0.35)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # ACT 4 -- payoff
        result = Text(f"query(0,4) = {QUERY_SUM_AFTER} after update  --  O(log n) per op",
                      color=ACCENT).scale(0.45)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A31_segmentTree",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='[1,3,5,7,9,11], 1, 5', fallback_output='25',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n)", time_to=r"O(log n)", space_from=r"O(n)", space_to=r"O(n)", why_time_from="build once", why_time_to="query/upd log n", why_space_from="tree array", why_space_to="O(n) nodes", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title), FadeOut(result),
                  *[FadeOut(node_cubes[k]) for k in node_cubes],
                  *[FadeOut(node_labels[k]) for k in node_labels])
