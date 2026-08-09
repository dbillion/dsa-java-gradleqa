"""
A25: KMP substring search -- brute force O(n*m) scan vs KMP O(n+m).
Optimized source: dsa-java-gradleqa/Algorithms.java kmpSearch() (real, verbatim).
Brute-force baseline: standard idiomatic nested-loop scan (not in the repo).
Sample test: kmpSearch("hello world", "llo") -> 2   (AlgorithmsTest.A25_kmp)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                       make_cube_row, fixed_title, code_panel, make_highlight,
                       complexity_payoff)

text = "hello world"
pat = "llo"
expected = 2

BRUTE_CODE = """static int bruteForceSearch(String text, String pat) {
    int n = text.length(), m = pat.length();
    for (int i = 0; i + m <= n; i++) {
        int j = 0;
        while (j < m && text.charAt(i + j) == pat.charAt(j)) j++;
        if (j == m) return i;
    }
    return -1;
}"""

OPT_CODE = """public static int kmpSearch(String text, String pat) {
    int n = text.length(), m = pat.length();
    int[] lps = new int[m];
    for (int i = 1, len = 0; i < m; ) {
        if (pat.charAt(i) == pat.charAt(len)) lps[i++] = ++len;
        else if (len != 0) len = lps[len - 1]; else i++;
    }
    for (int i = 0, j = 0; i < n; ) {
        if (text.charAt(i) == pat.charAt(j)) { i++; j++; if (j == m) return i - m; }
        else if (j != 0) j = lps[j - 1]; else i++;
    }
    return -1;
}"""


def bf(x):
    """Calculate the quadratic growth value for a given input.
    
    Parameters:
        x: The input value.
    
    Returns:
        The square of x.
    """
    return x ** 2


def opt(x):
    """
    Calculate the optimized growth value as eight times the input.
    
    Parameters:
    	x (int | float): Input value
    
    Returns:
    	int | float: Eight times the input
    """
    return x * 8


class A25KmpBruteVsOptimized(ThreeDScene):
    def construct(self):
        """
        Animate a visual comparison of brute-force substring search and KMP.
        
        The scene demonstrates brute-force alignment retries, KMP prefix information
        through an LPS table, the resulting match index, verified test output, and the
        complexity difference between the two approaches.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, f'KMP Search  ("{text}", "{pat}")')
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        chars = list(text)
        axes = ThreeDAxes(x_range=[0, len(chars), 1], y_range=[0, 4, 1],
                          z_range=[-4, 4, 1], x_length=7.5, y_length=3, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, [ord(c) for c in chars], height_scale=0.0,
                                      min_height=0.4, label_fn=lambda v: chr(v))

        # ACT 1 -- cold open: the haystack
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.06))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.06))
        self.wait(0.3)

        # ACT 2 -- brute force: restart the pattern at every shift
        bf_label, bf_code = code_panel(self, BRUTE_CODE, "Brute force  O(n\u00b7m)", ACCENT)
        self.play(FadeIn(bf_label), FadeIn(bf_code))
        bf_hl = make_highlight(self, bf_code, 2, ACCENT)
        self.play(Create(bf_hl))

        particle = Dot3D(radius=0.07, color=ACCENT)
        particle.move_to(cubes[0].get_top())
        trail = TracedPath(particle.get_center, stroke_color=ACCENT,
                           stroke_width=1.5, stroke_opacity=0.5)
        self.add(trail, particle)

        m = len(pat)
        found = -1
        for i in range(len(chars) - m + 1):
            self.play(particle.animate.move_to(cubes[i].get_top()),
                      bf_hl.animate.move_to(bf_code.code_lines[2]), run_time=0.12)
            j = 0
            while j < m and chars[i + j] == pat[j]:
                self.play(particle.animate.move_to(cubes[i + j].get_top()),
                          bf_hl.animate.move_to(bf_code.code_lines[4]), run_time=0.1)
                j += 1
            if j == m:
                found = i
                self.play(bf_hl.animate.move_to(bf_code.code_lines[5]).set_color(GOOD),
                          *[cubes[i + k].animate.set_color(GOOD) for k in range(m)],
                          run_time=0.35)
                break

        self.wait(0.3)
        self.play(FadeOut(bf_label), FadeOut(bf_code), FadeOut(bf_hl),
                  FadeOut(trail), FadeOut(particle))
        self.play(*[cubes[found + k].animate.set_color(CUBE_COLOR) for k in range(m)])

        # ACT 3 -- insight
        insight = Text("Insight: a failed match already told you about the pattern's own prefixes",
                       color=WHITE).scale(0.36)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # ACT 4 -- optimized: LPS table, text pointer never rewinds
        opt_label, opt_code = code_panel(self, OPT_CODE, "KMP + LPS table  O(n+m)", GOOD, scale=0.45)
        self.play(FadeIn(opt_label), FadeIn(opt_code))
        opt_hl = make_highlight(self, opt_code, 3, GOOD)
        self.play(Create(opt_hl))

        lps = [0] * m
        length = 0
        i = 1
        while i < m:
            if pat[i] == pat[length]:
                length += 1
                lps[i] = length
                i += 1
            elif length != 0:
                length = lps[length - 1]
            else:
                i += 1
        lps_txt = Text("lps = " + str(lps), color=GOOD).scale(0.4)
        self.add_fixed_in_frame_mobjects(lps_txt)
        lps_txt.to_edge(DOWN)
        self.play(opt_hl.animate.move_to(opt_code.code_lines[4]), Write(lps_txt), run_time=0.6)
        self.wait(0.4)

        particle2 = Dot3D(radius=0.07, color=GOOD)
        particle2.move_to(cubes[0].get_top())
        trail2 = TracedPath(particle2.get_center, stroke_color=GOOD,
                            stroke_width=3, stroke_opacity=0.9)
        self.add(trail2, particle2)

        i, j = 0, 0
        hit = -1
        while i < len(chars):
            self.play(particle2.animate.move_to(cubes[i].get_top()),
                      opt_hl.animate.move_to(opt_code.code_lines[8]), run_time=0.22)
            if chars[i] == pat[j]:
                i += 1
                j += 1
                if j == m:
                    hit = i - m
                    break
            elif j != 0:
                j = lps[j - 1]
                self.play(opt_hl.animate.move_to(opt_code.code_lines[9]), run_time=0.15)
            else:
                i += 1

        self.play(opt_hl.animate.set_color(ACCENT),
                  *[cubes[hit + k].animate.set_color(GOOD) for k in range(m)], run_time=0.4)
        result = Text(f"found at index {hit}  (expected {expected})", color=GOOD).scale(0.42)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(FadeOut(lps_txt), Write(result))
        self.wait(0.6)

        self.play(FadeOut(opt_label), FadeOut(opt_code), FadeOut(opt_hl),
                  FadeOut(trail2), FadeOut(particle2), FadeOut(result))

        # ACT 5 -- payoff
        self.move_camera(phi=0, theta=-90 * DEGREES, run_time=0.5)
        
        
        
        




        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A25_kmpSearch",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='"hello world", "llo"', fallback_output='2',
        )
        test_replay(self, _cap)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title))
        complexity_payoff(self, bf, opt, "brute O(n\u00b7m)", "KMP O(n+m)")
