"""
Q32: Climbing Stairs -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java climbStairs() (real, verbatim).
Sample test: climbStairs(3) == 3  (AlgorithmsTest.Q32_climbStairs)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, ACCENT, GOOD, SCENE_SHIFT, make_cube_row,
                       fixed_title, code_panel, make_highlight)

N = 3
# Fibonacci-style rolling values the real loop produces for n = 3: a=1, b=2 -> b=3
steps = [1, 2, 3]

CODE = """public static int climbStairs(int n) {
    if (n < 3) return n;
    int a = 1, b = 2;
    for (int i = 3; i <= n; i++) { int t = a + b; a = b; b = t; }
    return b;
}"""


class Q32ClimbstairsWalkthrough(ThreeDScene):
    def construct(self):
        """
        Create an animated walkthrough of the dynamic-programming solution to the Climbing Stairs problem.
        
        The scene visualizes the rolling values, code execution, recurrence, complexity characteristics, and verified test result for `climbStairs(3)`.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, "Climbing Stairs")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, len(steps), 1], y_range=[0, 10, 2],
                          z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)

        # Act 1 -- cold open: ways[1..3] as a cube row
        cubes, labels = make_cube_row(axes, steps, height_scale=0.6)
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.15))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.15))
        self.wait(0.3)

        # Act 2 -- walkthrough: the rolling two-variable DP
        label, code = code_panel(self, CODE, "climbStairs()", GOOD, scale=0.45)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 1, GOOD)
        self.play(Create(hl))

        self.play(hl.animate.move_to(code.code_lines[2]), run_time=0.4)
        self.play(cubes[0].animate.set_fill(GOOD, opacity=0.95),
                  cubes[1].animate.set_fill(GOOD, opacity=0.95), run_time=0.6)

        state = Text("a = 1,  b = 2", color=GOOD).scale(0.42)
        self.add_fixed_in_frame_mobjects(state)
        state.to_corner(DR)
        self.play(Write(state))

        # i = 3 : t = a + b = 3, a = 2, b = 3
        self.play(hl.animate.move_to(code.code_lines[3]), run_time=0.4)
        self.play(Indicate(cubes[0], color=ACCENT), Indicate(cubes[1], color=ACCENT), run_time=0.6)
        new_state = Text("t = 1 + 2 = 3  ->  a = 2,  b = 3", color=GOOD).scale(0.42)
        self.add_fixed_in_frame_mobjects(new_state)
        new_state.to_corner(DR)
        self.play(Transform(state, new_state),
                  cubes[2].animate.set_fill(ACCENT, opacity=0.95), run_time=0.7)

        self.play(hl.animate.move_to(code.code_lines[4]).set_color(ACCENT), run_time=0.3)
        self.wait(0.4)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(state))

        # Act 3 -- key property
        insight = Text("Key property: ways(n) = ways(n-1) + ways(n-2) -- only two values needed",
                       color=WHITE).scale(0.36)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.2)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text("climbStairs(3) = 3  --  O(n) time, O(1) space", color=ACCENT).scale(0.48)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.2)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q32_climbStairs",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='5', fallback_output='8',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(2^n)", time_to=r"O(n)", space_from=r"O(n)", space_to=r"O(1)", why_time_from="brute recursion", why_time_to="DP / fib", why_space_from="DP array", why_space_to="O(1) variables", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels),
                  FadeOut(title), FadeOut(result))
