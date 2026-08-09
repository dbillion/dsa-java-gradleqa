"""
Q12: Longest Common Prefix -- single-path walkthrough (shrink the candidate prefix).
Source: dsa-java-gradleqa/Algorithms.java longestCommonPrefix() (real, verbatim).
Sample test: ["flower","flow","flight"] -> "fl"
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight)

strs = ["flower", "flow", "flight"]
idx = list(range(len(strs)))

CODE = """public static String longestCommonPrefix(String[] strs) {
    if (strs.length == 0) return "";
    String prefix = strs[0];
    for (String s : strs) {
        while (!s.startsWith(prefix)) prefix = prefix.substring(0, prefix.length() - 1);
    }
    return prefix;
}"""


class Q12LongestcommonprefixWalkthrough(ThreeDScene):
    def construct(self):
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Longest Common Prefix")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        # ACT 1 -- cold open
        axes = ThreeDAxes(x_range=[0, len(strs), 1], y_range=[0, 4, 1],
                           z_range=[-4, 4, 1], x_length=6, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, idx, height_scale=0.0,
                                       min_height=0.5, label_fn=lambda i: strs[i])

        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.12))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.12))
        self.wait(0.3)

        # ACT 2 -- walkthrough: prefix starts as strs[0] and only ever shrinks
        label, code = code_panel(self, CODE, "longestCommonPrefix()", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 2, GOOD)
        self.play(Create(hl))

        prefix = strs[0]
        prefix_txt = Text('prefix = "' + prefix + '"', color=GOOD).scale(0.42)
        self.add_fixed_in_frame_mobjects(prefix_txt)
        prefix_txt.to_edge(DOWN)
        self.play(Write(prefix_txt))

        marker = Dot3D(radius=0.08, color=ACCENT)
        marker.move_to(cubes[0].get_top())
        trail = TracedPath(marker.get_center, stroke_color=ACCENT,
                            stroke_width=2.5, stroke_opacity=0.85)
        self.add(trail, marker)

        for i, s in enumerate(strs):
            self.play(marker.animate.move_to(cubes[i].get_top()),
                       hl.animate.move_to(code.code_lines[3]),
                       cubes[i].animate.set_color(ACCENT), run_time=0.3)
            while not s.startswith(prefix):
                prefix = prefix[:len(prefix) - 1]
                new_txt = Text('prefix = "' + prefix + '"', color=GOOD).scale(0.42)
                self.add_fixed_in_frame_mobjects(new_txt)
                new_txt.to_edge(DOWN)
                self.play(hl.animate.move_to(code.code_lines[4]),
                           Transform(prefix_txt, new_txt), run_time=0.28)
                self.remove(new_txt)
            self.play(cubes[i].animate.set_color(GOOD), run_time=0.18)

        self.play(hl.animate.move_to(code.code_lines[6]).set_color(ACCENT), run_time=0.2)
        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl),
                   FadeOut(trail), FadeOut(marker), FadeOut(prefix_txt))

        # ACT 3 -- key property
        insight = Text("Key property: the prefix only ever shrinks -- never re-grows",
                        color=WHITE).scale(0.4)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # ACT 4 -- payoff
        result = Text('answer = "' + prefix + '"  --  O(n \u00b7 m)', color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q12_longestCommonPrefix",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='["flower","flow","flight"]', fallback_output='"fl"',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n*m)", time_to=r"O(n*m)", space_from=r"O(1)", space_to=r"O(1)", why_time_from="compare each string", why_time_to="char-by-char", why_space_from="in place", why_space_to="no extra storage", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title), FadeOut(result))
