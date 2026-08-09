"""
Q13: Valid Parentheses -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java isValidParentheses() (real, verbatim).
Sample test: "()[]{}"" -> true, "(]" -> false  (AlgorithmsTest.Q13_isValidParentheses)
Solid: cube row, vertical, with a "top" marker -- a stack, per single-path skill vocab.
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT, fixed_title, code_panel, make_highlight

s = "()[]{}"

CODE = """public static boolean isValidParentheses(String s) {
    var stack = new ArrayDeque<Character>();
    for (char c : s.toCharArray()) {
        if (c == '(' || c == '[' || c == '{') stack.push(c);
        else if (stack.isEmpty() || !matches(stack.pop(), c)) return false;
    }
    return stack.isEmpty();
}"""


class ValidParenthesesWalkthrough(ThreeDScene):
    def construct(self):
        """
        Visualize the valid-parentheses algorithm for the sample input and present its result and complexity.
        
        The scene animates bracket processing with a stack, highlights the corresponding algorithm steps, replays the verification test, and displays time and space complexity.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, f'Valid Parentheses  "{s}"')
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, 6, 1], y_range=[0, 6, 1], z_range=[-4, 4, 1],
                           x_length=5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT + LEFT * 1)

        input_row = VGroup()
        for i, ch in enumerate(s):
            c = Cube(side_length=0.4, fill_color=CUBE_COLOR, fill_opacity=0.9, stroke_color=WHITE)
            c.move_to(axes.c2p(i, -1, 0))
            lbl = Text(ch, color=WHITE).scale(0.3).rotate(90 * DEGREES, axis=RIGHT)
            lbl.move_to(c.get_center() + OUT * 0.3)
            input_row.add(VGroup(c, lbl))

        self.play(Create(axes), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(g) for g in input_row], lag_ratio=0.1))
        self.wait(0.3)

        # Act 2 -- the walkthrough (push/pop a vertical stack)
        label, code = code_panel(self, CODE, "isValidParentheses()", GOOD, scale=0.5)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 3, GOOD)
        self.play(Create(hl))

        stack_cubes = []
        matches = {')': '(', ']': '[', '}': '{'}
        stack = []
        for i, ch in enumerate(s):
            if ch in "([{":
                self.play(hl.animate.move_to(code.code_lines[3]), run_time=0.2)
                c = Cube(side_length=0.4, fill_color=GOOD, fill_opacity=0.9, stroke_color=WHITE)
                c.move_to(axes.c2p(0, len(stack), 0))
                lbl = Text(ch, color=WHITE).scale(0.3).rotate(90 * DEGREES, axis=RIGHT)
                lbl.move_to(c.get_center() + OUT * 0.3)
                grp = VGroup(c, lbl)
                stack.append(grp)
                stack_cubes.append(grp)
                self.play(FadeIn(grp, shift=UP * 0.3), run_time=0.25)
            else:
                self.play(hl.animate.move_to(code.code_lines[4]), run_time=0.2)
                top = stack.pop()
                self.play(FadeOut(top, shift=UP * 0.3), run_time=0.25)

        self.wait(0.3)
        self.play(hl.animate.move_to(code.code_lines[6]).set_color(ACCENT), run_time=0.2)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        # Act 3 -- key property
        insight = Text("Key property: the most recent unmatched opener must be the next thing closed -- LIFO",
                        color=WHITE).scale(0.36)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        valid = len(stack) == 0
        result = Text(f"valid = {str(valid).lower()}  --  O(n)", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q13_isValidParentheses",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='"()[]{}"', fallback_output='true',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n)", time_to=r"O(n)", space_from=r"O(n)", space_to=r"O(n)", why_time_from="scan", why_time_to="single pass", why_space_from="stack", why_space_to="stack", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(input_row), FadeOut(title), FadeOut(result))
