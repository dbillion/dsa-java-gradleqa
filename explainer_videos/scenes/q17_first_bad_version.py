"""
Q17: First Bad Version -- brute force O(n) probe-every-version vs optimized
O(log n) binary elimination.
Optimized source: dsa-java-gradleqa/Algorithms.java firstBadVersion() (real, verbatim).
Sample test: n=5, isBad = v -> v >= 4  -> 4  (AlgorithmsTest.Q17_firstBadVersion)
"""
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight,
                        complexity_payoff)
from shapes3d import make_split_wedge

N = 5
FIRST_BAD = 4
versions = [1, 2, 3, 4, 5]


def is_bad(v):
    """Determine whether a version is bad.
    
    Parameters:
    	v (int): The version number to check.
    
    Returns:
    	bool: `True` if the version is at least the first bad version, `False` otherwise.
    """
    return v >= FIRST_BAD


BRUTE_CODE = """static int bruteForceFirstBadVersion(int n, IntPredicate isBad) {
    for (int v = 1; v <= n; v++) {
        if (isBad.test(v)) return v;
    }
    return -1;
}"""

OPT_CODE = """public static int firstBadVersion(int n, IntPredicate isBad) {
    int l = 1, r = n;
    while (l < r) {
        int m = l + (r - l) / 2;
        if (isBad.test(m)) r = m; else l = m + 1;
    }
    return l;
}"""


def bf(x):
    """Calculate the linear probing cost for an input size.
    
    Parameters:
    	x (int or float): Input size.
    
    Returns:
    	int or float: Ten times the input size.
    """
    return x * 10


def opt(x):
    """
    Estimate the number of probes performed by the optimized binary-search approach.
    
    Parameters:
    	x (float): Input size used to calculate the estimate.
    
    Returns:
    	float: Estimated probe count, growing logarithmically with the input size.
    """
    return 25 * np.log2(x + 1)


class Q17FirstbadversionBruteVsOptimized(ThreeDScene):
    def construct(self):
        self.camera.background_color = DARK_BG
        title = fixed_title(self, f"First Bad Version  (n = {N})")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, len(versions), 1], y_range=[0, 8, 2],
                           z_range=[-4, 4, 1], x_length=6.5, y_length=4, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, versions, height_scale=0.35)

        # ACT 1 -- cold open
        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cubes], lag_ratio=0.1))
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.1))
        self.wait(0.3)

        # ACT 2 -- brute force: test every build
        bf_label, bf_code = code_panel(self, BRUTE_CODE, "Brute force  O(n)", ACCENT)
        self.play(FadeIn(bf_label), FadeIn(bf_code))
        bf_hl = make_highlight(self, bf_code, 1, ACCENT)
        self.play(Create(bf_hl))

        particle = Dot3D(radius=0.07, color=ACCENT)
        particle.move_to(cubes[0].get_top())
        trail = TracedPath(particle.get_center, stroke_color=ACCENT,
                            stroke_width=1.5, stroke_opacity=0.5)
        self.add(trail, particle)

        hit = 0
        for i, v in enumerate(versions):
            self.play(particle.animate.move_to(cubes[i].get_top()),
                       bf_hl.animate.move_to(bf_code.code_lines[2]), run_time=0.25)
            if is_bad(v):
                hit = i
                self.play(cubes[i].animate.set_color(ACCENT),
                           bf_hl.animate.set_color(GOOD), run_time=0.3)
                break

        self.wait(0.3)
        self.play(FadeOut(bf_label), FadeOut(bf_code), FadeOut(bf_hl),
                   FadeOut(trail), FadeOut(particle))
        self.play(cubes[hit].animate.set_color(CUBE_COLOR))

        # ACT 3 -- insight
        insight = Text("Insight: versions are monotonic -- one probe cuts half the range",
                        color=WHITE).scale(0.4)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # ACT 4 -- optimized binary elimination with wedge cuts
        opt_label, opt_code = code_panel(self, OPT_CODE, "Optimized: binary search  O(log n)",
                                          GOOD, scale=0.5)
        self.play(FadeIn(opt_label), FadeIn(opt_code))
        opt_hl = make_highlight(self, opt_code, 2, GOOD)
        self.play(Create(opt_hl))

        particle2 = Dot3D(radius=0.07, color=GOOD)
        particle2.move_to(cubes[0].get_top())
        trail2 = TracedPath(particle2.get_center, stroke_color=GOOD,
                             stroke_width=3, stroke_opacity=0.9)
        self.add(trail2, particle2)

        l, r = 1, N
        while l < r:
            m = l + (r - l) // 2
            wedge = make_split_wedge(axes, (m - 1) + 0.5, y_height=1.4, color=GOOD)
            self.play(particle2.animate.move_to(cubes[m - 1].get_top()),
                       opt_hl.animate.move_to(opt_code.code_lines[3]),
                       FadeIn(wedge), run_time=0.4)
            self.play(opt_hl.animate.move_to(opt_code.code_lines[4]), run_time=0.2)
            if is_bad(m):
                dead = list(range(m, r))
                r = m
            else:
                dead = list(range(l - 1, m))
                l = m + 1
            self.play(*[cubes[i].animate.set_opacity(0.2) for i in dead],
                       FadeOut(wedge), run_time=0.35)

        self.play(cubes[l - 1].animate.set_color(GOOD),
                   opt_hl.animate.move_to(opt_code.code_lines[6]), run_time=0.4)
        result = Text(f"first bad version = {l}", color=GOOD).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(0.8)
        self.play(FadeOut(opt_label), FadeOut(opt_code), FadeOut(opt_hl),
                   FadeOut(trail2), FadeOut(particle2), FadeOut(result))

        # ACT 5 -- payoff
        self.move_camera(phi=0, theta=-90 * DEGREES, run_time=0.5)
        
        
        
        




        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q17_firstBadVersion",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='5', fallback_output='4',
        )
        test_replay(self, _cap)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(labels), FadeOut(title))
        complexity_payoff(self, bf, opt, "probe every build O(n)", "binary search O(log n)")
