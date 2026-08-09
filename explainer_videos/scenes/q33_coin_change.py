"""
Q33: Coin Change (min coins) -- brute force exponential recursion vs optimized O(n*amount) DP.
Optimized source: dsa-java-gradleqa/Algorithms.java coinChange() (real, verbatim).
Brute-force baseline: standard idiomatic naive recursion (try every coin, no memo).
Sample test: coins=[1,2,5], amount=11 -> 3  (AlgorithmsTest.Q33_coinChange)
Same "amount 0..11" space is reused for both beats (skill: same space, different path).
"""
import math
from manim import *
from dsa_style import test_panel
from dsa_style import (complexity_v2, test_replay, run_test_and_capture)
from dsa_style import (DARK_BG, CUBE_COLOR, ACCENT, GOOD, SCENE_SHIFT,
                        make_cube_row, fixed_title, code_panel, make_highlight,
                        complexity_payoff)

coins = [1, 2, 5]
amount = 11

BRUTE_CODE = """static int bruteForceCoinChange(int[] coins, int amount) {
    if (amount == 0) return 0;
    if (amount < 0) return Integer.MAX_VALUE;
    int best = Integer.MAX_VALUE;
    for (int c : coins) {
        int res = bruteForceCoinChange(coins, amount - c);
        if (res != Integer.MAX_VALUE) {
            best = Math.min(best, res + 1);
        }
    }
    return best;
}  // no memo -- the same sub-amount gets solved again and again"""

OPT_CODE = """public static int coinChange(int[] coins, int amount) {
    int[] dp = new int[amount + 1];
    Arrays.fill(dp, amount + 1);
    dp[0] = 0;
    for (int a = 1; a <= amount; a++)
        for (int c : coins)
            if (c <= a) dp[a] = Math.min(dp[a], dp[a - c] + 1);
    return dp[amount] > amount ? -1 : dp[amount];
}"""


class CoinChangeBruteVsOptimized(ThreeDScene):
    def construct(self):
        """
        Animate a comparison of brute-force recursive coin change and bottom-up dynamic programming.
        
        The scene visualizes repeated recursive subproblem exploration, cached sub-amount computation, the result for coins `[1, 2, 5]` and amount `11`, test verification, and the corresponding complexity comparison.
        """
        self.camera.background_color = DARK_BG
        title = fixed_title(self, f"Coin Change  coins={coins}, amount={amount}")
        self.play(Write(title))
        self.set_camera_orientation(phi=65 * DEGREES, theta=-60 * DEGREES)

        axes = ThreeDAxes(x_range=[0, amount + 1, 1], y_range=[0, 5, 1],
                           z_range=[-4, 4, 1], x_length=7, y_length=3, z_length=3)
        axes.shift(SCENE_SHIFT)
        cubes, labels = make_cube_row(axes, [0] * (amount + 1), height_scale=1, min_height=0.3)

        self.play(Create(axes), run_time=1)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cubes], lag_ratio=0.04))
        self.wait(0.3)

        # ACT 2 -- brute force: exponential re-visits of the same sub-amounts
        bf_label, bf_code = code_panel(self, BRUTE_CODE, "Brute force  exponential (no memo)", ACCENT, scale=0.4)
        self.play(FadeIn(bf_label), FadeIn(bf_code))
        bf_hl = make_highlight(self, bf_code, 4, ACCENT)
        self.play(Create(bf_hl))

        particle = Dot3D(radius=0.06, color=ACCENT)
        particle.move_to(cubes[amount].get_top())
        trail = TracedPath(particle.get_center, stroke_color=ACCENT,
                            stroke_width=1.0, stroke_opacity=0.4)
        self.add(trail, particle)

        hops = 0
        MAX_HOPS = 60  # skill: subsample/compress instead of animating full 3^11 explosion

        def recurse(a, depth):
            """Animate a bounded recursive traversal of reachable coin-change subamounts.
            
            Parameters:
            	a (int): The current remaining amount.
            	depth (int): The current recursion depth.
            """
            nonlocal hops
            if hops >= MAX_HOPS or a < 0 or depth > 4:
                return
            for c in coins:
                if hops >= MAX_HOPS:
                    return
                nxt = a - c
                if nxt < 0:
                    continue
                self.play(particle.animate.move_to(cubes[nxt].get_top()),
                           bf_hl.animate.move_to(bf_code.code_lines[4]),
                           run_time=0.04, rate_func=linear)
                hops += 1
                recurse(nxt, depth + 1)

        recurse(amount, 0)
        overflow = Text("... branches again for every coin, at every depth -- exponential blowup",
                         color=ACCENT).scale(0.34)
        self.add_fixed_in_frame_mobjects(overflow)
        overflow.to_edge(DOWN)
        self.play(Write(overflow))
        self.wait(0.6)
        self.play(FadeOut(overflow))

        self.wait(0.2)
        self.play(FadeOut(bf_label), FadeOut(bf_code), FadeOut(bf_hl),
                   FadeOut(trail), FadeOut(particle))

        # ACT 3 -- insight
        insight = Text("Insight: cache each sub-amount's answer once -- overlapping calls become a lookup",
                        color=WHITE).scale(0.36)
        self.add_fixed_in_frame_mobjects(insight)
        insight.to_edge(DOWN)
        self.play(Write(insight))
        self.wait(1.0)
        self.play(FadeOut(insight))

        # ACT 4 -- optimized: bottom-up DP fill, single pass left to right
        opt_label, opt_code = code_panel(self, OPT_CODE, "Optimized: bottom-up DP  O(coins \u00d7 amount)",
                                          GOOD, scale=0.44)
        self.play(FadeIn(opt_label), FadeIn(opt_code))
        opt_hl = make_highlight(self, opt_code, 4, GOOD)
        self.play(Create(opt_hl))

        particle2 = Dot3D(radius=0.07, color=GOOD)
        particle2.move_to(cubes[0].get_top())
        trail2 = TracedPath(particle2.get_center, stroke_color=GOOD,
                             stroke_width=3, stroke_opacity=0.9)
        self.add(trail2, particle2)

        dp = [amount + 1] * (amount + 1)
        dp[0] = 0
        for a in range(1, amount + 1):
            self.play(particle2.animate.move_to(cubes[a].get_top()),
                       opt_hl.animate.move_to(opt_code.code_lines[5]), run_time=0.12)
            for c in coins:
                if c <= a:
                    dp[a] = min(dp[a], dp[a - c] + 1)
            h = max(dp[a] * 0.3, 0.3)
            self.play(cubes[a].animate.stretch_to_fit_height(h).move_to(
                axes.c2p(a + 0.5, 0, 0)).shift(UP * h / 2),
                opt_hl.animate.move_to(opt_code.code_lines[6]), run_time=0.1)

        result = Text(f"dp[{amount}] = {dp[amount]}", color=GOOD).scale(0.5)
        self.add_fixed_in_frame_mobjects(result)
        result.next_to(opt_code, DOWN, buff=0.3)
        self.play(Write(result))
        self.wait(0.5)

        self.play(FadeOut(opt_label), FadeOut(opt_code), FadeOut(opt_hl), FadeOut(result),
                   FadeOut(trail2), FadeOut(particle2))

        # ACT 5 -- payoff
        self.move_camera(phi=0, theta=-90 * DEGREES, run_time=0.5)
        
        
        
        




        # === Verified by test (REAL JUnit, executed + captured) ===
        _cap = run_test_and_capture(
            "dsa.AlgorithmsTest", "Q33_coinChange",
            "/home/deeone/dsa-java-gradleqa",
            java_home="/home/deeone/.sdkman/candidates/java/17.0.12-graal",
            fallback_input='[1,2,5], 11', fallback_output='3',
        )
        test_replay(self, _cap)
        self.play(FadeOut(axes), FadeOut(cubes), FadeOut(title))
        complexity_payoff(self, lambda x: 3 ** min(x, 6), lambda x: x * 3,
                           "brute force O(coins^amount)", "DP O(coins \u00d7 amount)",
                           x_range=(0, 8, 2), y_range=(0, 700, 100))
