"""
Q10: Longest Substring Without Repeating Characters
brute force O(n^3) (check every substring) vs optimized O(n) sliding window.
Optimized source: dsa-java-gradleqa/Algorithms.java lengthOfLongestSubstring() (real).
Brute-force baseline: standard idiomatic "check every substring" version.
Sample test: "abcabcbb" -> 3  (AlgorithmsTest.Q10_lengthOfLongestSubstring)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight,
                        complexity_payoff)

s = "abcabcbb"

BRUTE_CODE = """static int bruteForceLongestSubstring(String s) {
    int best = 0;
    for (int i = 0; i < s.length(); i++) {
        for (int j = i; j < s.length(); j++) {
            if (allUnique(s, i, j)) {
                best = Math.max(best, j - i + 1);
            }
        }
    }
    return best;
}
// allUnique(): scans s[i..j] with a HashSet -- O(n) per call"""

OPT_CODE = """public static int lengthOfLongestSubstring(String s) {
    var seen = new HashSet<Character>();
    int left = 0, best = 0;
    for (int right = 0; right < s.length(); right++) {
        while (seen.contains(s.charAt(right))) {
            seen.remove(s.charAt(left++));
        }
        seen.add(s.charAt(right));
        best = Math.max(best, right - left + 1);
    }
    return best;
}"""


class LongestSubstringBruteVsOptimized(ThreeDScene):
    def construct(self):
        """
        Builds a 3D animation comparing brute-force and sliding-window solutions for finding the longest substring without repeated characters.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, f'Longest Substring Without Repeats  "{s}"')
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, len(s), 1], y_range=[-2, 2, 1],
                           z_range=[-4, 4, 1], x_length=6.5, y_length=3, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, [1] * len(s), height_scale=0.4, min_height=0.6,
                                       label_fn=lambda v: "")
        for i, ch in enumerate(s):
            labels[i].become(Text(ch, color=WHITE).scale(0.35)
                              .rotate(90 * DEGREES, axis=RIGHT).next_to(cubes[i], DOWN, buff=0.12))

        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.08))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.08))
        self.wait(0.3)

        # ACT 2 -- brute force: every substring
        bf_label, bf_code = code_panel(self, BRUTE_CODE, "Brute force  O(n\u00b3)", ACCENT, scale=0.45)
        self.play(FadeIn(bf_label), FadeIn(bf_code))
        bf_hl = make_highlight(self, bf_code, 3, ACCENT)
        self.play(Create(bf_hl))

        particle = Dot3D(radius=0.07, color=ACCENT)
        trail = TracedPath(particle.get_center, stroke_color=ACCENT,
                            stroke_width=1.2, stroke_opacity=0.4)
        self.add(trail, particle)

        best_len = 0
        for i in range(len(s)):
            for j in range(i, len(s)):
                window = s[i:j + 1]
                mid = (cubes[i].get_top() + cubes[j].get_top()) / 2 + UP * 0.3
                self.play(particle.animate.move_to(mid),
                           bf_hl.animate.move_to(bf_code.code_lines[4]),
                           run_time=0.04, rate_func=linear)
                if len(set(window)) == len(window):
                    best_len = max(best_len, len(window))
            if i > 3:  # compress: pattern is established, skip remaining outer loop
                break

        self.wait(0.2)
        self.play(FadeOut(bf_label), FadeOut(bf_code), FadeOut(bf_hl),
                   FadeOut(trail), FadeOut(particle))

        # ACT 3 -- insight
        insight = Text("Insight: a window only ever needs to shrink from the left once it repeats",
                        color=WHITE).scale(0.38)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # ACT 4 -- optimized: sliding window, single pass
        opt_label, opt_code = code_panel(self, OPT_CODE, "Optimized: sliding window  O(n)", GOOD, scale=0.5)
        self.play(FadeIn(opt_label), FadeIn(opt_code))
        opt_hl = make_highlight(self, opt_code, 4, GOOD)
        self.play(Create(opt_hl))

        window_box = SurroundingRectangle(cubes[0], color=GOOD, buff=0.08)
        self.add(window_box)
        self.play(Create(window_box))

        left = 0
        seen = set()
        best = 0
        for right in range(len(s)):
            self.play(opt_hl.animate.move_to(opt_code.code_lines[4]), run_time=0.1)
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
                self.play(opt_hl.animate.move_to(opt_code.code_lines[5]),
                           window_box.animate.become(
                               SurroundingRectangle(VGroup(*cubes[left:right + 1]), color=GOOD, buff=0.08)
                               if left <= right else SurroundingRectangle(cubes[right], color=GOOD, buff=0.08)),
                           run_time=0.15)
            seen.add(s[right])
            best = max(best, right - left + 1)
            self.play(opt_hl.animate.move_to(opt_code.code_lines[8]),
                       window_box.animate.become(
                           SurroundingRectangle(VGroup(*cubes[left:right + 1]), color=GOOD, buff=0.08)),
                       run_time=0.2)

        self.wait(0.3)
        self.play(FadeOut(opt_label), FadeOut(opt_code), FadeOut(opt_hl), FadeOut(window_box))

        # ACT 5 -- payoff
        self.move_camera(phi=0, theta=-90 * DEGREES, run_time=0.5)
        
        
        
        




        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q10_lengthOfLongestSubstring",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='"abcabcbb"', fallback_output='3',
        )
        test_replay(self, _cap)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title))
        complexity_payoff(self, lambda x: x ** 3, lambda x: x * 6,
                           "brute force O(n\u00b3)", "sliding window O(n)",
                           x_range=(0, 6, 1), y_range=(0, 200, 40))
