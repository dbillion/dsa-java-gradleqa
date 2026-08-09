"""
Q8: First Unique Character -- brute force O(n^2) nested scan vs O(n) hash count.
Optimized source: dsa-java-gradleqa/Algorithms.java firstUniqueChar() (real, verbatim).
Brute-force baseline: standard idiomatic nested-loop version (not in the repo).
Sample test: "leetcode" -> 0 ; "aabb" -> empty
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight,
                        complexity_payoff)

s = "leetcode"
idx = list(range(len(s)))
expected = 0

BRUTE_CODE = """static OptionalInt bruteForceFirstUnique(String s) {
    for (int i = 0; i < s.length(); i++) {
        boolean unique = true;
        for (int j = 0; j < s.length(); j++) {
            if (i != j && s.charAt(i) == s.charAt(j)) { unique = false; break; }
        }
        if (unique) return OptionalInt.of(i);
    }
    return OptionalInt.empty();
}"""

OPT_CODE = """public static OptionalInt firstUniqueChar(String s) {
    var counts = s.chars().boxed()
            .collect(Collectors.groupingBy(c -> c, Collectors.counting()));
    for (int i = 0; i < s.length(); i++) {
        if (counts.get((int) s.charAt(i)) == 1L) return OptionalInt.of(i);
    }
    return OptionalInt.empty();
}"""


def bf(x):
    """Calculate the quadratic growth value for an input size.
    
    Parameters:
    	x: The input size.
    
    Returns:
    	The square of the input size.
    """
    return x ** 2


def opt(x):
    """Calculate the linear-work reference value for input size x.
    
    Parameters:
        x (int): Input size.
    
    Returns:
        int: Eight times the input size.
    """
    return x * 8


class Q8FirstuniquecharBruteVsOptimized(ThreeDScene):
    def construct(self):
        """
        Builds a 3D animation comparing brute-force and hash-count approaches for finding the first unique character in `"leetcode"`.
        
        The scene visualizes each algorithm, highlights the resulting index, replays the corresponding test output, and compares their time complexities.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, 'First Unique Character  ("leetcode")')
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        # ACT 1 -- cold open
        axes = ThreeDAxes(x_range=[0, len(s), 1], y_range=[0, 4, 1],
                           z_range=[-4, 4, 1], x_length=7, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, idx, height_scale=0.0,
                                       min_height=0.5, label_fn=lambda i: s[i])

        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.08))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.08))
        self.wait(0.3)

        # ACT 2 -- brute force: every char rechecked against every other
        bf_label, bf_code = code_panel(self, BRUTE_CODE, "Brute force  O(n\u00b2)", ACCENT, scale=0.45)
        self.play(FadeIn(bf_label), FadeIn(bf_code))
        bf_hl = make_highlight(self, bf_code, 1, ACCENT)
        self.play(Create(bf_hl))

        particle = Dot3D(radius=0.07, color=ACCENT)
        particle.move_to(cubes[0].get_top())
        trail = TracedPath(particle.get_center, stroke_color=ACCENT,
                            stroke_width=1.5, stroke_opacity=0.5)
        self.add(trail, particle)

        for i in range(0, 4):
            self.play(bf_hl.animate.move_to(bf_code.code_lines[1]), run_time=0.1)
            for j in range(len(s)):
                self.play(particle.animate.move_to(cubes[j].get_top()),
                           bf_hl.animate.move_to(bf_code.code_lines[4]), run_time=0.07)

        self.wait(0.3)
        self.play(FadeOut(bf_label), FadeOut(bf_code), FadeOut(bf_hl),
                   FadeOut(trail), FadeOut(particle))

        # ACT 3 -- insight
        insight = Text("Insight: count every character once, then answer in a single scan",
                        color=WHITE).scale(0.4)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # ACT 4 -- optimized: hash counts, one pass
        opt_label, opt_code = code_panel(self, OPT_CODE, "Hash counts  O(n)", GOOD, scale=0.45)
        self.play(FadeIn(opt_label), FadeIn(opt_code))
        opt_hl = make_highlight(self, opt_code, 1, GOOD)
        self.play(Create(opt_hl))

        counts = {}
        for ch in s:
            counts[ch] = counts.get(ch, 0) + 1
        counts_txt = Text("counts: " + "  ".join(k + ":" + str(v) for k, v in counts.items()),
                           color=GOOD).scale(0.34)
        self.add_fixed_in_frame_mobjects(counts_txt)
        counts_txt.to_edge(DOWN)
        self.play(Write(counts_txt))
        self.wait(0.4)

        particle2 = Dot3D(radius=0.07, color=GOOD)
        particle2.move_to(cubes[0].get_top())
        trail2 = TracedPath(particle2.get_center, stroke_color=GOOD,
                             stroke_width=3, stroke_opacity=0.9)
        self.add(trail2, particle2)

        answer_idx = None
        for i, ch in enumerate(s):
            self.play(particle2.animate.move_to(cubes[i].get_top()),
                       opt_hl.animate.move_to(opt_code.code_lines[4]), run_time=0.25)
            if counts[ch] == 1:
                answer_idx = i
                self.play(cubes[i].animate.set_color(GOOD), run_time=0.3)
                break

        self.wait(0.4)
        self.play(FadeOut(opt_label), FadeOut(opt_code), FadeOut(opt_hl),
                   FadeOut(trail2), FadeOut(particle2), FadeOut(counts_txt))

        answer = Text("first unique index = " + str(answer_idx), color=GOOD).scale(0.5)
        self.add_fixed_in_frame_mobjects(answer)
        answer.to_edge(DOWN)
        self.play(Write(answer))
        self.wait(0.8)
        self.play(FadeOut(answer))

        # ACT 5 -- payoff
        self.move_camera(phi=0, theta=-90 * DEGREES, run_time=0.5)
        
        
        
        




        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q8_firstUniqueChar",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='"leetcode"', fallback_output='0',
        )
        test_replay(self, _cap)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title))
        complexity_payoff(self, bf, opt, "brute O(n\u00b2)", "hash count O(n)")
