"""
Q31: Fibonacci (memoized) -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java fib() (real, verbatim).
Sample test: fib(10) -> 55  (AlgorithmsTest.Q31_fib)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT, make_cube_row, fixed_title, code_panel, make_highlight

n = 10

CODE = """public static long fib(int n) {
    if (n < 2) return n;
    var memo = new long[n + 1];
    memo[0] = 0; memo[1] = 1;
    for (int i = 2; i <= n; i++)
        memo[i] = memo[i - 1] + memo[i - 2];
    return memo[n];
}"""


class FibonacciWalkthrough(ThreeDScene):
    def construct(self):
        """
        Builds an animated 3D walkthrough of memoized Fibonacci computation for the configured input, including its result, test verification, and complexity comparison.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, f"Fibonacci (memoized)  fib({n})")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, n + 1, 1], y_range=[0, 60, 10],
                           z_range=[-4, 4, 1], x_length=7, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, [0] * (n + 1), height_scale=1, min_height=0.2)

        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cubes], lag_ratio=0.06))
        self.wait(0.3)

        # Act 2 -- the walkthrough
        label, code = code_panel(self, CODE, "fib()", GOOD)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 5, GOOD)
        self.play(Create(hl))

        particle = Dot3D(radius=0.07, color=GOOD)
        self.add(particle)

        memo = [0] * (n + 1)
        memo[1] = 1
        self.play(particle.animate.move_to(cubes[0].get_top()),
                   hl.animate.move_to(code.code_lines[3]), run_time=0.2)
        self.play(particle.animate.move_to(cubes[1].get_top()),
                   cubes[1].animate.stretch_to_fit_height(0.5).shift(UP * 0.15), run_time=0.3)

        for i in range(2, n + 1):
            memo[i] = memo[i - 1] + memo[i - 2]
            h = max(memo[i] * 0.06, 0.2)
            self.play(particle.animate.move_to(cubes[i].get_top()),
                       hl.animate.move_to(code.code_lines[5]), run_time=0.25)
            self.play(cubes[i].animate.stretch_to_fit_height(h).move_to(
                axes.c2p(i + 0.5, 0, 0)).shift(UP * h / 2), run_time=0.2)

        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl), FadeOut(particle))

        # Act 3 -- key property
        insight = Text("Key property: each value only depends on the previous two -- no recomputation needed",
                        color=WHITE).scale(0.36)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        result = Text(f"fib({n}) = {memo[n]}  --  O(n)", color=ACCENT).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q31_fib",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='10', fallback_output='55',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(2^n)", time_to=r"O(n)", space_from=r"O(n)", space_to=r"O(1)", why_time_from="brute recursion", why_time_to="DP / iter", why_space_from="DP array", why_space_to="O(1) vars", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(title), FadeOut(result))
