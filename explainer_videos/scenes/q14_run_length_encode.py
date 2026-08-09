"""
Q14: Run Length Encode -- single-path walkthrough (count runs, flush on change).
Source: dsa-java-gradleqa/Algorithms.java runLengthEncode() (real, verbatim).
Sample test: "aaabbc" -> "a3b2c1"
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight)

s = "aaabbc"
idx = list(range(len(s)))
expected = "a3b2c1"

CODE = """public static RLE runLengthEncode(String s) {
    if (s.isEmpty()) return new RLE("");
    var sb = new StringBuilder();
    int count = 1;
    for (int i = 1; i <= s.length(); i++) {
        if (i < s.length() && s.charAt(i) == s.charAt(i - 1)) count++;
        else { sb.append(s.charAt(i - 1)).append(count); count = 1; }
    }
    return new RLE(sb.toString());
}"""


class Q14RunlengthencodeWalkthrough(ThreeDScene):
    def construct(self):
        """Builds a 3D walkthrough of run-length encoding the input string and displays its result and complexity."""
        self.camera.background_color = DARK_BG
        title = fixed_title(self, 'Run Length Encoding  ("aaabbc")')
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        # ACT 1 -- cold open
        axes = ThreeDAxes(x_range=[0, len(s), 1], y_range=[0, 4, 1],
                           z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, idx, height_scale=0.0,
                                       min_height=0.5, label_fn=lambda i: s[i])

        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.1))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.1))
        self.wait(0.3)

        # ACT 2 -- walkthrough: scan, count, flush at each run boundary
        label, code = code_panel(self, CODE, "runLengthEncode()", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 4, GOOD)
        self.play(Create(hl))

        out_txt = Text('out = ""', color=GOOD).scale(0.42)
        self.add_fixed_in_frame_mobjects(out_txt)
        out_txt.to_edge(DOWN)
        self.play(Write(out_txt))

        marker = Dot3D(radius=0.08, color=ACCENT)
        marker.move_to(cubes[0].get_top())
        trail = TracedPath(marker.get_center, stroke_color=ACCENT,
                            stroke_width=2.5, stroke_opacity=0.85)
        self.add(trail, marker)

        out = ""
        count = 1
        run_start = 0
        for i in range(1, len(s) + 1):
            pos = min(i, len(s) - 1)
            self.play(marker.animate.move_to(cubes[pos].get_top()), run_time=0.2)
            if i < len(s) and s[i] == s[i - 1]:
                count += 1
                self.play(hl.animate.move_to(code.code_lines[5]), run_time=0.14)
            else:
                out += s[i - 1] + str(count)
                new_txt = Text('out = "' + out + '"', color=GOOD).scale(0.42)
                self.add_fixed_in_frame_mobjects(new_txt)
                new_txt.to_edge(DOWN)
                self.play(hl.animate.move_to(code.code_lines[6]),
                           *[cubes[k].animate.set_color(GOOD) for k in range(run_start, i)],
                           Transform(out_txt, new_txt), run_time=0.35)
                self.remove(new_txt)
                count = 1
                run_start = i

        self.play(hl.animate.move_to(code.code_lines[8]).set_color(ACCENT), run_time=0.2)
        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl),
                   FadeOut(trail), FadeOut(marker), FadeOut(out_txt))

        # ACT 3 -- key property
        insight = Text("Key property: one pass, flush a run only when the character changes",
                        color=WHITE).scale(0.38)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # ACT 4 -- payoff
        result = Text('encoded = "' + out + '"  --  O(n)', color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q14_runLengthEncode",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='"aaabbc"', fallback_output='"a3b2c1"',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n)", time_to=r"O(n)", space_from=r"O(n)", space_to=r"O(n)", why_time_from="single pass", why_time_to="single pass", why_space_from="output built", why_space_to="output string", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title), FadeOut(result))
