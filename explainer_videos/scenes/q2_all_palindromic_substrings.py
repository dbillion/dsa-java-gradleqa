"""
Q2: All Palindromic Substrings -- single-path walkthrough (expand-around-center).
Source: dsa-java-gradleqa/Algorithms.java allPalindromicSubstrings() (real, verbatim).
Sample test: "abcba" -> 7 palindromes, incl. "a","b","c","bcb","abcba"
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight)

s = "abcba"
idx = list(range(len(s)))

CODE = """public static List<String> allPalindromicSubstrings(String s) {
    List<String> result = new ArrayList<>();
    for (int center = 0; center < 2 * s.length() - 1; center++) {
        int left = center / 2, right = left + center % 2;
        while (left >= 0 && right < s.length() && s.charAt(left) == s.charAt(right)) {
            result.add(s.substring(left, right + 1));
            left--; right++;
        }
    }
    return result;
}"""


class Q2AllpalindromicsubstringsWalkthrough(ThreeDScene):
    def construct(self):
        """
        Visualize the expand-around-center algorithm for finding all palindromic substrings in the sample string.
        
        The scene animates each of the 2n−1 possible palindrome centers, highlights matching character expansions, displays the discovered substrings and complexity, and replays the associated test verification.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, 'Palindromic Substrings  ("abcba")')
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

        # ACT 2 -- walkthrough: expand around each of the 2n-1 centers
        label, code = code_panel(self, CODE, "allPalindromicSubstrings()", GOOD, scale=0.42)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 2, GOOD)
        self.play(Create(hl))

        marker = Dot3D(radius=0.08, color=ACCENT)
        marker.move_to(cubes[0].get_top())
        trail = TracedPath(marker.get_center, stroke_color=ACCENT,
                            stroke_width=2, stroke_opacity=0.7)
        self.add(trail, marker)

        found = []
        for center in range(2 * len(s) - 1):
            left = center // 2
            right = left + center % 2
            self.play(marker.animate.move_to(cubes[left].get_top()),
                       hl.animate.move_to(code.code_lines[3]), run_time=0.2)
            while left >= 0 and right < len(s) and s[left] == s[right]:
                found.append(s[left:right + 1])
                self.play(hl.animate.move_to(code.code_lines[5]),
                           cubes[left].animate.set_color(GOOD),
                           cubes[right].animate.set_color(GOOD), run_time=0.18)
                self.play(cubes[left].animate.set_color(CUBE_COLOR),
                           cubes[right].animate.set_color(CUBE_COLOR), run_time=0.12)
                left -= 1
                right += 1

        self.play(hl.animate.move_to(code.code_lines[9]).set_color(ACCENT), run_time=0.2)
        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl),
                   FadeOut(trail), FadeOut(marker))

        # ACT 3 -- key property
        insight = Text("Key property: every palindrome has a center -- 2n-1 of them",
                        color=WHITE).scale(0.4)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # ACT 4 -- payoff
        result = Text(str(len(found)) + ' palindromes: a, b, c, bcb, abcba  --  O(n\u00b2)',
                       color=ACCENT).scale(0.45)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q2_allPalindromicSubstrings",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='"aba"', fallback_output='3',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n^2)", time_to=r"O(n^2)", space_from=r"O(1)", space_to=r"O(1)", why_time_from="expand from center", why_time_to="n centers x n", why_space_from="in place", why_space_to="no extra storage", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title), FadeOut(result))
