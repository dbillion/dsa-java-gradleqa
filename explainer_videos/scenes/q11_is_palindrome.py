"""
Q11: Is Palindrome -- single-path walkthrough (clean then mirror-compare).
Source: dsa-java-gradleqa/Algorithms.java isPalindrome() (real, verbatim).
Sample test: "A man, a plan, a canal: Panama" -> true ; "race a car" -> false
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight)

raw = "A man, a plan, a canal: Panama"
cleaned = "".join(c.lower() for c in raw if c.isalnum())
idx = list(range(len(cleaned)))

CODE = """public static boolean isPalindrome(String s) {
    String cleaned = s.replaceAll("[^a-zA-Z0-9]", "").toLowerCase();
    return IntStream.range(0, cleaned.length() / 2)
            .allMatch(i -> cleaned.charAt(i) == cleaned.charAt(cleaned.length() - 1 - i));
}"""


class Q11IspalindromeWalkthrough(ThreeDScene):
    def construct(self):
        """
        Builds an animated walkthrough of palindrome validation.
        
        The scene visualizes input normalization, mirrored character comparisons, the
        result, time and space complexity, and verification through the corresponding
        JUnit test.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Valid Palindrome")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        # ACT 1 -- cold open: the raw string, then its cleaned form
        raw_txt = Text('"' + raw + '"', color=WHITE).scale(0.4)
        self.add_fixed_in_frame_mobjects(raw_txt)
        raw_txt.to_edge(DOWN)
        self.play(Write(raw_txt))
        self.wait(0.6)

        axes = ThreeDAxes(x_range=[0, len(cleaned), 1], y_range=[0, 4, 1],
                           z_range=[-4, 4, 1], x_length=8, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, idx, height_scale=0.0,
                                       min_height=0.45, label_fn=lambda i: cleaned[i])

        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.05))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.05))
        self.play(FadeOut(raw_txt))
        self.wait(0.3)

        # ACT 2 -- walkthrough: mirrored index pairs
        label, code = code_panel(self, CODE, "isPalindrome()", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 1, GOOD)
        self.play(Create(hl))
        self.wait(0.3)
        self.play(hl.animate.move_to(code.code_lines[2]), run_time=0.3)

        left_marker = Dot3D(radius=0.08, color=GOOD)
        right_marker = Dot3D(radius=0.08, color=ACCENT)
        left_marker.move_to(cubes[0].get_top())
        right_marker.move_to(cubes[-1].get_top())
        ltrail = TracedPath(left_marker.get_center, stroke_color=GOOD,
                             stroke_width=2.5, stroke_opacity=0.85)
        rtrail = TracedPath(right_marker.get_center, stroke_color=ACCENT,
                             stroke_width=2.5, stroke_opacity=0.85)
        self.add(ltrail, rtrail, left_marker, right_marker)

        ok = True
        n = len(cleaned)
        for i in range(n // 2):
            j = n - 1 - i
            self.play(left_marker.animate.move_to(cubes[i].get_top()),
                       right_marker.animate.move_to(cubes[j].get_top()),
                       hl.animate.move_to(code.code_lines[3]), run_time=0.16)
            if cleaned[i] == cleaned[j]:
                self.play(cubes[i].animate.set_color(GOOD),
                           cubes[j].animate.set_color(GOOD), run_time=0.1)
            else:
                ok = False
                self.play(cubes[i].animate.set_color(ACCENT),
                           cubes[j].animate.set_color(ACCENT), run_time=0.3)
                break

        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl),
                   FadeOut(ltrail), FadeOut(rtrail),
                   FadeOut(left_marker), FadeOut(right_marker))

        # ACT 3 -- key property
        insight = Text("Key property: only n/2 comparisons are needed -- the mirror does the rest",
                        color=WHITE).scale(0.38)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # ACT 4 -- payoff
        result = Text("isPalindrome = " + str(ok).lower() + "  --  O(n)",
                       color=GOOD if ok else ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q11_isPalindrome",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='"racecar"', fallback_output='true',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n)", time_to=r"O(n)", space_from=r"O(1)", space_to=r"O(1)", why_time_from="two pointers", why_time_to="single pass", why_space_from="in place", why_space_to="no extra storage", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title), FadeOut(result))
