"""
A8: Sieve of Eratosthenes -- single-path walkthrough (manim-dsa-single-path skill).
Source: dsa-java-gradleqa/Algorithms.java sieve() (real, verbatim).
Sample test: sieve(20) -> [2,3,5,7,11,13,17,19]  (AlgorithmsTest.A8_sieve)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT, make_cube_row, fixed_title, code_panel, make_highlight

N = 20

CODE = """public static List<Integer> sieve(int n) {
    boolean[] prime = new boolean[n + 1];
    Arrays.fill(prime, true);
    for (int p = 2; p * p <= n; p++)
        if (prime[p])
            for (int i = p * p; i <= n; i += p) prime[i] = false;
    var out = new ArrayList<Integer>();
    for (int i = 2; i <= n; i++) if (prime[i]) out.add(i);
    return out;
}"""


class SieveWalkthrough(ThreeDScene):
    def construct(self):
        """Visualize the Sieve of Eratosthenes for values from 2 through N, including its prime-marking process, result, test verification, and complexity."""
        self.camera.background_color = DARK_BG
        title = fixed_title(self, f"Sieve of Eratosthenes  (n = {N})")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        nums = list(range(2, N + 1))
        axes = ThreeDAxes(x_range=[0, len(nums), 1], y_range=[-2, 2, 1],
                           z_range=[-4, 4, 1], x_length=7, y_length=3, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, nums, height_scale=0.02, min_height=0.35)

        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cubes], lag_ratio=0.04))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.04))
        self.wait(0.3)

        # Act 2 -- the walkthrough
        label, code = code_panel(self, CODE, "sieve()", GOOD, scale=0.44)
        self.play(FadeIn(label), FadeIn(code))
        hl = make_highlight(self, code, 3, GOOD)
        self.play(Create(hl))

        prime = [True] * (N + 1)
        p = 2
        while p * p <= N:
            self.play(hl.animate.move_to(code.code_lines[3]), run_time=0.2)
            if prime[p]:
                self.play(cubes[p - 2].animate.set_color(ACCENT),
                           hl.animate.move_to(code.code_lines[5]), run_time=0.25)
                i = p * p
                fades = []
                while i <= N:
                    if prime[i]:
                        prime[i] = False
                        fades.append(cubes[i - 2].animate.set_opacity(0.15))
                    i += p
                if fades:
                    self.play(*fades, run_time=0.4)
            p += 1

        self.wait(0.3)
        self.play(FadeOut(label), FadeOut(code), FadeOut(hl))

        # Act 3 -- key property
        insight = Text("Key property: every composite has a prime factor \u2264 \u221an -- marking multiples once suffices",
                        color=WHITE).scale(0.34)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # Act 4 -- payoff
        primes = [x for x in nums if prime[x]]
        result = Text(f"primes: {primes}  --  O(n log log n)", color=ACCENT).scale(0.4)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(1.0)
        







        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "A8_sieve",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='20', fallback_output='[2,3,5,7,11,13,17,19]',
        )
        test_replay(self, _cap)
        complexity_v2(self, time_from=r"O(n log log n)", time_to=r"O(n log log n)", space_from=r"O(n)", space_to=r"O(n)", why_time_from="cross multiples", why_time_to="n log log n", why_space_from="boolean array", why_space_to="marks array", scale=0.55*1.15)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title), FadeOut(result))
