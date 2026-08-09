"""
A27: Trie (prefix tree) -- single-path walkthrough.
Source: dsa-java-gradleqa/Algorithms.java Trie (real, verbatim).
Sample test: insert "cat", insert "car"; search("cat")=true, search("cap")=false,
             startsWith("ca")=true   (AlgorithmsTest.A27_trie)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                       fixed_title, code_panel, make_highlight)
from graph_tree_style import make_graph

WORDS = ["cat", "car"]
SEARCH_HIT = "cat"
SEARCH_MISS = "cap"
PREFIX = "ca"

CODE = """private static class Node { Map<Character, Node> ch = new HashMap<>(); boolean end = false; }
private final Node root = new Node();
public void insert(String w) {
    Node cur = root;
    for (char c : w.toCharArray()) cur = cur.ch.computeIfAbsent(c, k -> new Node());
    cur.end = true;
}
public boolean search(String w) {
    Node cur = root;
    for (char c : w.toCharArray()) { cur = cur.ch.get(c); if (cur == null) return false; }
    return cur.end;
}
public boolean startsWith(String pre) {
    Node cur = root;
    for (char c : pre.toCharArray()) { cur = cur.ch.get(c); if (cur == null) return false; }
    return true;
}"""

# Trie for {"cat", "car"}:  root -> c -> a -> {t, r}
POSITIONS = {
    "root": (0.0, 2.4, 0.0),
    "c": (0.0, 1.2, 0.0),
    "a": (0.0, 0.0, 0.0),
    "t": (-1.0, -1.2, 0.0),
    "r": (1.0, -1.2, 0.0),
}
EDGES = [("root", "c"), ("c", "a"), ("a", "t"), ("a", "r")]
PATHS = {"cat": ["root", "c", "a", "t"], "car": ["root", "c", "a", "r"]}


class A27TrieWalkthrough(ThreeDScene):
    def construct(self):
        """
        Builds an animated 3D walkthrough of trie insertion, searching, shared-prefix storage, and complexity.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, 'Trie  (insert "cat", "car")')
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[-3, 3, 1], y_range=[-2, 3, 1],
                          z_range=[-3, 3, 1], x_length=6.0, y_length=4.5, z_length=3)
        axes.shift(SCENE_SHIFT)
        nodes, lines = make_graph(axes, POSITIONS, EDGES)

        # ACT 1 -- cold open: the empty root, then the shared structure
        self.play(Create(axes), run_time=1)
        self.play(FadeIn(nodes["root"]))
        self.play(LaggedStart(*[Create(l) for l in lines], lag_ratio=0.15), run_time=1.2)
        self.play(LaggedStart(*[FadeIn(nodes[k]) for k in ["c", "a", "t", "r"]], lag_ratio=0.15))
        self.wait(0.3)

        # ACT 2 -- walkthrough: insert then search, code synced
        label, code = code_panel(self, CODE, "Trie insert / search", GOOD, scale=0.42)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 2, GOOD)
        self.play(Create(hl))

        marker = Dot3D(radius=0.09, color=ACCENT)
        marker.move_to(nodes["root"][0].get_center())
        trail = TracedPath(marker.get_center, stroke_color=ACCENT,
                           stroke_width=3, stroke_opacity=0.8)
        self.add(trail, marker)

        for w in WORDS:
            step = Text(f'insert("{w}")', color=ACCENT).scale(0.4)
            self.add_fixed_in_frame_mobjects(step)
            step.to_edge(DOWN)
            self.play(Write(step), hl.animate.move_to(code.code_lines[2]), run_time=0.4)
            marker.move_to(nodes["root"][0].get_center())
            for nid in PATHS[w][1:]:
                self.play(marker.animate.move_to(nodes[nid][0].get_center()),
                          hl.animate.move_to(code.code_lines[4]),
                          nodes[nid][0].animate.set_color(GOOD), run_time=0.3)
            self.play(hl.animate.move_to(code.code_lines[5]), run_time=0.2)
            self.play(FadeOut(step), run_time=0.2)

        # search("cat") -- true (terminal flag set)
        step = Text(f'search("{SEARCH_HIT}")  ->  true', color=GOOD).scale(0.4)
        self.add_fixed_in_frame_mobjects(step)
        step.to_edge(DOWN)
        self.play(Write(step), hl.animate.move_to(code.code_lines[7]), run_time=0.4)
        marker.move_to(nodes["root"][0].get_center())
        for nid in PATHS[SEARCH_HIT][1:]:
            self.play(marker.animate.move_to(nodes[nid][0].get_center()),
                      hl.animate.move_to(code.code_lines[9]), run_time=0.3)
        self.play(hl.animate.move_to(code.code_lines[10]).set_color(GOOD), run_time=0.3)
        self.wait(0.4)
        self.play(FadeOut(step))

        # search("cap") -- false, falls off the tree at 'p'
        step = Text(f'search("{SEARCH_MISS}")  ->  false  (no child \'p\')', color=ACCENT).scale(0.4)
        self.add_fixed_in_frame_mobjects(step)
        step.to_edge(DOWN)
        self.play(Write(step), hl.animate.move_to(code.code_lines[7]).set_color(ACCENT), run_time=0.4)
        marker.move_to(nodes["root"][0].get_center())
        for nid in ["c", "a"]:
            self.play(marker.animate.move_to(nodes[nid][0].get_center()),
                      hl.animate.move_to(code.code_lines[9]), run_time=0.3)
        dead = Cross(scale_factor=0.3, color=ACCENT)
        dead.move_to(nodes["a"][0].get_center() + DOWN * 0.9)
        self.play(Create(dead), run_time=0.4)
        self.wait(0.5)
        self.play(FadeOut(step), FadeOut(dead), FadeOut(trail), FadeOut(marker))
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        # ACT 3 -- key property
        insight = Text('Key property: "cat" and "car" share the prefix path "ca" -- stored once',
                       color=WHITE).scale(0.38)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.play(nodes["c"][0].animate.set_color(ACCENT), nodes["a"][0].animate.set_color(ACCENT))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # ACT 4 -- payoff
        result = Text('startsWith("ca") = true  --  O(len(word)) per op', color=ACCENT).scale(0.45)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A27_trie",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='["apple","app","ape"]', fallback_output='true',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(L)", time_to=r"O(L)", space_from=r"O(N*L)", space_to=r"O(N*L)", why_time_from="traverse per char", why_time_to="per insert O(L)", why_space_from="node map", why_space_to="stores all words", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(lines), FadeOut(title), FadeOut(result),
                  *[FadeOut(nodes[k]) for k in POSITIONS])
